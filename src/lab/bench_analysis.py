"""
bench_analysis.py -- the pre-registered analysis of the bench treatment experiments
==================================================================================
Computes every endpoint and every PASS / FAIL / INCONCLUSIVE decision for the flask screens, and
the descriptive per-tank numbers for the 14-tank run. The rules are in
notes/mitigation/BENCH_PREREG.md (Parts A and B, changed by Amendments 1 to 4; Amendment 4 is a
DRAFT and not in force yet) and their plain-language mirror notes/mitigation/PROCEDURES.md.
Every constant below names the section it comes from. Changing a number here after data exist is
a protocol change and must be logged as a dated amendment in the prereg.

Experiments (the `experiment` column) and their arms (the `arm` column):
    aeration_screen   27 x 1 L flasks: still / gentle / high (300 mL/min) x nanno / thal / dino x 3;
                      48 h of air, then 48 h of recovery; readings daily, 0 to 96 h
    peroxide_screen   39 x 250 mL flasks: ctrl, h2o2_0.8, h2o2_1.6, h2o2_3.2 (x 3 algae x 3) and
                      pulse3_0.8 (nanno x 3: 0.8 mg/L on days 0, 1 and 2); readings at 0, 24, 48
                      and 72 h; a regrowth tube from every flask at 72 h.
                      Plus 3 half-life flasks of plain seawater: arm seawater_h2o2, species none
    tank_run          14 x 6 L tanks, one per group, 45 days. Arms: untreated (dino, nanno, thal),
                      <start>:<treatment> for the 9 dino tanks with start = at_forecast /
                      3_days_later / at_bloom and treatment = air_peroxide / air / peroxide,
                      at_forecast:peroxide (nanno) and at_forecast:air (thal)

Algae (the `species` column): nanno (Nannochloropsis), thal (Thalassiosira), dino (the
store-bought dinoflagellate mix), none (plain seawater).

The measure is the fluorometer reading: LED on - off counts minus that day's clean-seawater
blank. There are no cell counts. Screens are judged on the percent change of each flask against
its own start, so they need no calibration. The tank run needs the reading in ug/L (the bloom
line is 10 ug/L), so it needs a calibration slope per alga, given with --chlk.

Input 1: tank_log.csv -- one row per vessel per reading or event (template: src/lab/templates/tank_log.csv)
    date               YYYY-MM-DD
    experiment         one of the three above
    arm                as listed above
    species            nanno | thal | dino | none
    tank_id            code from `layout` (e.g. AS07)
    replicate          1, 2, 3
    position           bench position from `layout`
    volume_L           water volume in the vessel
    day                days since day 0 (tank run; nutrients go in on day 21)
    timepoint_h        hours since treatment start (screens); either day or timepoint_h is enough
    fl_counts          fluorometer reading (LED on - off), mean of the 3 readings, raw counts
    fl_blank_counts    clean-seawater blank read the same day. Required: a row with no blank
                       gives no reading (write 0 only if the logged number is already blank-subtracted)
    temp_c, ph, do_mgL readings
    do_dawn            1 if the oxygen reading was taken at dawn (lights-on), else 0 / empty
    h2o2_mgL           peroxide left, kit or strip; a reading below the kit's lowest step = 0
    airflow_mL_min     measured airflow (aerated vessels)
    dose_mgL           H2O2 added at this row (PULSE rows), mg/L of vessel volume
    air_on_h           hours the air was ON since the previous row (tank run)
    event              FORECAST (the start signal fired) | START (an episode starts) | ON (the
                       episode is still on; an ON row while the tank is off also starts one)
                       | PULSE (one peroxide dose) | OFF | FLOOR_OFF | MAX_ON | SAFETY_STOP (an
                       episode ends) | SKIP (dose skipped) | REFILL | HUMAN (a person had to step
                       in). The device's own labels are accepted: OFF_FLOOR = FLOOR_OFF,
                       STOP_MAX_ON = MAX_ON, idle = no event. Any other word stops the run
    trigger            on FORECAST rows: model (forecast p reached 0.45) | rule (backup rule)
    grazers_seen       microscope check rows only: 1 if animals that eat algae were seen, else 0
    foreign_gt10pct    microscope check rows only (nanno, thal): 1 if other kinds of cells were
                       more than 10% of what was seen, else 0
    excluded           1 = exclude this vessel (fill exclusion_reason); see the prereg's rules
    exclusion_reason   contamination | equipment | crash | lost | other: <text>
    notes
    Every row needs experiment and tank_id. arm and species belong to the vessel: a row that
    leaves them empty takes them from the vessel's other rows.

Input 2: regrowth.csv -- one row per regrowth tube per read day (template: src/lab/templates/regrowth.csv)
    date, batch        batch = the tubes started together on one day, with their three check tubes
    tube_id            code on the tube
    role               sample | heat_killed | untreated_check | blank
    experiment, tank_id  the flask or tank the sample came from (sample rows)
    day                days since the tube was started: 0, 2, 4, 7, 14
    fl_counts          fluorometer reading of the tube, raw counts (the blank tube is subtracted here)
    h2o2_strip_mgL     peroxide strip reading of the vessel when the sample was taken
    notes
    Every row needs batch, tube_id, role and day; a sample row also needs an experiment and a
    tank_id that are in the tank log. A row that fails this stops the run.

Settings the documents leave open; each must be given, or the result that needs it is reported
as not defined:
    --chlk nanno=K,dino=K,thal=K   calibration slope per alga, ug/L per blank-subtracted count
    --size-order nanno,thal,dino   expected cell-size order for H5, smallest first
    --kit-lowest-step 0.1          the peroxide kit's lowest step, mg/L (half-life fit)

Outputs
    data/lab/bench/bench_results.csv   one row per endpoint, both analysis sets
    data/lab/bench/bench_tanks.csv     one row per tank, both analysis sets
    (stdout)                            the screen decisions and the tank table

Run from repo root:
    python src/lab/bench_analysis.py                                  # default data paths
    python src/lab/bench_analysis.py --log my_log.csv --regrowth my_tubes.csv --chlk nanno=0.02,dino=0.05
    python src/lab/bench_analysis.py layout --experiment tank_run --seed 20261221
"""
import argparse
import itertools
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

TEMPLATE_DIR = "src/lab/templates"
IN_LOG = "data/lab/bench/tank_log.csv"
IN_REGROWTH = "data/lab/bench/regrowth.csv"
OUT_CSV = "data/lab/bench/bench_results.csv"
OUT_TANKS = "data/lab/bench/bench_tanks.csv"

LOG_COLUMNS = ["date", "experiment", "arm", "species", "tank_id", "replicate", "position",
               "volume_L", "day", "timepoint_h", "fl_counts", "fl_blank_counts", "temp_c", "ph",
               "do_mgL", "do_dawn", "h2o2_mgL", "airflow_mL_min", "dose_mgL", "air_on_h",
               "event", "trigger", "grazers_seen", "foreign_gt10pct", "excluded",
               "exclusion_reason", "notes"]
REGROW_COLUMNS = ["date", "batch", "tube_id", "role", "experiment", "tank_id", "day", "fl_counts",
                  "h2o2_strip_mgL", "notes"]
REGROW_ROLES = ("sample", "heat_killed", "untreated_check", "blank")
EXPERIMENTS = ("aeration_screen", "peroxide_screen", "tank_run")
EVENTS = ("FORECAST", "START", "ON", "PULSE", "OFF", "FLOOR_OFF", "MAX_ON", "SAFETY_STOP", "SKIP",
          "REFILL", "HUMAN")
# the labels the device prints (hardware/buoy_esp32/loop_control.h loop_label) -> the names above
EVENT_ALIASES = {"OFF_FLOOR": "FLOOR_OFF", "STOP_MAX_ON": "MAX_ON", "IDLE": ""}
EPISODE_ENDS = ("OFF", "FLOOR_OFF", "MAX_ON", "SAFETY_STOP")
# algae: PROCEDURES 1 "The algae"; BENCH_PREREG Amendment 4 s1 and s10 (Akashiwo dropped)
SPECIES = {"nanno": "Nannochloropsis", "thal": "Thalassiosira", "dino": "dinoflagellate mix"}
MIX = "dino"                     # a mix on purpose: other algae are not contamination (PROCEDURES P16)

# --- pre-registered constants; the source of each is on its line ---------------------------
CONF = 0.95                      # BENCH_PREREG A2 / PROCEDURES P16: two-sided 95% Welch interval
TIME_TOL_H = 4.0                 # BENCH_PREREG B1: a reading counts for nominal time t within +/- 4 h
MIN_N = 2                        # BENCH_PREREG A7: fewer than 2 vessels in an arm -> INCONCLUSIVE
# exclusions (BENCH_PREREG A7, PROCEDURES P16; never based on the outcome)
CONTAM_RUN = 2                   # A7 / P16: grazers (or > 10% foreign cells) in 2 microscope checks in a row
CRASH_FRAC = 0.10                # Amendment 4 s9 / P16: tank day-21 reading under 10% of its day-0 reading
DOSE_OK = (0.5, 1.5)             # A7 / P16: first peroxide reading outside 50-150% of the planned dose
AIRFLOW_TOL = 0.25               # A7 / P16: airflow > 25% off target on 2 checks in a row
# validity check (it excludes nobody, it makes a comparison INCONCLUSIVE)
CONTROL_CRASH = 0.5              # BENCH_PREREG A8 / P16: control ends below half of its start
CONTROL_ARMS = ("still", "gentle", "ctrl")       # PROCEDURES 4: the screens' control flasks
# aeration screen (BENCH_PREREG B1, Amendment 1; PROCEDURES 8)
S1_T_H, S1_MARK, SPARED_MAX = 48.0, 0.30, 0.20   # B1: 48 h, 30% mark, diatom "not reduced" = cut < 20%
S1_ROUND_H = 24.0                # PROCEDURES 8: the 24 h reading shows what one air round does
S1_OFF_H, S1_END_H = 48.0, 96.0  # B1 / PROCEDURES 8: air off at 48 h, last reading at 96 h
S1_FLOW = {"high": 300.0}        # B1 / PROCEDURES 8: high = 300 mL/min (the only arm with a target)
# peroxide screen (BENCH_PREREG B2, Amendments 1-4; PROCEDURES 9)
S3_T_H, S3_MARK, S3_REP_T_H = 72.0, 0.50, 24.0   # B2: 72 h, 50% mark; replication of the source at 24 h
S3_REGROW_MARK = 0.25            # Amendment 2 s5, Amendment 3 s2, Amendment 4 s9: regrowth cut >= 25%
NOMINAL_DOSE = {"h2o2_0.8": 0.8, "h2o2_1.6": 1.6, "h2o2_3.2": 3.2, "pulse3_0.8": 0.8,
                "seawater_h2o2": 0.8}            # Amendment 1 (39 + 3 flasks); PROCEDURES 9 setup
H5_T_H, H5_DOSES, H5_FAIL_N = 24.0, (0.8, 1.6, 3.2), 1   # Amendment 1: PASS at all 3 doses, FAIL at <= 1
H5_SPARED_DOSE = 0.8             # Amendment 1: both larger algae cut < 20% at 0.8 mg/L
PULSE_MGL, REDOSE_MAX, STOP_H2O2 = 0.8, 0.5, 2.8  # BENCH_PREREG A9, B2; PROCEDURES P8
# peroxide half-life (BENCH_PREREG B3; PROCEDURES 9 "Half-life test")
HALF_LIFE_FIT_H, HALF_LIFE_MIN_READS = 24.0, 3   # B3: fit over 0-24 h, at least 3 readings
HALF_LIFE_DAILY_MAX_H = 24 * np.log(2) / np.log(PULSE_MGL / REDOSE_MAX)   # B3: 35.4 h
EXPECTED_HALF_LIFE_H = (2.4, 14.4)               # B3 "Expected" (src/sim/method_params.csv)
# regrowth test (BENCH_PREREG Amendment 2 s5, Amendment 4 s9-10; PROCEDURES P7)
REGROW_DAY, REGROW_LATE_DAY = 7, 14              # P7: day 7 decides; day 14 is extra (slow recovery)
DETECT_SD = 3.0                  # Amendment 2 s5 / P7: blank mean + 3 x the blank's spread
MIN_DETECT_COUNTS = 1.0 / 3      # BENCH_PREREG Amendment 5 (2026-12-08, before any data): the smallest value
#                                  3 x the blank's spread may take, one step of a logged reading (the mean of
#                                  3 whole-count readings). Without it a blank tube that reads the same every
#                                  day gives a spread of 0 and a no-regrowth tube has no growth ratio
REGROW_CHECK_X = 4.0             # Amendment 2 s5 / P7: untreated check tube reaches 4 x its day-0 reading
# tank run (BENCH_PREREG Amendment 4 s2-6, DRAFT; PROCEDURES 11 and Stage 17)
BLOOM_LINE_UGL = 10.0            # Amendment 4 s3 / PROCEDURES 11: a bloom is chlorophyll above 10 ug/L
WARM_FROM, NUTRIENTS_DAY, RUN_END = 14, 21, 45   # Amendment 2 s2 (warm-up mean = days 14-21); PROCEDURES 11
FLOOR = 0.80                     # BENCH_PREREG A9 / PROCEDURES 11: below 80% of the warm-up mean
TANK_STARTS = {"at_forecast": "starts the day the forecast fires",
               "3_days_later": "starts 3 days after the forecast fires",
               "at_bloom": "starts the day the tank crosses the bloom line"}
TANK_TREATMENTS = {"air_peroxide": "air + peroxide", "air": "air", "peroxide": "peroxide"}

# BENCH_PREREG Amendment 1 (27 and 39 + 3 flasks), Amendment 4 s2 (14 tanks); PROCEDURES 8, 9, 11
DESIGNS = {
    "aeration_screen": [(a, s, 3) for a in ("still", "gentle", "high") for s in SPECIES],
    "peroxide_screen": [(a, s, 3) for a in ("ctrl", "h2o2_0.8", "h2o2_1.6", "h2o2_3.2")
                        for s in SPECIES]
                       + [("pulse3_0.8", "nanno", 3), ("seawater_h2o2", "none", 3)],
    "tank_run": [("untreated", s, 1) for s in ("dino", "nanno", "thal")]
                + [(f"{st}:{tr}", "dino", 1) for st in TANK_STARTS for tr in TANK_TREATMENTS]
                + [("at_forecast:peroxide", "nanno", 1), ("at_forecast:air", "thal", 1)],
}
ID_PREFIX = {"aeration_screen": "AS", "peroxide_screen": "PS", "tank_run": "TK"}
ARM_LABEL = {"still": "still (no air)", "gentle": "gentle air (a few bubbles a second)",
             "high": "high air (300 mL/min)", "ctrl": "0 mg/L (control)",
             "h2o2_0.8": "0.8 mg/L peroxide, once", "h2o2_1.6": "1.6 mg/L peroxide, once",
             "h2o2_3.2": "3.2 mg/L peroxide, once",
             "pulse3_0.8": "0.8 mg/L peroxide on days 0, 1 and 2",
             "seawater_h2o2": "0.8 mg/L peroxide, once (half-life flask)", "untreated": "untreated"}


# --- arithmetic ---------------------------------------------------------------------------
def welch(x, y, conf=CONF):
    """mean(x) - mean(y) with a Welch t interval. Returns (diff, lo, hi, df)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    d = x.mean() - y.mean()
    vx, vy = x.var(ddof=1) / len(x), y.var(ddof=1) / len(y)
    se = np.sqrt(vx + vy)
    if se == 0:
        return d, d, d, np.inf
    den = (vx ** 2 / (len(x) - 1) if vx > 0 else 0.0) + (vy ** 2 / (len(y) - 1) if vy > 0 else 0.0)
    df = (vx + vy) ** 2 / den
    t = stats.t.ppf(0.5 + conf / 2, df)
    return d, d - t * se, d + t * se, df


def perm_p(x, y, alternative="greater"):
    """Exact one-sided permutation p for mean(x) - mean(y) over every relabelling.
    With 3 vs 3 there are 20 relabellings, so the smallest possible p is 0.05 (BENCH_PREREG A2:
    printed as a check, it decides nothing)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    pool, nx = np.concatenate([x, y]), len(x)
    obs = x.mean() - y.mean()
    diffs = []
    for idx in itertools.combinations(range(len(pool)), nx):
        m = np.zeros(len(pool), bool)
        m[list(idx)] = True
        diffs.append(pool[m].mean() - pool[~m].mean())
    diffs = np.array(diffs)
    eps = 1e-12
    hit = diffs >= obs - eps if alternative == "greater" else diffs <= obs + eps
    return hit.mean()


def decide(est, lo, hi, mark):
    """The one decision rule for effect hypotheses (BENCH_PREREG A3; PROCEDURES 2 glossary).
    PASS: estimate >= mark AND lower 95% bound > 0.  FAIL: upper 95% bound < mark."""
    if np.isnan(est):
        return "INCONCLUSIVE"
    if est >= mark and lo > 0:
        return "PASS"
    if hi < mark:
        return "FAIL"
    return "INCONCLUSIVE"


def by_point(res, met):
    """A rule on the point estimate alone (diatom 'not reduced', regrowth cut >= 25%): PASS if
    met, FAIL if not, INCONCLUSIVE if there is no valid estimate."""
    if np.isnan(res["estimate"]) or res.get("invalid"):
        return dict(res, decision="INCONCLUSIVE", point=True)
    return dict(res, decision="PASS" if met else "FAIL", point=True)


def cut_compare(trt, ctl, mark):
    """Percent cut of a treated arm vs its control from per-vessel log ratios (BENCH_PREREG A2;
    PROCEDURES P16). cut = 1 - exp(mean log trt - mean log ctl); interval from Welch on the logs."""
    trt, ctl = np.asarray(trt, float), np.asarray(ctl, float)
    if len(trt) < MIN_N or len(ctl) < MIN_N:
        return dict(estimate=np.nan, lo=np.nan, hi=np.nan, perm_p=np.nan,
                    n=f"{len(trt)} v {len(ctl)}", decision="INCONCLUSIVE",
                    note=f"fewer than {MIN_N} valid vessels in an arm")
    d, dlo, dhi, _ = welch(trt, ctl)
    est, lo, hi = 1 - np.exp(d), 1 - np.exp(dhi), 1 - np.exp(dlo)
    return dict(estimate=est, lo=lo, hi=hi, perm_p=perm_p(trt, ctl, "less"),
                n=f"{len(trt)} v {len(ctl)}", decision=decide(est, lo, hi, mark), note="")


# --- loading -------------------------------------------------------------------------------
def _time_cols(df):
    df = df.copy()
    for c in ("day", "timepoint_h"):
        if c not in df:
            df[c] = np.nan
    df["t_h"] = df.timepoint_h.astype(float).where(df.timepoint_h.notna(), df.day.astype(float) * 24)
    df["day"] = df.t_h / 24
    return df


def load(log_path=IN_LOG, regrowth_path=IN_REGROWTH):
    reg = pd.read_csv(regrowth_path) if os.path.exists(regrowth_path) else pd.DataFrame(columns=REGROW_COLUMNS)
    return pd.read_csv(log_path), reg


def _text(s):
    """A text column with spaces trimmed and empty cells as NaN."""
    t = s.where(s.isna(), s.astype(str).str.strip())
    return t.where(t != "", np.nan)


def _file_rows(mask):
    """The spreadsheet row numbers (the header is row 1) of the rows where mask is True."""
    at = np.flatnonzero(np.asarray(mask))
    return ", ".join(str(i + 2) for i in at[:10]) + (" ..." if len(at) > 10 else "")


def _need(df, cols, what):
    for c in cols:
        b = df[c].isna()
        if b.any():
            raise ValueError(f"{what}: {int(b.sum())} row(s) with no {c} (file rows {_file_rows(b)})")


def prepare(log):
    """Adds the time columns and the reading: fl_net = fl_counts - that day's blank (PROCEDURES P4).
    A row with no blank has no reading; nothing is assumed in its place.
    Every row must count for its vessel, so a row with no experiment or tank_id, a vessel with no
    arm or species (or two different ones), and an unknown event all stop the run."""
    missing = [c for c in ("experiment", "arm", "species", "tank_id") if c not in log]
    if missing:
        raise ValueError(f"missing columns: {missing}")
    log = _time_cols(log)
    for c in LOG_COLUMNS:
        if c not in log:
            log[c] = np.nan
    for c in ("experiment", "arm", "species", "tank_id"):
        log[c] = _text(log[c])
    _need(log, ("experiment", "tank_id"), "tank log")
    unknown = sorted(set(log.experiment) - set(EXPERIMENTS))
    if unknown:
        raise ValueError(f"unknown experiment(s) {unknown}; use one of {list(EXPERIMENTS)}")
    for c in ("arm", "species"):         # event and microscope-check rows may leave these empty
        by = log.groupby(["experiment", "tank_id"])[c]
        n = by.nunique()
        for bad, why in ((n[n > 1], f"more than one {c} logged for"), (n[n == 0], f"no {c} on any row of")):
            if len(bad):
                raise ValueError(f"{why} {', '.join(f'{e} {t}' for e, t in bad.index)}")
        log[c] = by.transform("first")
    ev = log.event.fillna("").astype(str).str.strip().str.upper().replace(EVENT_ALIASES)
    unknown = sorted(set(ev) - set(EVENTS) - {""})
    if unknown:
        raise ValueError(f"unknown event(s) {unknown}; use one of {list(EVENTS)}")
    log["event"] = ev.where(ev != "", np.nan)
    log["fl_net"] = log.fl_counts.astype(float) - log.fl_blank_counts.astype(float)
    return log


# --- regrowth test (BENCH_PREREG Amendment 2 s5, Amendment 4 s9-10; PROCEDURES P7) ---------
TUBE_COLUMNS = ["batch", "tube_id", "role", "experiment", "tank_id", "f0", "f7", "f14", "growth",
                "no_regrowth", "slow_recovery", "batch_ok", "batch_note"]


def prepare_regrowth(reg, log=None):
    """One row per regrowth tube. With `log` (the prepared tank log), a sample tube whose
    experiment and tank_id are not in the log stops the run, as a mistyped code would otherwise
    drop the tube without a word.
    f0, f7, f14  the tube's reading on days 0, 7 and 14 minus the blank tube's reading that day
    no_regrowth  True if the day-7 reading is no higher than the blank tube's mean + 3 x its
                 spread (the blank's readings up to day 7). Read here on the raw scale: the
                 tube's own day-7 reading against that limit. Its f7 is then set to the limit
                 (3 x the spread once the blank is subtracted) for the growth ratio. 3 x the
                 spread is never taken as less than MIN_DETECT_COUNTS, so a blank that reads the
                 same every day still gives a limit and a growth ratio
    growth       f7 / f0, how many times the tube grew (P7 step 6)
    slow_recovery  no regrowth at day 7, but the day-14 reading is above the same limit
    batch_ok     the batch's heat-killed tube shows no regrowth AND its untreated check tube
                 reached 4 x its day-0 reading by day 7. If not, the batch decides nothing."""
    if reg is None or not len(reg):
        return pd.DataFrame(columns=TUBE_COLUMNS)
    missing = [c for c in ("batch", "tube_id", "role", "day", "fl_counts") if c not in reg]
    if missing:
        raise ValueError(f"regrowth file is missing columns: {missing}")
    bad = sorted(set(reg.role.dropna()) - set(REGROW_ROLES))
    if bad:
        raise ValueError(f"unknown regrowth role(s) {bad}; use one of {list(REGROW_ROLES)}")
    reg = reg.copy()
    for c in REGROW_COLUMNS:
        if c not in reg:
            reg[c] = np.nan
    for c in ("batch", "tube_id", "role", "experiment", "tank_id"):
        reg[c] = _text(reg[c])
    _need(reg, ("batch", "tube_id", "role", "day"), "regrowth file")
    smp = reg[reg.role == "sample"]
    for c in ("experiment", "tank_id"):
        b = (reg.role == "sample") & reg[c].isna()
        if b.any():
            raise ValueError(f"regrowth file: {int(b.sum())} sample row(s) with no {c} (file rows {_file_rows(b)})")
    unknown = sorted(set(smp.experiment) - set(EXPERIMENTS))
    if unknown:
        raise ValueError(f"regrowth file: unknown experiment(s) {unknown}; use one of {list(EXPERIMENTS)}")
    if log is not None:
        lost = sorted(set(zip(smp.experiment, smp.tank_id)) - set(zip(log.experiment, log.tank_id)))
        if lost:
            raise ValueError("regrowth tubes for tank_id(s) not in the tank log: "
                             + ", ".join(f"{e} {t}" for e, t in lost))
    rows = []
    for b, g in reg.groupby("batch"):
        blank = g[g.role == "blank"].groupby("day").fl_counts.mean()
        bl = blank[blank.index <= REGROW_DAY]
        # 3 x the blank's spread once the blank is subtracted; see MIN_DETECT_COUNTS
        det = max(DETECT_SD * bl.std(ddof=1), MIN_DETECT_COUNTS) if len(bl) >= 2 else np.nan
        limit = bl.mean() + det if len(bl) >= 2 else np.nan
        tubes = []
        for (tid, role), tg in g[g.role != "blank"].groupby(["tube_id", "role"]):
            raw = tg.groupby("day").fl_counts.mean()
            net = raw - blank.reindex(raw.index)
            f0, f7, f14 = (net.get(d, np.nan) for d in (0, REGROW_DAY, REGROW_LATE_DAY))
            raw7, raw14 = raw.get(REGROW_DAY, np.nan), raw.get(REGROW_LATE_DAY, np.nan)
            none = None if (np.isnan(limit) or np.isnan(raw7)) else bool(raw7 <= limit)
            f7_used = det if none else f7
            growth = f7_used / f0 if (f0 > 0 and f7_used > 0) else np.nan
            slow = bool(none and not np.isnan(raw14) and raw14 > limit)
            tubes.append(dict(batch=b, tube_id=tid, role=role, experiment=tg.experiment.iloc[0],
                              tank_id=tg.tank_id.iloc[0], f0=f0, f7=f7, f14=f14, growth=growth,
                              no_regrowth=none, slow_recovery=slow))
        why = []
        hk = [x for x in tubes if x["role"] == "heat_killed"]
        un = [x for x in tubes if x["role"] == "untreated_check"]
        if np.isnan(limit):
            why.append("blank tube has fewer than 2 readings up to day 7 (no detection limit)")
        if not hk:
            why.append("no heat-killed tube")
        elif not all(x["no_regrowth"] is True for x in hk):
            why.append("heat-killed tube not shown to have no regrowth")
        if not un:
            why.append("no untreated check tube")
        elif not all(x["f0"] > 0 and x["f7"] >= REGROW_CHECK_X * x["f0"] for x in un):
            why.append(f"untreated check tube did not reach {REGROW_CHECK_X:g} x its day-0 reading")
        for x in tubes:
            x.update(batch_ok=not why, batch_note="; ".join(why))
        rows += tubes
    return pd.DataFrame(rows, columns=TUBE_COLUMNS)


def regrowth_compare(tubes, exp, trt_ids, ctl_ids, mark):
    """Regrowth cut, treated vs untreated tubes: 1 - exp(mean ln growth_trt - mean ln growth_ctl)
    (Amendment 2 s5 form, on the growth ratio of Amendment 4 s9). A batch whose checks failed
    makes the result INCONCLUSIVE and it decides nothing."""
    s = tubes[(tubes.role == "sample") & (tubes.experiment == exp)]
    a, b = s[s.tank_id.isin(list(trt_ids))], s[s.tank_id.isin(list(ctl_ids))]
    none = dict(estimate=np.nan, lo=np.nan, hi=np.nan, perm_p=np.nan, n=f"{len(a)} v {len(b)}",
                decision="INCONCLUSIVE", invalid=True)
    if not len(a) or not len(b):
        return dict(none, note="no regrowth tubes for this comparison")
    used = pd.concat([a, b])
    if not used.batch_ok.all():
        return dict(none, note="regrowth batch check failed: "
                               + "; ".join(sorted(set(used[~used.batch_ok.astype(bool)].batch_note)))
                               + " (batch decides nothing)")
    res = cut_compare(np.log(a.growth.dropna().astype(float)), np.log(b.growth.dropna().astype(float)), mark)
    notes = [res["note"]]
    if used.growth.isna().any():
        notes.append(f"{int(used.growth.isna().sum())} tube(s) with no day-0 or day-7 reading left out")
    if (a.no_regrowth == True).any():   # noqa: E712  (object column holding True / False / None)
        notes.append(f"{int((a.no_regrowth == True).sum())} treated tube(s): no regrowth within 7 days")  # noqa: E712
    if a.slow_recovery.astype(bool).any():
        notes.append(f"{int(a.slow_recovery.astype(bool).sum())} treated tube(s): slow recovery (growth at day 14)")
    res["note"] = "; ".join(x for x in notes if x)
    res["invalid"] = bool(np.isnan(res["estimate"]))
    return res


# --- exclusions (BENCH_PREREG A7 as changed by Amendment 4 s9; PROCEDURES P16) --------------
def exclusions(log):
    """Returns {(experiment, tank_id): reason}. Manual flags plus the automatic rules.
    Equipment failure, a lost vessel and a tank too low for the sensor to read are logged by hand
    in the `excluded` column."""
    out = {}
    for _, r in log[log.excluded.fillna(0).astype(float) == 1].iterrows():
        out.setdefault((r.experiment, r.tank_id), f"manual: {r.exclusion_reason}")
    chk = log[log.grazers_seen.notna() | log.foreign_gt10pct.notna()]
    for (e, t, sp), g in chk.groupby(["experiment", "tank_id", "species"]):
        g = g.sort_values("t_h")
        bad = g.grazers_seen.fillna(0).astype(float) >= 1
        if sp != MIX:
            bad = bad | (g.foreign_gt10pct.fillna(0).astype(float) >= 1)
        if (bad.astype(int).rolling(CONTAM_RUN).sum() >= CONTAM_RUN).any():
            out.setdefault((e, t), "auto: grazers in 2 microscope checks in a row" if sp == MIX
                           else "auto: contamination in 2 microscope checks in a row")
    tl = log[(log.experiment == "tank_run") & log.fl_net.notna()]
    for t, g in tl.groupby("tank_id"):
        d0, d21 = g[g.day == 0].fl_net, g[g.day == NUTRIENTS_DAY].fl_net
        if len(d0) and len(d21) and d0.mean() > 0 and d21.mean() < CRASH_FRAC * d0.mean():
            out.setdefault(("tank_run", t), "auto: crashed before nutrients-in (day 21 under 10% of day 0)")
    sl = log[(log.experiment == "peroxide_screen") & log.h2o2_mgL.notna() & (log.t_h >= 0)
             & log.arm.isin(list(NOMINAL_DOSE))]
    for (t, arm), g in sl.groupby(["tank_id", "arm"]):
        r = g.sort_values("t_h").h2o2_mgL.iloc[0] / NOMINAL_DOSE[arm]
        if not DOSE_OK[0] <= r <= DOSE_OK[1]:
            out.setdefault(("peroxide_screen", t), f"auto: dose error (first reading {r:.0%} of planned)")
    al = log[(log.experiment == "aeration_screen") & log.arm.isin(list(S1_FLOW))]
    for (t, arm), g in al.groupby(["tank_id", "arm"]):
        g = g[g.airflow_mL_min.notna() & (g.t_h <= S1_OFF_H)].sort_values("t_h")
        off = (g.airflow_mL_min / S1_FLOW[arm] - 1).abs() > AIRFLOW_TOL
        if (off.astype(int).rolling(2).sum() >= 2).any():
            out.setdefault(("aeration_screen", t), "auto: airflow off target on 2 checks")
    return out


# --- result rows ---------------------------------------------------------------------------
def row(exp, hid, role, endpoint, res, mark, units, note=""):
    r = dict(experiment=exp, hypothesis=hid, role=role, endpoint=endpoint, units=units,
             estimate=np.nan, lo=np.nan, hi=np.nan, mark=mark, n="", perm_p=np.nan,
             decision="REPORTED", note=note)
    r.update({k: v for k, v in res.items() if k in r})
    r["note"] = "; ".join(x for x in (res.get("note", ""), note) if x)
    if r["decision"] == "PASS" and not res.get("point") and not np.isnan(r["lo"]) and not np.isnan(r["mark"]):
        # BENCH_PREREG A3: printed for every PASS decided by the interval rule
        r["note"] = "; ".join(x for x in (r["note"], "whole interval clears the mark" if r["lo"] >= r["mark"]
                                          else "interval does not clear the mark (underpowered)") if x)
    return r


def reported(exp, hid, endpoint, value, units, note="", lo=np.nan, hi=np.nan, n=""):
    return dict(experiment=exp, hypothesis=hid, role="reported", endpoint=endpoint, units=units,
                estimate=value, lo=lo, hi=hi, mark=np.nan, n=n, perm_p=np.nan,
                decision="REPORTED", note=note)


# --- screens -------------------------------------------------------------------------------
def _at(g, t_h):
    """log reading closest to nominal time t_h within TIME_TOL_H, else NaN."""
    d = (g.t_h - t_h).abs()
    if not len(d) or d.min() > TIME_TOL_H:
        return np.nan
    return np.log(g.loc[d.idxmin(), "fl_net"])


def screen_ratios(log, exp, t_h):
    """Per flask r = ln(reading at t / reading at 0 h). Returns DataFrame tank_id, arm, species, lr.
    A reading at or below the blank has no logarithm: that flask has no value at that time."""
    rows = []
    s = log[(log.experiment == exp) & (log.fl_net > 0)]
    for (t, arm, sp), g in s.groupby(["tank_id", "arm", "species"]):
        rows.append(dict(tank_id=t, arm=arm, species=sp, lr=_at(g, t_h) - _at(g, 0.0)))
    return pd.DataFrame(rows, columns=["tank_id", "arm", "species", "lr"]).dropna()


def _arm(r, arm, sp):
    return r[(r.arm == arm) & (r.species == sp)].lr.to_numpy()


def _screen_cut(r, trt, ctl, sp, mark):
    res = cut_compare(_arm(r, trt, sp), _arm(r, ctl, sp), mark)
    c = _arm(r, ctl, sp)
    if ctl in CONTROL_ARMS and len(c) and np.exp(c.mean()) < CONTROL_CRASH:
        res.update(decision="INCONCLUSIVE", invalid=True,
                   note=f"control {ctl} crashed (end / start {np.exp(c.mean()):.2f})")
    return res


def _secondary(exp, hid, endpoint, res, note=""):
    return row(exp, hid, "secondary", endpoint, dict(res, decision="REPORTED"), np.nan, "fraction", note)


def aeration_screen(log):
    exp, out = "aeration_screen", []
    sl = log[log.experiment == exp]
    if not len(sl):
        return out
    r24, r48 = screen_ratios(log, exp, S1_ROUND_H), screen_ratios(log, exp, S1_T_H)
    s1a = _screen_cut(r48, "high", "still", "dino", S1_MARK)
    out.append(row(exp, "S1a", "primary (part 1)", "dinoflagellate mix reading 48 h, high vs still, % cut",
                   s1a, S1_MARK, "fraction"))
    s1b = _screen_cut(r48, "high", "still", "thal", SPARED_MAX)
    s1b = by_point(s1b, s1b["estimate"] < SPARED_MAX)
    out.append(row(exp, "S1b", "primary (part 2)", "Thalassiosira reading 48 h, high vs still, % cut",
                   s1b, SPARED_MAX, "fraction", "not reduced = point cut < 20%"))
    if s1a["decision"] == "PASS" and s1b["decision"] == "PASS":
        joint = "PASS"
    elif s1a["decision"] == "FAIL" or s1b["decision"] == "FAIL":
        joint = "FAIL"
    else:
        joint = "INCONCLUSIVE"
    out.append(row(exp, "S1", "PRIMARY", "S1a PASS and Thalassiosira not reduced",
                   dict(decision=joint), np.nan, ""))
    for sp in SPECIES:
        out.append(_secondary(exp, "S1-sec", f"{sp} reading 48 h, high vs gentle, % cut",
                              _screen_cut(r48, "high", "gentle", sp, 0.0), "stirring vs CO2"))
        if sp == "nanno":
            out.append(_secondary(exp, "S1-sec", f"{sp} reading 48 h, high vs still, % cut",
                                  _screen_cut(r48, "high", "still", sp, 0.0)))
        out.append(_secondary(exp, "S1-round", f"{sp} reading 24 h, high vs still, % cut",
                              _screen_cut(r24, "high", "still", sp, 0.0), "one air round (two = the 48 h cut)"))
    out += _recovery(sl, exp)
    for sp in SPECIES:
        ph = sl[(sl.species == sp) & ((sl.t_h - S1_T_H).abs() <= TIME_TOL_H)]
        a, b = ph[ph.arm == "high"].ph.dropna(), ph[ph.arm == "still"].ph.dropna()
        if len(a) >= MIN_N and len(b) >= MIN_N:
            d, lo, hi, _ = welch(a, b)
            out.append(reported(exp, "S1-pH", f"{sp} pH 48 h, high minus still", d, "pH", "CO2 check",
                                lo, hi, f"{len(a)} v {len(b)}"))
        dw = sl[(sl.species == sp) & (sl.do_dawn.fillna(0) == 1) & (sl.t_h >= S1_T_H - TIME_TOL_H)]
        a, b = dw[dw.arm == "high"].do_mgL.dropna(), dw[dw.arm == "still"].do_mgL.dropna()
        if len(a) >= MIN_N and len(b) >= MIN_N:
            d, lo, hi, _ = welch(a, b)
            out.append(reported(exp, "S1-DO", f"{sp} dawn oxygen after 48 h, high minus still", d, "mg/L",
                                "", lo, hi, f"{len(a)} v {len(b)}"))
    return out


def _recovery(sl, exp):
    """Days after the air goes off until a bubbled arm's reading reaches the still arm's 48 h
    reading, from the daily readings (BENCH_PREREG Amendment 2 s3). Arm reading = geometric mean
    of its flasks (the log-scale averaging of PROCEDURES P16)."""
    out = []
    s = sl[sl.fl_net > 0].assign(tn=lambda d: (d.t_h / 24).round() * 24, lf=lambda d: np.log(d.fl_net))
    s = s[(s.t_h - s.tn).abs() <= TIME_TOL_H]
    for sp in SPECIES:
        still = s[(s.species == sp) & (s.arm == "still") & (s.tn == S1_OFF_H)]
        if not len(still):
            continue
        target = still.lf.mean()
        for arm in ("gentle", "high"):
            g = s[(s.species == sp) & (s.arm == arm) & (s.tn >= S1_OFF_H) & (s.tn <= S1_END_H)]
            if not len(g):
                continue
            gm = g.groupby("tn").lf.mean().sort_index()
            hit = gm[gm >= target]
            val = (hit.index[0] - S1_OFF_H) / 24 if len(hit) else np.nan
            note = "" if len(hit) else f"not reached by {S1_END_H:.0f} h (> {(S1_END_H - S1_OFF_H) / 24:.0f} days)"
            out.append(reported(exp, "S1-recovery", f"{sp} {arm}: days after air off to reach still's 48 h reading",
                                val, "days", note))
    return out


def _ids(log, exp, arm, sp):
    s = log[(log.experiment == exp) & (log.arm == arm) & (log.species == sp)]
    return list(s.tank_id.unique())


def peroxide_screen(log, tubes, size_order=None):
    exp, out = "peroxide_screen", []
    sl = log[(log.experiment == exp) & (log.species != "none")]
    if not len(sl):
        return out
    r24, r72 = screen_ratios(log, exp, S3_REP_T_H), screen_ratios(log, exp, S3_T_H)
    cut = _screen_cut(r72, "pulse3_0.8", "ctrl", "nanno", S3_MARK)
    out.append(row(exp, "S3-cut", "primary (part 1)",
                   "Nannochloropsis reading 72 h, 3 x 0.8 mg/L vs ctrl, % cut", cut, S3_MARK, "fraction"))
    rg = regrowth_compare(tubes, exp, _ids(log, exp, "pulse3_0.8", "nanno"), _ids(log, exp, "ctrl", "nanno"),
                          S3_REGROW_MARK)
    rg = by_point(rg, rg["estimate"] >= S3_REGROW_MARK)
    out.append(row(exp, "S3-regrowth", "primary (part 2)",
                   "Nannochloropsis regrowth (day 7 / day 0), 3 x 0.8 mg/L vs ctrl, % cut", rg, S3_REGROW_MARK,
                   "fraction", "point estimate rule (>= 25%)"))
    joint_note = ""
    if cut["decision"] == "FAIL":
        joint = "FAIL"
    elif cut["decision"] == "PASS" and rg["decision"] == "PASS":
        joint = "PASS"
    else:
        joint = "INCONCLUSIVE"
        if cut["decision"] == "PASS":
            joint_note = ("cells bleached or damaged, not killed" if rg["decision"] == "FAIL"
                          else "sensor cut passed but there is no valid regrowth result")
    out.append(row(exp, "S3", "PRIMARY", "3-dose sensor cut PASS and regrowth cut >= 25%",
                   dict(decision=joint), np.nan, "", joint_note))
    rep = _screen_cut(r24, "h2o2_1.6", "ctrl", "nanno", S3_MARK)
    out.append(row(exp, "S3-rep", "secondary", "Nannochloropsis 24 h, single 1.6 mg/L vs ctrl, % cut",
                   rep, S3_MARK, "fraction", "source replication"))
    for sp in ("thal", "dino"):
        res = _screen_cut(r24, "h2o2_1.6", "ctrl", sp, SPARED_MAX)
        res = by_point(res, res["estimate"] < SPARED_MAX)
        out.append(row(exp, "S3-rep-spared", "secondary", f"{sp} 24 h, 1.6 mg/L vs ctrl, % cut",
                       res, SPARED_MAX, "fraction", "spared = point cut < 20%"))
    c24 = _screen_cut(r24, "h2o2_0.8", "ctrl", "nanno", S3_MARK)
    c72 = _screen_cut(r72, "h2o2_0.8", "ctrl", "nanno", S3_MARK)
    out.append(_secondary(exp, "S3-0.8", "Nannochloropsis single 0.8 mg/L, % cut at 24 h", c24))
    out.append(_secondary(exp, "S3-0.8", "Nannochloropsis single 0.8 mg/L, % cut at 72 h", c72,
                          "" if np.isnan(c24["estimate"]) or np.isnan(c72["estimate"])
                          else ("transient" if c72["estimate"] < c24["estimate"] else "not transient")))
    out.append(_secondary(exp, "S3-pulses-vs-1.6", "Nannochloropsis 72 h, 3 x 0.8 vs single 1.6, % lower",
                          _screen_cut(r72, "pulse3_0.8", "h2o2_1.6", "nanno", 0.0)))
    out += _h5(r24, size_order)
    for sp in SPECIES:
        for arm in ("h2o2_0.8", "h2o2_1.6", "h2o2_3.2"):
            res = regrowth_compare(tubes, exp, _ids(log, exp, arm, sp), _ids(log, exp, "ctrl", sp), 0.0)
            out.append(_secondary(exp, "regrowth", f"{sp} regrowth (day 7 / day 0), {arm} vs ctrl, % cut", res,
                                  "reported, not tested"))
    out.append(reported(exp, "S3-choice", f"tank peroxide dose: {_tank_dose(joint, r72)}", np.nan, ""))
    return out


def _tank_dose(s3, r72):
    """BENCH_PREREG B2 'What it decides' as changed by Amendment 3 s3; PROCEDURES 9."""
    if s3 == "PASS":
        return "0.8 mg/L, up to 3 doses (S3 passed)"
    c16 = _screen_cut(r72, "h2o2_1.6", "ctrl", "nanno", S3_MARK)
    if c16["decision"] == "PASS":
        return "single 1.6 mg/L (the lowest single dose <= 2.8 mg/L that cut Nannochloropsis >= 50% at 72 h)"
    if not np.isnan(c16["estimate"]) and c16["estimate"] >= S3_MARK:
        return ("NOT DEFINED: 1.6 mg/L has a point cut >= 50% at 72 h but not an A3 PASS, and the rule "
                "does not say which one 'cuts >= 50%' means")
    if np.isnan(c16["estimate"]):
        return "NOT DEFINED: no valid 72 h cut for the single 1.6 mg/L dose"
    return "0.8 mg/L anyway (no dose qualifies); reported"


def _h5(r24, size_order):
    """H5 with three doses (BENCH_PREREG Amendment 1). The expected order (smallest alga first) is
    written down before the screen from the measured sizes (PROCEDURES 9), so it is an input."""
    exp, out, cuts, bad = "peroxide_screen", [], {}, False
    for dose in H5_DOSES:
        for sp in SPECIES:
            res = _screen_cut(r24, f"h2o2_{dose}", "ctrl", sp, 0.0)
            cuts[dose, sp] = res["estimate"]
            bad |= bool(np.isnan(res["estimate"]) or res.get("invalid"))
            out.append(_secondary(exp, "H5-dose", f"{sp} 24 h, {dose} mg/L vs ctrl, % cut", res))
    h5 = dict(experiment=exp, hypothesis="H5", role="secondary", units="doses", estimate=np.nan,
              lo=np.nan, hi=np.nan, mark=len(H5_DOSES), n="", perm_p=np.nan)
    if size_order is None:
        out.append(dict(h5, endpoint="% cut ranks smallest > middle > largest alga at every dose",
                        decision="NOT DEFINED",
                        note="expected size order not given (--size-order, smallest first)"))
        return out
    small, mid, large = size_order
    held = sum(bool(cuts[d, small] > cuts[d, mid] > cuts[d, large]) for d in H5_DOSES)
    spared = cuts[H5_SPARED_DOSE, mid] < SPARED_MAX and cuts[H5_SPARED_DOSE, large] < SPARED_MAX
    if bad:
        dec = "INCONCLUSIVE"
    elif held == len(H5_DOSES) and spared:
        dec = "PASS"
    elif held <= H5_FAIL_N:
        dec = "FAIL"
    else:
        dec = "INCONCLUSIVE"
    out.append(dict(h5, endpoint=f"% cut ranks {small} > {mid} > {large} at all 3 doses, "
                                 f"{mid} and {large} cut < 20% at 0.8 mg/L",
                    estimate=np.nan if bad else held, decision=dec,
                    note="size and kind of alga cannot be separated"))
    return out


def half_lives(log, kit_lowest_step=None):
    """BENCH_PREREG B3: per flask a straight-line fit of ln(residual) on time over 0-24 h, using
    readings above the kit's lowest step and at least 3 of them; per group the geometric mean
    with a 95% t-interval. The kit's lowest step is still open (B open question 9; PROCEDURES 15
    item 13), so it is an input."""
    exp, out, fits = "peroxide_screen", [], []
    s = log[(log.experiment == exp) & log.h2o2_mgL.notna() & (log.t_h >= 0) & (log.t_h <= HALF_LIFE_FIT_H)
            & log.arm.isin(list(NOMINAL_DOSE))]
    if not len(s):
        return out
    if kit_lowest_step is None:
        return [reported(exp, "half-life", "H2O2 half-life: NOT DEFINED", np.nan, "h",
                         "the kit's lowest step is not given (--kit-lowest-step)")]
    for (t, arm, sp), g in s.groupby(["tank_id", "arm", "species"]):
        g = g[g.h2o2_mgL > kit_lowest_step]
        if len(g) < HALF_LIFE_MIN_READS:
            continue
        k = -np.polyfit(g.t_h, np.log(g.h2o2_mgL), 1)[0]
        fits.append(dict(arm=arm, species=sp, t_half=np.log(2) / k if k > 0 else np.inf))
    f = pd.DataFrame(fits, columns=["arm", "species", "t_half"])
    for (arm, sp), g in f.groupby(["arm", "species"]):
        v = np.log(g.t_half[np.isfinite(g.t_half)])
        if len(v) >= MIN_N:
            m, se = v.mean(), v.std(ddof=1) / np.sqrt(len(v))
            tq = stats.t.ppf(0.5 + CONF / 2, len(v) - 1)
            est, lo, hi = np.exp(m), np.exp(m - tq * se), np.exp(m + tq * se)
        else:
            est, lo, hi = (np.exp(v.mean()) if len(v) else np.inf), np.nan, np.nan
        note = f"expected {EXPECTED_HALF_LIFE_H[0]}-{EXPECTED_HALF_LIFE_H[1]} h"
        if est > HALF_LIFE_DAILY_MAX_H:
            note += (f"; > {HALF_LIFE_DAILY_MAX_H:.1f} h means a {PULSE_MGL} mg/L dose is still "
                     f"> {REDOSE_MAX} mg/L at 24 h (daily doses would be skipped)")
        out.append(reported(exp, "half-life", f"H2O2 half-life, {arm} {sp}", est, "h", note, lo, hi,
                            f"{len(g)} flasks"))
    return out


# --- tank run: descriptive only (BENCH_PREREG Amendment 4 s6; PROCEDURES 11, Stage 17) ------
TANK_REPORT = [("peak_ugL", "highest chlorophyll, days 21-45", "ug/L"),
               ("peak_day", "day of the highest chlorophyll", "day"),
               ("days_above", "days above 10 ug/L", "days"),
               ("first_day_above", "first day above 10 ug/L", "day"),
               ("forecast_day", "day the forecast fired", "day"),
               ("lead_days", "lead time, forecast firing to first day above 10 ug/L", "days"),
               ("treat_start_day", "day the first episode started", "day"),
               ("air_h", "hours of air", "h"),
               ("on_episodes", "ON episodes", "episodes"),
               ("doses", "peroxide doses", "doses"),
               ("doses_skipped", "peroxide doses skipped", "doses"),
               ("h2o2_mg", "H2O2 dosed", "mg"),
               ("regrowth_cut", "regrowth cut vs the untreated tank of the same alga", "fraction"),
               ("low_ratio", "lowest reading / warm-up mean, days 21-45", "ratio"),
               ("min_do", "lowest oxygen", "mg/L"),
               ("safety_stops", "safety stops", "stops"),
               ("floor_offs", "floor OFF (below 80% of warm-up for 2 days)", "stops"),
               ("max_ons", "MAX_ON reached", "episodes"),
               ("human", "human interventions", "times")]
TANK_COLUMNS = (["tank_id", "species", "arm", "days_read", "warmup_mean"] + [c for c, _, _ in TANK_REPORT]
                + ["start_signal", "below_floor", "regrowth_note", "note"])


def tank_metrics(g, k):
    """The per-tank numbers of PROCEDURES 11 'What I report' / Stage 17 step 3, from one tank's
    log rows. k = that alga's calibration slope (ug/L per blank-subtracted count) or None; with
    no slope the ug/L numbers are not defined and stay empty."""
    g = g.sort_values("day", kind="stable")       # rows of one day stay in file order
    s = g.dropna(subset=["fl_net"]).groupby("day").fl_net.mean().sort_index()
    warm = s[(s.index >= WARM_FROM) & (s.index <= NUTRIENTS_DAY)]
    late = s[(s.index >= NUTRIENTS_DAY) & (s.index <= RUN_END)]
    wmean = warm.mean() if len(warm) else np.nan
    low = late.min() / wmean if (len(late) and wmean > 0) else np.nan
    m = dict.fromkeys(TANK_COLUMNS, np.nan)
    notes = []
    m.update(days_read=len(s), warmup_mean=wmean, low_ratio=low,
             below_floor=None if np.isnan(low) else bool(low < FLOOR))
    if k is None:
        notes.append("no calibration slope for this alga (--chlk): ug/L numbers not defined")
    elif len(late):
        c = s * k
        above = c[c > BLOOM_LINE_UGL]
        m.update(peak_ugL=c[late.index].max(), peak_day=c[late.index].idxmax(), days_above=len(above),
                 first_day_above=above.index.min() if len(above) else np.nan)
        if not len(above):
            notes.append("never above the bloom line")
    ev = g.event.fillna("")
    fc = g[ev == "FORECAST"].sort_values("day")
    model = fc[fc.trigger == "model"]
    if len(fc):
        first = fc.trigger.iloc[0]
        m["start_signal"] = first if isinstance(first, str) else "trigger not logged"
        if first == "rule":
            notes.append("backup rule was the start signal: the forecast gave no lead time")
    if len(model):
        m["forecast_day"] = model.day.iloc[0]
        m["lead_days"] = m["first_day_above"] - m["forecast_day"]
        if m["forecast_day"] < NUTRIENTS_DAY:
            notes.append("forecast fired during the warm-up (false alarm)")
    # an episode starts at a START row, or at an ON row while the tank is off (the device
    # prints ON again on every day an episode goes on, and that is not a new episode)
    starts, on = [], False
    for d, e in zip(g.day, ev):
        if e == "START" or (e == "ON" and not on):
            starts.append(d)
            on = True
        elif e in EPISODE_ENDS:
            on = False
    # mg per dose = dose x the tank's volume: the row's own, else its last logged one, else its first
    pulses = g.assign(vol=g.volume_L.astype(float).ffill().bfill())[ev == "PULSE"]
    mg = pulses.dose_mgL.astype(float) * pulses.vol
    if mg.isna().any():
        notes.append(f"{int(mg.isna().sum())} dose row(s) with no dose or no tank volume logged: "
                     "H2O2 dosed not defined")
    m.update(treat_start_day=starts[0] if starts else np.nan,
             air_h=g.air_on_h.fillna(0).astype(float).sum(), on_episodes=len(starts),
             doses=len(pulses), doses_skipped=int((ev == "SKIP").sum()),
             h2o2_mg=np.nan if mg.isna().any() else mg.sum(),
             min_do=g.do_mgL.min(), safety_stops=int((ev == "SAFETY_STOP").sum()),
             floor_offs=int((ev == "FLOOR_OFF").sum()), max_ons=int((ev == "MAX_ON").sum()),
             human=int((ev == "HUMAN").sum()), note="; ".join(notes))
    return m


def _tank_regrowth(tab, tubes):
    """Each treated tank's tube against the untreated tube of the same alga started in the same
    batch (PROCEDURES P7 step 6, 11 'When samples are taken'): cut = 1 - growth_treated / growth_untreated."""
    s = tubes[(tubes.role == "sample") & (tubes.experiment == "tank_run")]
    sp_of = dict(zip(tab.tank_id, tab.species))
    untreated = set(tab[tab.arm == "untreated"].tank_id)
    for i, r in tab[tab.arm != "untreated"].iterrows():
        mine = s[s.tank_id == r.tank_id]
        if not len(mine):
            tab.at[i, "regrowth_note"] = "no regrowth tube"
            continue
        if len(mine) > 1:
            tab.at[i, "regrowth_note"] = f"NOT DEFINED: {len(mine)} tubes for this tank (one is planned)"
            continue
        t = mine.iloc[0]
        ctl = s[(s.batch == t.batch) & s.tank_id.isin(untreated) & (s.tank_id.map(sp_of) == r.species)]
        if len(ctl) != 1:
            tab.at[i, "regrowth_note"] = (f"NOT DEFINED: {len(ctl)} untreated {r.species} tubes in batch "
                                          f"{t.batch} (one is needed)")
            continue
        u = ctl.iloc[0]
        if not t.batch_ok:
            tab.at[i, "regrowth_note"] = f"INCONCLUSIVE: batch check failed ({t.batch_note})"
            continue
        notes = []
        if isinstance(t.no_regrowth, (bool, np.bool_)) and t.no_regrowth:
            notes.append("no regrowth within 7 days")
        if t.slow_recovery:
            notes.append("slow recovery (growth at day 14)")
        if np.isnan(t.growth) or np.isnan(u.growth):
            notes.append("growth ratio missing for a tube")
        else:
            tab.at[i, "regrowth_cut"] = 1 - t.growth / u.growth
            notes.append(f"grew {t.growth:.2g} x vs untreated {u.growth:.2g} x")
        tab.at[i, "regrowth_note"] = "; ".join(notes)
    return tab


def tank_run(log, tubes, chlk=None):
    """One row per tank. No intervals and no PASS / FAIL: one tank per group."""
    chlk = chlk or {}
    sl = log[log.experiment == "tank_run"]
    rows = [dict(tank_metrics(g, chlk.get(sp)), tank_id=t, species=sp, arm=arm)
            for (t, sp, arm), g in sl.groupby(["tank_id", "species", "arm"])]
    tab = pd.DataFrame(rows, columns=TANK_COLUMNS).astype({"regrowth_note": object})
    return _tank_regrowth(tab, tubes) if len(tab) else tab


def _tank_rows(tab):
    exp, out = "tank_run", []
    for _, r in tab.iterrows():
        who = f"{r.tank_id} ({r.species}, {r.arm})"
        for col, label, units in TANK_REPORT:
            note = {"regrowth_cut": r.regrowth_note, "forecast_day": r.start_signal,
                    "low_ratio": {True: "below 80% of the warm-up mean", False: ""}.get(r.below_floor, "")
                    }.get(col, "")
            out.append(reported(exp, "tank", f"{who}: {label}", r[col], units,
                                note if isinstance(note, str) else ""))
        if r.note:
            out.append(reported(exp, "tank-note", f"{who}: notes", np.nan, "", r.note))
    for _, r in tab[tab.arm == "untreated"].iterrows():
        if r.days_above == 0:   # PROCEDURES P16 / Stage 17 step 4
            out.append(reported(exp, "no-bloom", f"untreated {r.species} tank {r.tank_id} never passed "
                                f"{BLOOM_LINE_UGL:g} ug/L: no bloom to treat for that alga", np.nan, ""))
    return out


# --- driver --------------------------------------------------------------------------------
def _sets(log, regrowth, apply_exclusions):
    log = prepare(log)
    tubes = prepare_regrowth(regrowth, log)
    excl = exclusions(log)
    if apply_exclusions and excl:
        log = log[~pd.Series(list(zip(log.experiment, log.tank_id))).isin(excl.keys()).to_numpy()]
        tubes = tubes[~pd.Series(list(zip(tubes.experiment, tubes.tank_id))).isin(excl.keys()).to_numpy()]
    return log, tubes, excl


SETS = ((True, "per-protocol"), (False, "all-vessels"))


def _analyse(log, regrowth=None, apply_exclusions=True, chlk=None, size_order=None, kit_lowest_step=None):
    """One analysis set: (the result rows, the per-tank table those rows were built from)."""
    name = dict(SETS)[apply_exclusions]
    log, tubes, excl = _sets(log, regrowth, apply_exclusions)
    out = [reported(e, "exclusion", f"{t} excluded", np.nan, "", reason) for (e, t), reason in excl.items()]
    fl = log[log.fl_counts.notna()]
    for label, n in (("readings with no blank (no reading taken from them)", int(fl.fl_blank_counts.isna().sum())),
                     ("screen readings at or below the blank (no log ratio)",
                      int((fl[fl.experiment != "tank_run"].fl_net <= 0).sum()))):
        if n:
            out.append(reported("all", "reading quality", label, n, "readings"))
    out += aeration_screen(log)
    out += peroxide_screen(log, tubes, size_order)
    out += half_lives(log, kit_lowest_step)
    tab = tank_run(log, tubes, chlk)
    out += _tank_rows(tab)
    res = pd.DataFrame(out)
    res.insert(0, "analysis_set", name)
    tab.insert(0, "analysis_set", name)
    return res, tab


def analyse(log, regrowth=None, apply_exclusions=True, **settings):
    return _analyse(log, regrowth, apply_exclusions, **settings)[0]


def run_all(log, regrowth=None, **settings):
    """Both analysis sets (BENCH_PREREG A7): per-protocol (exclusions applied; the main one) and
    all-vessels (nothing excluded). Returns (result rows, per-tank table)."""
    res, tabs = zip(*(_analyse(log, regrowth, flag, **settings) for flag, _ in SETS))
    return pd.concat(res, ignore_index=True), pd.concat(tabs, ignore_index=True)


def run(log, regrowth=None, **settings):
    return run_all(log, regrowth, **settings)[0]


def tank_tables(log, regrowth=None, chlk=None):
    return run_all(log, regrowth, chlk=chlk)[1]


def _fmt(r):
    def f(v):
        if pd.isna(v):
            return ""
        return f"{100 * v:.0f}%" if r.units == "fraction" else f"{v:.3g}"
    ci = f" [{f(r.lo)}, {f(r.hi)}]" if not pd.isna(r.lo) else ""
    return f"{f(r.estimate)}{ci}"


def print_table(res, tanks=None):
    shown = res[(res.analysis_set == "per-protocol") & (res.role != "reported")].copy()
    if len(shown):
        shown["result"] = shown.apply(_fmt, axis=1)
        shown["mark_"] = shown.apply(lambda r: "" if pd.isna(r.mark) else
                                     (f"{100 * r.mark:.0f}%" if r.units == "fraction" else f"{r.mark:g}"), axis=1)
        cols = ["experiment", "hypothesis", "role", "endpoint", "result", "mark_", "n", "decision", "note"]
        with pd.option_context("display.max_colwidth", 70, "display.width", 250):
            print(shown[cols].rename(columns={"mark_": "mark"}).to_string(index=False))
    pp = res[res.role == "PRIMARY"]
    piv = pp.pivot_table(index=["experiment", "hypothesis", "endpoint"], columns="analysis_set",
                         values="decision", aggfunc="first")
    if {"per-protocol", "all-vessels"} <= set(piv.columns):
        dis = piv[piv["per-protocol"] != piv["all-vessels"]]
        print("\nPrimary decisions that change when exclusions are ignored:",
              "none" if dis.empty else "\n" + dis.to_string())
    ex = res[(res.hypothesis == "exclusion") & (res.analysis_set == "per-protocol")]
    for _, r in ex.iterrows():
        print(f"excluded from the main analysis: {r.experiment} {r.endpoint.split()[0]} ({r.note})")
    if tanks is not None and len(tanks):
        t = tanks[tanks.analysis_set == "per-protocol"].drop(columns=["analysis_set"])
        print("\nTank run, one tank per group: described, no intervals and no PASS / FAIL")
        with pd.option_context("display.max_colwidth", 60, "display.width", 250,
                               "display.max_columns", None):
            print(t.sort_values(["species", "arm"]).to_string(index=False))


def vessel_label(experiment, arm, species, replicate):
    """The plain label written on the vessel: alga, treatment or group, replicate (PROCEDURES P13)."""
    alga = SPECIES.get(species, "plain seawater, no algae")
    if experiment == "tank_run" and ":" in arm:
        start, treatment = arm.split(":")
        what = f"{TANK_TREATMENTS[treatment]}, {TANK_STARTS[start]}"
    else:
        what = ARM_LABEL[arm]
    return f"{alga} | {what} | replicate {replicate}"


def layout(experiment, seed):
    """A short code, a random bench position and the plain label for every vessel of one
    experiment (BENCH_PREREG A5; PROCEDURES P13). The seed is the setup date, so anyone can
    re-create the layout. Nothing is blinded (Amendment 4 s11)."""
    rng = np.random.default_rng(seed)
    vessels = [(a, s, i + 1) for a, s, n in DESIGNS[experiment] for i in range(n)]
    order = rng.permutation(len(vessels))
    pos = rng.permutation(len(vessels)) + 1
    rows = [dict(tank_id=f"{ID_PREFIX[experiment]}{k + 1:02d}", experiment=experiment, arm=a, species=s,
                 replicate=r, position=int(pos[k]), seed=seed, label=vessel_label(experiment, a, s, r))
            for k, (a, s, r) in enumerate(vessels[i] for i in order)]
    return pd.DataFrame(rows).sort_values("tank_id").reset_index(drop=True)


def parse_chlk(text):
    """'nanno=0.02,dino=0.05' -> {'nanno': 0.02, 'dino': 0.05} (ug/L per blank-subtracted count)."""
    out = {}
    for part in filter(None, (text or "").split(",")):
        sp, _, v = part.partition("=")
        if sp.strip() not in SPECIES or not v:
            raise ValueError(f"--chlk: use alga=slope with alga in {list(SPECIES)}, got '{part}'")
        out[sp.strip()] = float(v)
        if not out[sp.strip()] > 0:
            raise ValueError(f"--chlk: the slope for {sp} must be above 0")
    return out


def parse_size_order(text):
    """'nanno,thal,dino' -> ('nanno', 'thal', 'dino'), smallest alga first."""
    if not text:
        return None
    order = tuple(x.strip() for x in text.split(","))
    if sorted(order) != sorted(SPECIES):
        raise ValueError(f"--size-order: list each of {list(SPECIES)} once, smallest first")
    return order


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    sub = ap.add_subparsers(dest="cmd")
    lay = sub.add_parser("layout", help="vessel codes, random bench positions and plain labels")
    lay.add_argument("--experiment", required=True, choices=sorted(DESIGNS))
    lay.add_argument("--seed", type=int, required=True, help="setup date as YYYYMMDD")
    ap.add_argument("--log", default=IN_LOG)
    ap.add_argument("--regrowth", default=None, help=f"default: {IN_REGROWTH}")
    ap.add_argument("--out", default=OUT_CSV)
    ap.add_argument("--tanks-out", default=OUT_TANKS)
    ap.add_argument("--chlk", default="", help="calibration slopes, e.g. nanno=0.02,dino=0.05,thal=0.05")
    ap.add_argument("--size-order", default="", help="expected H5 size order, smallest first")
    ap.add_argument("--kit-lowest-step", type=float, default=None, help="peroxide kit's lowest step, mg/L")
    a = ap.parse_args(argv)
    if a.cmd == "layout":
        print(layout(a.experiment, a.seed).to_csv(index=False), end="")
        return
    if not os.path.exists(a.log):
        sys.exit(f"no data yet: {a.log} (templates in {TEMPLATE_DIR}/)")
    if a.regrowth is not None and not os.path.exists(a.regrowth):
        sys.exit(f"regrowth file not found: {a.regrowth}")
    reg_path = a.regrowth or IN_REGROWTH
    if not os.path.exists(reg_path):
        print(f"note: no regrowth file at {reg_path}; every regrowth result will be empty")
    log, reg = load(a.log, reg_path)
    res, tanks = run_all(log, reg, chlk=parse_chlk(a.chlk), size_order=parse_size_order(a.size_order),
                         kit_lowest_step=a.kit_lowest_step)
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    res.to_csv(a.out, index=False)
    print_table(res, tanks)
    print(f"\nwrote {a.out}")
    if len(tanks):
        os.makedirs(os.path.dirname(a.tanks_out) or ".", exist_ok=True)
        tanks.to_csv(a.tanks_out, index=False)
        print(f"wrote {a.tanks_out}")


if __name__ == "__main__":
    main()
