"""Tests for src/lab/tank_decisions.py on SYNTHETIC tank logs. Every number here is made up for the
test; none is a measurement. The forecast is a stand-in (p = chl / 16) so each case is predictable;
the real model is only loaded in the last test, and only if the Narragansett repo is next door.
Run:  python -m pytest tests/test_tank_decisions.py -q -p no:zarr"""
import datetime as dt
import math
import os
import random
import shutil
import subprocess
import sys

import numpy as np
import pandas as pd
import pytest

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "src", "lab"))
import bench_analysis as B  # noqa: E402
import tank_decisions as T  # noqa: E402

BLANK, K = 5.0, 0.02            # made-up blank (counts) and calibration slope (ug/L per count)
CHLK = {"dino": K, "nanno": K, "thal": K}
DAY0 = dt.date(2099, 1, 1)


class FakeModel:
    """p = chl / 16: the 'forecast' fires (0.45) at 7.2 ug/L and is below 0.36 under 5.76 ug/L."""

    def prob(self, X):
        return np.clip(np.asarray(X)[:, 0] / 16.0, 0, 0.99)


def rows(tid, arm, chl_by_day, species="dino", **cols):
    """Reading rows for one tank. cols: {column: {day: value}} for extra columns."""
    out = []
    for d, c in sorted(chl_by_day.items()):
        r = dict(date=(DAY0 + dt.timedelta(days=d)).isoformat(), experiment="tank_run", arm=arm, species=species,
                 tank_id=tid, day=d, fl_counts=c / K + BLANK, fl_blank_counts=BLANK, volume_L=6)
        r.update({k: v[d] for k, v in cols.items() if d in v})
        out.append(r)
    return out


def series(after, warm=2.0):
    """Flat warm-up (days 0-21 at `warm`), then the given readings from day 22 on."""
    s = {d: warm for d in range(22)}
    s.update({22 + i: v for i, v in enumerate(after)})
    return s


def run(log_rows, today, **kw):
    res = T.decide(pd.DataFrame(log_rows), CHLK, today, FakeModel(), **kw)
    return {r["tank_id"]: r for r in res}


RISE = [4, 6, 8, 9, 11, 12, 12, 12]      # days 22..29: forecast fires on day 24 (p 0.50), above 10 on day 26
SLOW = [4, 6, 8, 9, 9.5, 9.8, 9.9, 9.9]  # fires on day 24, never above 10


def test_warm_up_no_action_and_untreated():
    log = rows("TK01", "untreated", series([])) + rows("TK02", "at_forecast:air", series([]))
    r = run(log, 10)
    assert r["TK01"]["action"] == "untreated: no treatment" and "p" not in r["TK01"]
    assert r["TK02"]["action"].startswith("warm-up (day 10)") and r["TK02"]["rows"] == []


def test_at_forecast_starts_the_day_the_forecast_fires():
    log = rows("TK02", "at_forecast:air", series(RISE))
    assert run(log, 23)["TK02"]["action"].startswith("nothing to do")
    r = run(log, 24)["TK02"]
    assert r["action"] == "START air" and r["rows"] == ["FORECAST, trigger = model", "START"]
    r = run(log, 25)["TK02"]
    assert r["action"] == "keep air ON" and r["rows"][0].startswith("ON, air_on_h")


def test_three_days_later_waits_3_days_or_starts_at_the_bloom_line():
    slow = rows("TK03", "3_days_later:air", series(SLOW))
    r = run(slow, 24)["TK03"]
    assert "start signal on day 24: starts day 27" in r["action"] and r["rows"] == ["FORECAST, trigger = model"]
    assert run(slow, 26)["TK03"]["label"] == "idle"
    assert run(slow, 27)["TK03"]["action"] == "START air"
    fast = rows("TK03", "3_days_later:air", series(RISE))      # crosses 10 ug/L on day 26, before day 27
    assert run(fast, 25)["TK03"]["label"] == "idle"
    assert run(fast, 26)["TK03"]["action"] == "START air"


def test_at_bloom_starts_only_above_the_bloom_line():
    log = rows("TK04", "at_bloom:air", series(RISE))
    r = run(log, 24)["TK04"]
    assert r["label"] == "idle" and r["rows"] == ["FORECAST, trigger = model"] and "first day above 10" in r["action"]
    assert run(log, 25)["TK04"]["label"] == "idle"             # 9 ug/L: forecast high, but not a bloom yet
    assert run(log, 26)["TK04"]["action"] == "START air"
    assert run(rows("TK04", "at_bloom:air", series(SLOW)), 29)["TK04"]["label"] == "idle"   # never above 10


def test_backup_rule_is_the_start_signal_when_the_forecast_stays_silent():
    # rises 2 days in a row above 2 x the warm-up mean (2.0) but stays under 7.2, so p never reaches 0.45
    log = rows("TK02", "at_forecast:air", series([4.5, 5, 5.5, 6, 6.5]))
    assert run(log, 24)["TK02"]["label"] == "idle"             # rule fired on day 23; 2 days of grace
    r = run(log, 25)["TK02"]
    assert r["action"] == "START air" and r["rows"] == ["FORECAST, trigger = rule", "START"]


def test_peroxide_dose_checks_and_three_dose_limit():
    base = series([4, 6, 8, 9, 9, 9, 9, 9])                    # START on day 24; stays ON (p 0.56, rising or flat)
    mk = lambda **c: rows("TK05", "at_forecast:peroxide", base, **c)   # noqa: E731
    r = run(mk(), 24)["TK05"]
    assert r["label"] == "START" and "peroxide reading is not in the log" in r["action"] and r["rows"] == ["FORECAST, trigger = model", "START"]
    r = run(mk(h2o2_mgL={24: 0.0}), 24)["TK05"]
    assert "dose now (0.8 mg/L)" in r["action"] and r["rows"][-1] == "PULSE, dose_mgL = 0.8"
    r = run(mk(h2o2_mgL={24: 0.0, 25: 0.7}), 25)["TK05"]
    assert "NO dose: 0.7 mg/L peroxide is left" in r["action"] and r["rows"] == ["ON", "SKIP"]
    r = run(mk(h2o2_mgL={24: 0.0, 25: 0.2}, do_mgL={25: 3.5}), 25)["TK05"]
    assert "NO dose: oxygen 3.5" in r["action"] and any("SAFETY: oxygen" in f for f in r["flags"])
    r = run(mk(h2o2_mgL={24: 0.0, 25: 3.0, 26: 0.1}), 26)["TK05"]     # above 2.8 once: none for the rest of the episode
    assert "no more doses this episode" in r["action"] and r["rows"] == ["ON", "SKIP"]
    r = run(mk(h2o2_mgL={24: 0.0, 25: 0.1, 26: 0.1, 27: 0.1}), 27)["TK05"]
    assert r["label"] == "STOP_MAX_ON" and "limit reached: 3 doses" in r["action"] and r["rows"] == ["STOP_MAX_ON"]


def test_air_plus_peroxide_doses_only_on_the_first_three_days():
    log = rows("TK06", "at_forecast:air_peroxide", series([4, 6, 8, 9, 9, 9, 9, 9]), h2o2_mgL={d: 0.0 for d in range(24, 30)})
    for day, dose in ((24, True), (25, True), (26, True), (27, False), (28, False)):
        r = run(log, day)["TK06"]
        assert r["label"] in ("START", "ON") and ("dose now" in r["action"]) == dose, day
    assert "keep air ON; no dose today" in run(log, 27)["TK06"]["action"]


def test_normal_off_floor_off_and_max_on_words():
    off = rows("TK02", "at_forecast:air", series([4, 6, 8, 9, 5, 4]))        # day 26: p 0.31, under 10, falling
    r = run(off, 26)["TK02"]
    assert r["label"] == "OFF" and r["action"].startswith("air OFF (forecast below 0.36") and r["rows"][0].startswith("OFF, air_on_h")
    floor = rows("TK02", "at_forecast:air", series([8, 7.9, 7.8], warm=10))  # ON from day 21 (p 0.63); 7.9 and 7.8 are under 80% of 10
    r = run(floor, 24)["TK02"]
    assert r["label"] == "OFF_FLOOR" and "floor" in r["action"] and r["rows"][0].startswith("OFF_FLOOR")
    long = rows("TK02", "at_forecast:air", series([4, 6, 8] + [9 + 0.1 * i for i in range(9)]))
    r = run(long, 32)["TK02"]                                   # START day 24, 8 days of air
    assert r["label"] == "STOP_MAX_ON" and "192 hours of air" in r["action"]


def test_missing_and_bad_readings_are_refused_or_flagged_never_filled():
    s = series(RISE)
    del s[25], s[12]
    log = rows("TK02", "at_forecast:air", s)
    r = run(log, 25)["TK02"]
    assert r["action"].startswith("NO DECISION") and r["rows"] == [] and "label" not in r
    r = run(log, 26)["TK02"]
    assert r["label"] == "ON" and any("day(s) 12, 25" in f and "not filled in" in f for f in r["flags"])
    bad = rows("TK02", "at_forecast:air", series(RISE))
    bad[24]["fl_blank_counts"] = np.nan                          # today's reading has no blank
    r = run(bad, 24)["TK02"]
    assert r["action"].startswith("NO DECISION") and any("no blank or below the blank" in f for f in r["flags"])
    neg = rows("TK02", "at_forecast:air", series(RISE))
    neg[24]["fl_counts"] = BLANK - 3                             # below the blank
    assert run(neg, 24)["TK02"]["action"].startswith("NO DECISION")
    two = rows("TK02", "at_forecast:air", series(RISE)) + rows("TK02", "at_forecast:air", {24: 8.0})
    assert any("2 readings logged today" in f for f in run(two, 24)["TK02"]["flags"])


def test_safety_stop_row_ends_the_episode_and_ph_is_flagged():
    log = rows("TK01", "untreated", series(RISE), ph={d: 8.3 for d in range(30)})
    log += rows("TK02", "at_forecast:air", series(RISE), ph={25: 8.9})
    r = run(log, 25)["TK02"]                                     # limit = max(8.3 + 0.2, 8.6) = 8.6
    assert r["label"] == "ON" and any("SAFETY: pH 8.9 is outside 7.6 to 8.6" in f for f in r["flags"])
    log.append(dict(date="2099-01-26", experiment="tank_run", tank_id="TK02", day=25, event="SAFETY_STOP"))
    r = run(log, 25)["TK02"]
    assert r["label"] == "OFF" and "safety stop in the log" in r["action"] and r["rows"] == []


def test_no_new_treatment_after_day_40():
    s = {d: 2.0 for d in range(41)}
    s.update({41: 9.0, 42: 12.0})
    for arm in ("at_forecast:air", "3_days_later:air", "at_bloom:air"):
        r = run(rows("TK02", arm, s), 42)["TK02"]
        assert r["label"] == "idle" and "no new treatment after day 40" in r["action"], arm


def test_stops_when_something_needed_is_missing():
    log = rows("TK02", "at_forecast:air", series(RISE))
    with pytest.raises(ValueError, match="no calibration slope"):
        T.decide(pd.DataFrame(log), {"nanno": K}, 24, FakeModel())
    with pytest.raises(ValueError, match="unknown arm"):
        run(rows("TK02", "forecast", series(RISE)), 24)
    df = pd.DataFrame(log)
    assert T.day_zero(df) == DAY0
    df.loc[5, "date"] = "2099-03-01"
    with pytest.raises(ValueError, match="do not agree on the date of day 0"):
        T.day_zero(df)


def test_automatic_tank_is_marked_and_other_arms_are_flagged():
    log = rows("TK05", "at_forecast:air_peroxide", series(RISE)) + rows("TK07", "at_bloom:air", series(RISE))
    r = run(log, 24, auto="TK05")
    assert r["TK05"]["auto"] and any("AUTOMATIC tank" in f for f in r["TK05"]["flags"]) and not r["TK07"]["auto"]
    assert any("no arm delay" in f for f in run(log, 24, auto="TK07")["TK07"]["flags"])


def test_every_suggested_event_is_accepted_by_bench_analysis():
    log = (rows("TK02", "at_forecast:air", series([4, 6, 8, 9, 5, 4]))
           + rows("TK05", "at_forecast:peroxide", series([4, 6, 8, 9, 9, 9, 9, 9]), h2o2_mgL={24: 0, 25: 0.7, 26: 0, 27: 0})
           + rows("TK06", "at_forecast:air", series([8, 7.9, 7.8], warm=10)))
    seen, extra = set(), []
    for day in range(21, 30):
        for tid, r in run(log, day).items():
            for x in r["rows"]:
                ev = x.split(",")[0]
                seen.add(ev)
                extra.append(dict(date=(DAY0 + dt.timedelta(days=day)).isoformat(), experiment="tank_run",
                                  tank_id=tid, day=day, event=ev))
    assert {"FORECAST", "START", "ON", "OFF", "OFF_FLOOR", "STOP_MAX_ON", "PULSE", "SKIP"} <= seen
    done = B.prepare(pd.DataFrame(log + extra))                 # an unknown event would raise here
    assert set(done.event.dropna()) <= set(B.EVENTS)


@pytest.mark.skipif(shutil.which("g++") is None, reason="needs g++ to build the firmware's loop_control.h")
def test_at_forecast_tank_matches_the_firmware_rule(tmp_path):
    """An at-forecast air tank, days 21-40, against hardware/buoy_esp32/loop_control.h itself (built
    with loop_test.cpp), at the bench settings: T_on 0.45, C_ok 10, X 1, MAX_ON 8, floor 0.8, mode H."""
    exe = str(tmp_path / "loop_test.exe")
    subprocess.run(["g++", "-O1", "-std=c++11", "-o", exe, os.path.join(ROOT, "hardware", "buoy_esp32", "loop_test.cpp")], check=True)
    rng, checked, labels = random.Random(7), 0, set()
    for _ in range(40):
        warm = round(rng.uniform(1.5, 3.0), 2)
        s, c = {d: warm for d in range(22)}, warm
        edges = (10.0, 7.2, 5.76, 0.8 * warm, 2 * warm)
        for d in range(22, 41):
            if rng.random() < 0.07:
                continue                                         # a missed day
            c = max(0.3, c + rng.gauss(0.5, 2.0))
            v = round(c, 2)
            while any(abs(v - e) < 0.02 for e in edges):
                v = round(v + 0.05, 2)
            s[d] = v
        log = rows("TK02", "at_forecast:air", s)
        feed = [f"c 0.45 10 {warm!r} 0.8 1 8 H", f"d 19 nan {warm!r} 0", f"d 20 nan {warm!r} 0"]
        days = [d for d in range(21, 41) if d in s]
        feed += [f"d {d} {s[d] / 16.0!r} {s[d]!r} 0" for d in days]
        got = subprocess.run([exe], input="\n".join(feed) + "\n", capture_output=True, text=True, check=True).stdout.split("\n")[2:]
        for d, line in zip(days, got):
            mine = run(log, d)["TK02"]["label"]
            assert mine == line.split()[0], (s, d, mine, line)
            checked += 1
            labels.add(mine)
    assert checked > 600 and {"START", "ON", "OFF", "STOP_MAX_ON", "idle"} <= labels


@pytest.mark.skipif(not os.path.exists(os.path.join(T.R.DEFAULT_FORK, "release", "narragansett_bloom_model_v2.joblib")),
                    reason="the Narragansett repo with the release model is not next to this one")
def test_real_model_scores_a_tank():
    daily, _, _ = T.tank_days(B.prepare(pd.DataFrame(rows("TK02", "at_forecast:air", series(RISE)))), K)
    p = T.forecast(daily, T.R.Model(T.R.DEFAULT_FORK))
    assert len(p) == len(daily) and ((p >= 0) & (p <= 1)).all() and not p.isna().any()
    assert math.isclose(p[29], T.forecast(daily, T.R.Model(T.R.DEFAULT_FORK))[29])
