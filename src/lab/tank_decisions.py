"""
tank_decisions.py -- what to do by hand today in each bench tank (the 14-tank run)
=================================================================================
The ESP32 switches the treatment for ONE tank (the automatic tank). For the other treated tanks
the laptop runs the same ON/OFF rule from the readings in the tank log and prints, for each tank,
today's action in plain words and the rows to add to the log (owner's decision, 2026-12-08).

Nothing here is a new treatment rule:
  * the ON/OFF rule is `Reference` in hardware/alerter_uno/alerter_link.py, the Python mirror that
    hardware/buoy_esp32/check_loop_port.py compares with the firmware's loop_control.h;
  * the forecast is the release model, scored through hardware/buoy_esp32/replay_demo.py, whose
    feature code mirrors the board's features.h;
  * the log is read with src/lab/bench_analysis.py (same columns, same blank subtraction).
What IS new, and is not in the firmware (hardware/DEVICE_BRIEF.md section 6, gap 2): the START day
of the "3 days later" and "at bloom" arms, the 3-dose count of the air + peroxide tanks, and the
peroxide and oxygen checks before a dose. Each is a few lines below, marked NEW, with its source.
The rules come from notes/mitigation/PROCEDURES.md section 11 / Stage 14 and BENCH_PREREG.md
Amendment 4 (a DRAFT, not in force). If those change, change the constants here.

It never guesses a reading. A treated tank with no usable reading today gets NO DECISION, and a
tank with a missing earlier day is flagged (that day is stepped over, as the board does; it is
not filled in).

Every day is worked out again from the readings in the log, so use the same --chlk, --inputs and
--sal on every day of a run, and log every reading before running it.

Run from repo root (BASE env), after today's readings are in the log:
    ~/anaconda3/python.exe src/lab/tank_decisions.py --chlk dino=0.05,nanno=0.02,thal=0.05 --auto TK05
Options: --log (default data/lab/bench/tank_log.csv), --date YYYY-MM-DD (default today),
         --inputs chl,temp,do (which logged values feed the forecast; chl always),
         --sal 27.5 (a fixed salinity for every tank; default: missing), --fork (the Narragansett
         repo that holds the model file).
"""
import argparse
import datetime as dt
import math
import os
import sys
from collections import deque

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for sub in ("hardware/alerter_uno", "hardware/buoy_esp32"):
    sys.path.insert(0, os.path.join(ROOT, *sub.split("/")))
sys.path.insert(0, HERE)
import bench_analysis as B                     # noqa: E402  the log format and the bench constants
import replay_demo as R                        # noqa: E402  the board's feature rules + the model
from alerter_link import Reference             # noqa: E402  the tested mirror of loop_control.h

# --- the bench settings; the source of each is on its line ------------------------------------
T_ON = 0.45                      # PROCEDURES 11: the forecast fires at p >= 0.45 (off below 0.8 x 0.45 = 0.36)
CHECK_DAYS = 1                   # PROCEDURES 11: air runs 24 h, peroxide is checked 24 h later
MAX_ON_DAYS = {"air": 8, "peroxide": 3, "air_peroxide": 8}   # PROCEDURES 11: 192 h of air, or 3 doses
MAX_DOSES = 3                    # PROCEDURES 11: doses at 0, 24 and 48 h, at most 3 in an episode
WAIT_DAYS = 3                    # Amendment 4 s3: the 3-days-later arm
LAST_START_DAY = 40              # PROCEDURES 11 "Day by day": the last day a new treatment can start
DO_MIN = 4.0                     # PROCEDURES 11 safety stops: oxygen below 4 mg/L, no peroxide
PH_MIN, PH_CAP = 7.6, (8.6, 9.0)  # PROCEDURES 11: pH below 7.6, or above untreated max + 0.2 held in 8.6-9.0
BLOOM, FLOOR = B.BLOOM_LINE_UGL, B.FLOOR
WARM_FROM, DAY_ON = B.WARM_FROM, B.NUTRIENTS_DAY     # warm-up mean = days 14-21; control starts on day 21
MODEL_INPUTS = ("temp", "do")    # optional forecast inputs the log has (salinity is not a log column)

WORDS = {"OFF": "forecast below 0.36, reading below 10 ug/L and not rising",
         "OFF_FLOOR": "floor: below 80% of the warm-up mean 2 days in a row"}


# --- the log -> one row per tank per day --------------------------------------------------------
def tank_days(g, k):
    """One tank's log rows -> (daily table, stop days). The table has one row per day that has a
    usable reading: chl = mean blank-subtracted reading x the calibration slope (ug/L), as
    bench_analysis does. A reading with no blank, or below the blank, is not usable (the board
    rejects a negative reading too) and is returned in `bad` so it can be flagged."""
    g = g.assign(d=g.day.round().astype(int))
    r = g[g.fl_counts.notna()]
    chl = r.fl_net.astype(float) * k
    ok = chl.notna() & (chl >= 0)
    bad = sorted(set(r.d[~ok]))
    daily = pd.DataFrame({"chl": chl[ok].groupby(r.d[ok]).mean(), "n": chl[ok].groupby(r.d[ok]).size()})
    for col, src in (("temp", "temp_c"), ("do", "do_mgL"), ("ph", "ph"), ("h2o2", "h2o2_mgL")):
        daily[col] = g.groupby("d")[src].mean().reindex(daily.index).astype(float)
    daily["date"] = pd.to_datetime(g.groupby("d").date.first().reindex(daily.index))
    daily = daily[~daily.index.isin(bad)]
    stops = set(g.d[g.event == "SAFETY_STOP"])
    return daily.sort_index(), stops, bad


def forecast(daily, model, inputs=MODEL_INPUTS, sal=math.nan):
    """p for every row of `daily`, built day by day exactly as the board does (replay_demo.features
    mirrors features.h): only that tank's own earlier days, a missing day is stepped over, and a
    missing input is left missing (the model fills its training median, as on the board)."""
    if daily.date.isna().any():
        raise ValueError("a reading row has no `date` (the forecast needs the month)")
    hist, X = deque(maxlen=R.HIST_MAX), []
    for _, r in daily.iterrows():
        R.push(hist, {"date": r.date, "chl": float(r.chl), "sal": float(sal), "clim": math.nan,
                      "temp": float(r.temp) if "temp" in inputs else math.nan,
                      "do": float(r.do) if "do" in inputs else math.nan})
        X.append(R.features(hist, {}))
    return pd.Series(model.prob(np.array(X, dtype=float)) if X else [], index=daily.index, dtype=float)


# --- one tank, day by day -----------------------------------------------------------------------
def dose_check(h2o2, do, blocked):
    """NEW (not in the firmware, which cannot see these readings): the checks before a peroxide
    dose. PROCEDURES 11: dose only if 0.5 mg/L or less is left; none this episode once more than
    2.8 mg/L was left; none while oxygen is below 4 mg/L. Returns (log event or None, words)."""
    if blocked:
        return "SKIP", f"NO dose: peroxide left was above {B.STOP_H2O2} mg/L in this episode (no more doses this episode)"
    if not math.isnan(do) and do < DO_MIN:
        return "SKIP", f"NO dose: oxygen {do:g} mg/L is below {DO_MIN:g} (air stays on or comes on)"
    if math.isnan(h2o2):
        return None, (f"dose is due, but today's peroxide reading is not in the log: measure it, log it "
                      f"(h2o2_mgL), run again. Dose only if it is {B.REDOSE_MAX} mg/L or less")
    if h2o2 > B.REDOSE_MAX:
        return "SKIP", f"NO dose: {h2o2:g} mg/L peroxide is left (above {B.REDOSE_MAX})"
    return "PULSE", f"dose now ({B.PULSE_MGL} mg/L)"


def run_tank(daily, stops, arm, p):
    """Steps one treated tank through every logged day and returns what happened on the LAST one.
    `daily` and `p` hold only days with a usable reading; days in between are stepped over."""
    start_rule, treatment = arm.split(":")
    w = daily.chl[(daily.index >= WARM_FROM) & (daily.index <= DAY_ON)]
    warm = float(w.mean()) if len(w) else None
    make = lambda: Reference(CHECK_DAYS, BLOOM, "H", warm, FLOOR, MAX_ON_DAYS[treatment], t_on=T_ON)  # noqa: E731
    ref, shadow = make(), make()   # shadow: an at-forecast tank on the same readings; its first START is the start signal
    signal = model_day = ep_start = None
    started_once = blocked = False
    out = {}
    for day, r in daily.iterrows():
        pd_, chl = float(p[day]), float(r.chl)
        if model_day is None and pd_ >= T_ON:
            model_day = day                                 # "the forecast fires": the first day p reaches 0.45
        out = dict(day=day, p=pd_, chl=chl, warm=warm, label="warm-up", dose=None, model_day=model_day,
                   signal=signal, ep_start=None, n=int(r.n))
        if day < DAY_ON:                                    # the device decides from day 21 (PROCEDURES Stage 13)
            if day >= DAY_ON - 2:                           # the backup rule needs the 2 days before; nothing can start
                ref.step(day, pd_, chl, start=False)
                shadow.step(day, pd_, chl, start=False)
            continue
        late = day > LAST_START_DAY                         # cool-down: no new start
        if signal is None and shadow.step(day, pd_, chl, start=False if late else None)[0] == "START":
            signal = (day, "model" if pd_ >= T_ON else "rule")   # forecast, or the backup rule (handover)
        start = None                                        # None = the mirror's own trigger (mode H)
        if late:
            start = False
        elif not started_once and start_rule == "at_bloom":       # NEW, Amendment 4 s3: first day above 10 ug/L
            start = chl > BLOOM
        elif not started_once and start_rule == "3_days_later":   # NEW, Amendment 4 s3: 3 days after the signal,
            start = chl > BLOOM or (signal is not None and day >= signal[0] + WAIT_DAYS)   # or above 10 ug/L first
        label, nxt, episodes = ref.step(day, pd_, chl, force_off=day in stops, start=start)
        if label == "START":
            ep_start, started_once, blocked = day, True, False
        dose = None
        if label in ("START", "ON") and "peroxide" in treatment:
            blocked = blocked or (not math.isnan(r.h2o2) and r.h2o2 > B.STOP_H2O2)
            if day - ep_start < MAX_DOSES:                  # NEW for air + peroxide: doses on episode days 0, 1, 2 only
                dose = dose_check(float(r.h2o2), float(r.do), blocked)
        out.update(label=label, dose=dose, signal=signal, ep_start=ep_start if label != "idle" else None,
                   next_check=nxt, episodes=episodes, stopped=day in stops and label == "OFF",
                   started_once=started_once)
    return out


# --- words --------------------------------------------------------------------------------------
def describe(arm, res, today):
    """(the action in plain words, the rows to add to the log) for one treated tank today."""
    start_rule, treatment = arm.split(":")
    air, per = "air" in treatment, "peroxide" in treatment
    rows, label, dose = [], res["label"], res["dose"]
    if res["model_day"] == today:
        rows.append("FORECAST, trigger = model")
    elif res["signal"] and res["signal"] == (today, "rule") and res["model_day"] is None:
        rows.append("FORECAST, trigger = rule")
    if label == "warm-up":
        act = f"warm-up (day {today}): no treatment before day {DAY_ON}"
        if res["model_day"] == today:
            act += ". The forecast fired during the warm-up: a false alarm, log it"
        return act, rows
    parts = []
    if label == "START":
        rows.append("START")
        parts.append("START air" if air else "START")
    elif label == "ON":
        rows.append("ON" + (", air_on_h = hours of air since the last row" if air else ""))
        parts.append("keep air ON" if air else "keep ON")
    elif label in ("OFF", "OFF_FLOOR", "STOP_MAX_ON"):
        why = ("safety stop in the log" if res["stopped"] else WORDS.get(label) or
               ("limit reached: 3 doses" if treatment == "peroxide" else "limit reached: 192 hours of air"))
        if not res["stopped"]:                              # the SAFETY_STOP row is already there
            rows.append(label + (", air_on_h = hours of air since the last row" if air else ""))
        parts.append(("air OFF" if air else "OFF: no more doses") + f" ({why})")
    else:
        wait = "nothing to do"
        if not res["started_once"] and today <= LAST_START_DAY:
            if start_rule == "at_bloom":
                wait += f" (starts the first day above {BLOOM:g} ug/L)"
            elif start_rule == "3_days_later" and res["signal"]:
                wait += f" (start signal on day {res['signal'][0]}: starts day {res['signal'][0] + WAIT_DAYS}, or above {BLOOM:g} ug/L first)"
        elif today > LAST_START_DAY:
            wait += f" (no new treatment after day {LAST_START_DAY})"
        parts.append(wait)
    if dose:
        if dose[0]:
            rows.append("PULSE, dose_mgL = " + f"{B.PULSE_MGL}" if dose[0] == "PULSE" else "SKIP")
        parts.append(dose[1])
    elif per and air and label in ("START", "ON"):
        parts.append(f"no dose today (doses are on the first {MAX_DOSES} days of an episode)")
    return "; ".join(parts), rows


def ph_limit(tabs, species, today):
    """PROCEDURES 11: the same alga's untreated tank's highest pH so far + 0.2, held in 8.6-9.0.
    None if no pH is logged for it."""
    v = [t["daily"].ph[t["daily"].index <= today].max() for t in tabs.values()
         if t["arm"] == "untreated" and t["species"] == species]
    v = [x for x in v if not pd.isna(x)]
    return min(max(max(v) + 0.2, PH_CAP[0]), PH_CAP[1]) if v else None


def decide(log, chlk, today, model, auto=None, inputs=MODEL_INPUTS, sal=math.nan):
    """Every tank of the tank run on day `today`. Returns a list of dicts in tank order:
    tank_id, arm, species, action, rows (log rows to add), flags, and the numbers behind them."""
    log = B.prepare(log)
    log = log[log.experiment == "tank_run"]
    if log.day.isna().any() or (log.day != log.day.round()).any():
        raise ValueError("tank_run rows need a whole-number `day` (days since day 0)")
    tabs = {}
    for (tid, sp, arm), g in log.groupby(["tank_id", "species", "arm"]):
        if arm != "untreated" and (":" not in arm or arm.split(":")[0] not in B.TANK_STARTS
                                   or arm.split(":")[1] not in B.TANK_TREATMENTS):
            raise ValueError(f"{tid}: unknown arm '{arm}' (use untreated or <start>:<treatment>, as bench_analysis layout prints)")
        k = chlk.get(sp)
        if k is None:
            raise ValueError(f"no calibration slope for '{sp}' (--chlk): the 10 ug/L line needs it; nothing was decided")
        g = g[g.day <= today]
        daily, stops, bad = tank_days(g, k)
        tabs[tid] = dict(arm=arm, species=sp, daily=daily, stops=stops, bad=bad)
    out = []
    for tid, t in sorted(tabs.items()):
        daily, arm = t["daily"], t["arm"]
        flags = []
        missing = [d for d in range(0, today) if d not in daily.index]
        if missing:
            flags.append(f"no usable reading on day(s) {', '.join(map(str, missing))}: stepped over, not filled in")
        if t["bad"]:
            flags.append(f"reading with no blank or below the blank on day(s) {', '.join(map(str, t['bad']))}: not used")
        row = dict(tank_id=tid, arm=arm, species=t["species"], flags=flags, rows=[], auto=tid == auto)
        if today not in daily.index:
            row["action"] = f"NO DECISION: no usable reading in the log for today (day {today}). Read the tank, log it, run again"
            out.append(row)
            continue
        r = daily.loc[today]
        if r.n > 1:
            flags.append(f"{int(r.n)} readings logged today: their mean is used, as bench_analysis does")
        row.update(chl=float(r.chl))
        if arm == "untreated":
            row["action"] = "untreated: no treatment"
            out.append(row)
            continue
        res = run_tank(daily, t["stops"], arm, forecast(daily, model, inputs, sal))
        row["action"], row["rows"] = describe(arm, res, today)
        row.update(p=res["p"], warm=res["warm"], label=res["label"])
        if res["warm"] is None and today >= DAY_ON:
            flags.append(f"no reading on days {WARM_FROM}-{DAY_ON}: no warm-up mean, so the floor stop and the backup rule are off")
        on = res["label"] in ("START", "ON")
        lim = ph_limit(tabs, t["species"], today)
        if on and not pd.isna(r.ph) and (r.ph < PH_MIN or (lim is not None and r.ph > lim) or r.ph > PH_CAP[1]):
            flags.append(f"SAFETY: pH {r.ph:g} is outside {PH_MIN} to {lim if lim is not None else PH_CAP[1]:g}: "
                         "treatment off; add a SAFETY_STOP row and run again")
        elif on and not pd.isna(r.ph) and lim is None and r.ph > PH_CAP[0]:
            flags.append(f"pH {r.ph:g} is above {PH_CAP[0]} and the untreated tank has no pH logged: work out the upper limit by hand")
        if on and not pd.isna(r.do) and r.do < DO_MIN:
            flags.append(f"SAFETY: oxygen {r.do:g} mg/L is below {DO_MIN:g}: no peroxide; air stays on or comes on")
        if tid == auto:
            if arm != "at_forecast:air_peroxide":
                flags.append("the device has no arm delay: it can only run an at_forecast tank")
            flags.append("AUTOMATIC tank: the ESP32 switches this one. This line is only a cross-check of its `L` line; "
                         "if they differ, do nothing by hand and write both down")
        out.append(row)
    return out


def day_zero(log):
    """The date of day 0, from the tank-run rows (date - day). All rows must agree."""
    t = log[(log.experiment.astype(str).str.strip() == "tank_run") & log.date.notna() & log.day.notna()]
    z = set((pd.to_datetime(t.date) - pd.to_timedelta(t.day.astype(float), unit="D")).dt.date)
    if len(z) != 1:
        raise ValueError(f"the tank-run rows do not agree on the date of day 0 ({sorted(map(str, z)) or 'no dated rows'}): "
                         "fix `date` / `day` in the log first")
    return z.pop()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--log", default=B.IN_LOG)
    ap.add_argument("--chlk", required=True, help="calibration slopes, e.g. dino=0.05,nanno=0.02,thal=0.05")
    ap.add_argument("--date", default=dt.date.today().isoformat(), help="the day to decide, YYYY-MM-DD (default today)")
    ap.add_argument("--auto", default=None, help="tank_id of the automatic tank (the ESP32 switches it)")
    ap.add_argument("--inputs", default="chl,temp,do", help="logged values that feed the forecast: chl[,temp][,do]")
    ap.add_argument("--sal", type=float, default=math.nan, help="one salinity for every tank (default: missing)")
    ap.add_argument("--fork", default=R.DEFAULT_FORK, help="the Narragansett repo (holds release/narragansett_bloom_model_v2.joblib)")
    a = ap.parse_args(argv)
    inputs = tuple(x.strip() for x in a.inputs.split(",") if x.strip() and x.strip() != "chl")
    if set(inputs) - set(MODEL_INPUTS):
        sys.exit(f"--inputs: use chl plus any of {list(MODEL_INPUTS)}")
    if not os.path.exists(a.log):
        sys.exit(f"no tank log at {a.log}")
    try:
        log = pd.read_csv(a.log)
        today = (dt.date.fromisoformat(a.date) - day_zero(log)).days
        res = decide(log, B.parse_chlk(a.chlk), today, R.Model(a.fork), a.auto, inputs, a.sal)
    except (ValueError, FileNotFoundError) as e:
        sys.exit(f"STOPPED, nothing decided: {e}")
    print(f"Tank decisions for {a.date} (day {today}). Forecast inputs: chl" + "".join(f", {x}" for x in inputs)
          + (f", salinity {a.sal:g} for every tank" if not math.isnan(a.sal) else "")
          + ". Missing inputs (oxygen or temperature not logged, salinity, climatology) are filled by the model "
            "with its training medians, as on the board.")
    for r in res:
        nums = "" if "chl" not in r else f"   [chl {r['chl']:.1f} ug/L" + (f", p {r['p']:.2f}" if "p" in r else "") + "]"
        print(f"\n{r['tank_id']} ({r['species']}, {r['arm']}){' AUTOMATIC' if r['auto'] else ''}: {r['action']}{nums}")
        for x in r["rows"]:
            print(f"    log a row with event = {x}")
        for x in r["flags"]:
            print(f"    FLAG: {x}")
    print("\nOne event per log row: put the first on today's reading row and add a row (same date, day, tank_id, "
          "no fl_counts) for each other one. Hand actions that differ from this list: log a HUMAN row.")


if __name__ == "__main__":
    main()
