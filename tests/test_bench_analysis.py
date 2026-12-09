"""Tests for src/lab/bench_analysis.py on SYNTHETIC data with planted answers.
Every number in this file is made up for the test (seeds dated 2099); none is a measurement.
Run:  python -m pytest tests/test_bench_analysis.py -q"""
import os
import sys

import numpy as np
import pandas as pd
import pytest
from scipy import stats

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src", "lab"))
import bench_analysis as B  # noqa: E402

REP = (0.98, 1.0, 1.02)         # made-up replicate spread so intervals are not degenerate
BLANK = 5.0                     # made-up clean-seawater blank, counts
K = 0.02                        # made-up calibration slope, ug/L per blank-subtracted count
SETTINGS = dict(chlk={"nanno": K, "thal": K, "dino": K}, size_order=("nanno", "thal", "dino"),
                kit_lowest_step=0.1)


def fl(net):
    return dict(fl_counts=net + BLANK, fl_blank_counts=BLANK)


def get(res, hyp, analysis_set="per-protocol", endpoint=None):
    r = res[(res.hypothesis == hyp) & (res.analysis_set == analysis_set)]
    if endpoint:
        r = r[r.endpoint.str.contains(endpoint, regex=False)]
    assert len(r) >= 1, (hyp, endpoint)
    return r.iloc[0]


def tid(lay, arm, species, replicate=1):
    return lay[(lay.arm == arm) & (lay.species == species) & (lay.replicate == replicate)].tank_id.iloc[0]


# --- arithmetic -----------------------------------------------------------------------------
def test_welch_matches_scipy_and_permutation_floor():
    x, y = np.array([1.0, 1.4, 2.1]), np.array([3.0, 3.2, 4.4])
    d, lo, hi, _ = B.welch(x, y)
    ci = stats.ttest_ind(x, y, equal_var=False).confidence_interval(0.95)
    assert (lo, hi) == pytest.approx((ci.low, ci.high))
    assert d == pytest.approx(x.mean() - y.mean())
    # 3 v 3, complete separation: 1 of 20 relabellings, the smallest p possible
    assert B.perm_p(x, y, "less") == pytest.approx(0.05)


def test_decision_rule():
    assert B.decide(0.6, 0.1, 0.9, 0.5) == "PASS"
    assert B.decide(0.6, -0.1, 0.9, 0.5) == "INCONCLUSIVE"    # big estimate, interval includes 0
    assert B.decide(0.05, -0.1, 0.2, 0.5) == "FAIL"           # interval rules out the mark
    assert B.decide(0.3, 0.1, 0.7, 0.5) == "INCONCLUSIVE"     # real but maybe smaller than the mark


def test_percent_cut_matches_the_procedure_example():
    # PROCEDURES P16: controls grow 4 x, treated grow 1.2 x -> cut = 1 - 1.2 / 4 = 70%
    res = B.cut_compare(np.log([1.2, 1.2, 1.2]), np.log([4.0, 4.0, 4.0]), 0.5)
    assert res["estimate"] == pytest.approx(0.70)


# --- layout ---------------------------------------------------------------------------------
def test_layout_counts_and_determinism():
    a, b = B.layout("peroxide_screen", 20990102), B.layout("peroxide_screen", 20990102)
    assert a.equals(b) and len(a) == 42                       # 39 screen + 3 half-life flasks
    assert (a.arm == "seawater_h2o2").sum() == 3 and (a.species == "nanno").sum() == 15
    assert not a.equals(B.layout("peroxide_screen", 20990103))
    assert sorted(a.position) == list(range(1, 43)) and a.tank_id.is_unique
    aer = B.layout("aeration_screen", 20990101)
    assert len(aer) == 27 and set(aer.arm) == {"still", "gentle", "high"}
    assert (aer.groupby(["arm", "species"]).size() == 3).all()
    tanks = B.layout("tank_run", 20990104)
    assert len(tanks) == 14
    assert (tanks.species == "dino").sum() == 10 and (tanks.arm == "untreated").sum() == 3
    assert set(tanks[tanks.species == "nanno"].arm) == {"untreated", "at_forecast:peroxide"}
    assert set(tanks[tanks.species == "thal"].arm) == {"untreated", "at_forecast:air"}


def test_layout_prints_plain_labels(capsys):
    B.main(["layout", "--experiment", "tank_run", "--seed", "20990104"])
    out = capsys.readouterr().out
    assert out.splitlines()[0] == "tank_id,experiment,arm,species,replicate,position,seed,label"
    assert "dinoflagellate mix | air + peroxide, starts 3 days after the forecast fires | replicate 1" in out
    assert "Nannochloropsis | untreated | replicate 1" in out
    assert "blind" not in out.lower() and "key" not in out.lower()
    lab = B.layout("peroxide_screen", 20990102).label
    assert (lab == "Nannochloropsis | 0.8 mg/L peroxide on days 0, 1 and 2 | replicate 2").sum() == 1


def test_templates_match_schema():
    here = os.path.join(os.path.dirname(__file__), "..", "src", "lab", "templates")
    assert list(pd.read_csv(os.path.join(here, "tank_log.csv")).columns) == B.LOG_COLUMNS
    assert list(pd.read_csv(os.path.join(here, "regrowth.csv")).columns) == B.REGROW_COLUMNS
    assert not os.path.exists(os.path.join(here, "counts.csv"))


# --- aeration screen ------------------------------------------------------------------------
def aeration_data(dino_cut=0.5, thal_cut=0.0, dino_high_spread=REP):
    lay, rows = B.layout("aeration_screen", 20990101), []
    for v in lay.itertuples():
        cut = {"dino": dino_cut, "thal": thal_cut}.get(v.species, 0.0) if v.arm == "high" else 0.0
        f = dino_high_spread[v.replicate - 1] if (v.arm, v.species) == ("high", "dino") else REP[v.replicate - 1]
        g48 = 2.0 * (1 - cut) * f
        for th, net in {0: 100.0, 24: 100 * np.sqrt(g48), 48: 100 * g48, 72: 130 * g48, 96: 170 * g48}.items():
            rows.append(dict(experiment="aeration_screen", arm=v.arm, species=v.species, tank_id=v.tank_id,
                             replicate=v.replicate, volume_L=0.5, timepoint_h=th, ph=8.1,
                             airflow_mL_min=300.0 if (v.arm == "high" and th <= 48) else np.nan, **fl(net)))
    return pd.DataFrame(rows), lay


def test_aeration_screen_pass():
    res = B.run(aeration_data(dino_cut=0.5)[0])
    s1a = get(res, "S1a")
    assert s1a.estimate == pytest.approx(0.5, abs=0.02) and s1a.decision == "PASS"
    assert "whole interval clears the mark" in s1a.note
    assert get(res, "S1b").decision == "PASS" and get(res, "S1").decision == "PASS"
    rec = get(res, "S1-recovery", endpoint="dino high")
    assert np.isnan(rec.estimate) and "> 2 days" in rec.note     # 170 x 1.0 < still's 200 at 96 h


def test_aeration_screen_fail():
    res = B.run(aeration_data(dino_cut=0.0)[0])
    assert get(res, "S1a").decision == "FAIL"      # tight interval around 0 rules out a 30% cut
    assert get(res, "S1").decision == "FAIL"


def test_aeration_screen_inconclusive():
    # a 30% point cut, but the three high flasks disagree so much that the interval includes zero
    res = B.run(aeration_data(dino_cut=0.3, dino_high_spread=(0.5, 1.0, 2.0))[0])
    s1a = get(res, "S1a")
    assert s1a.estimate == pytest.approx(0.3, abs=0.01) and s1a.lo < 0 < s1a.hi
    assert s1a.decision == "INCONCLUSIVE" and get(res, "S1").decision == "INCONCLUSIVE"


def test_aeration_screen_diatom_reduced_fails_joint():
    res = B.run(aeration_data(dino_cut=0.5, thal_cut=0.4)[0])
    assert get(res, "S1a").decision == "PASS"
    assert get(res, "S1b").decision == "FAIL" and get(res, "S1").decision == "FAIL"


def test_crashed_control_is_inconclusive():
    log, _ = aeration_data(dino_cut=0.5)
    still = (log.arm == "still") & (log.species == "dino") & (log.timepoint_h == 48)
    log.loc[still, "fl_counts"] = 40.0 + BLANK       # ends at 0.4 x its start
    s1a = get(B.run(log), "S1a")
    assert s1a.decision == "INCONCLUSIVE" and "crashed" in s1a.note


def test_missing_blank_gives_no_reading():
    log, _ = aeration_data()
    log["fl_blank_counts"] = np.nan
    res = B.run(log)
    assert get(res, "S1a").decision == "INCONCLUSIVE"
    assert get(res, "reading quality", endpoint="no blank").estimate == len(log)


# --- peroxide screen, regrowth, half-life ---------------------------------------------------
RANK = {"nanno": 1.0, "thal": 0.3, "dino": 0.1}      # made-up sensitivity, smallest alga hit hardest


def peroxide_data(pulse_cut=0.8):
    lay, rows = B.layout("peroxide_screen", 20990102), []
    for v in lay.itertuples():
        dose = B.NOMINAL_DOSE.get(v.arm, 0.0)
        base = dict(experiment="peroxide_screen", arm=v.arm, species=v.species, tank_id=v.tank_id,
                    replicate=v.replicate, volume_L=0.2)
        if v.species != "none":
            cut = pulse_cut if v.arm == "pulse3_0.8" else min(0.95, RANK[v.species] * dose / 2.0)
            for th in (0, 24, 48, 72):
                net = 100.0 * (1.5 * (1 - cut) if th else 1.0) * REP[v.replicate - 1]
                rows.append(dict(base, timepoint_h=th, ph=8.1, **fl(net)))
        half = 12.0 if v.species == "none" else 6.0   # planted half-lives, hours
        for th in ((0.25, 1, 4, 24) if dose else ()):
            rows.append(dict(base, timepoint_h=th, h2o2_mgL=dose * np.exp(-np.log(2) * th / half)))
    return pd.DataFrame(rows), lay


BLANK_TUBE = {0: 10.0, 2: 10.4, 4: 9.6, 7: 10.0, 14: 10.2}     # made-up blank tube readings


def tube_rows(batch, tube_id, role, growth, exp=np.nan, tank=np.nan, late=1.0):
    """A tube that starts 50 counts above the blank and is `growth` x that on day 7 (`late` x the
    day-7 level on day 14). growth = 0 makes a dead tube that reads like the blank from day 2."""
    out = []
    for d, b in BLANK_TUBE.items():
        if role == "blank":
            v = b
        elif growth == 0:
            v = b + (50.0 if d == 0 else 0.1 if d < 14 else 0.1 + 50.0 * (late - 1.0))
        else:
            v = b + 50.0 * growth ** (min(d, 7) / 7) * (late if d == 14 else 1.0)
        out.append(dict(batch=batch, tube_id=tube_id, role=role, experiment=exp, tank_id=tank, day=d, fl_counts=v))
    return out


def batch(name, samples, heat_killed=0.0, untreated=8.0):
    """samples = [(experiment, tank_id, growth)], plus the three check tubes of the batch."""
    rows = tube_rows(name, f"{name}-blank", "blank", None)
    rows += tube_rows(name, f"{name}-hk", "heat_killed", heat_killed)
    rows += tube_rows(name, f"{name}-un", "untreated_check", untreated)
    for i, (exp, tank, g) in enumerate(samples):
        rows += tube_rows(name, f"{name}-{i:02d}", "sample", g, exp, tank)
    return pd.DataFrame(rows)


def screen_tubes(lay, pulse_growth=2.0, **checks):
    return batch("R1", [("peroxide_screen", v.tank_id, pulse_growth if v.arm == "pulse3_0.8" else 8.0)
                        for v in lay.itertuples() if v.species != "none"], **checks)


def test_regrowth_cut_matches_the_procedure_example():
    # PROCEDURES P7 step 6: untreated grew 8 x, treated grew 2 x -> regrowth cut 75%
    reg = batch("R0", [("peroxide_screen", "T1", 2.0), ("peroxide_screen", "T2", 2.0),
                       ("peroxide_screen", "C1", 8.0), ("peroxide_screen", "C2", 8.0)])
    tubes = B.prepare_regrowth(reg)
    assert tubes.batch_ok.all()
    assert tubes[tubes.tank_id == "T1"].growth.iloc[0] == pytest.approx(2.0)
    res = B.regrowth_compare(tubes, "peroxide_screen", ["T1", "T2"], ["C1", "C2"], B.S3_REGROW_MARK)
    assert res["estimate"] == pytest.approx(0.75)


def test_regrowth_no_regrowth_and_slow_recovery():
    reg = batch("R0", [("peroxide_screen", "T1", 0.0)])
    reg = pd.concat([reg, pd.DataFrame(tube_rows("R0", "R0-slow", "sample", 0.0, "peroxide_screen", "T2", late=1.5))])
    tubes = B.prepare_regrowth(reg).set_index("tube_id")
    limit_net = 3 * np.std([10.0, 10.4, 9.6, 10.0], ddof=1)       # blank mean + 3 x spread, days 0-7
    assert tubes.loc["R0-00", "no_regrowth"] and not tubes.loc["R0-00", "slow_recovery"]
    assert tubes.loc["R0-00", "growth"] == pytest.approx(limit_net / 50.0)   # day 7 set to the limit
    assert tubes.loc["R0-slow", "no_regrowth"] and tubes.loc["R0-slow", "slow_recovery"]
    assert tubes.loc["R0-hk", "no_regrowth"] and not tubes.loc["R0-un", "no_regrowth"]


@pytest.mark.parametrize("checks, why", [(dict(heat_killed=3.0), "heat-killed"),
                                         (dict(untreated=3.0), "untreated check")])
def test_regrowth_batch_checks(checks, why):
    tubes = B.prepare_regrowth(batch("R0", [("peroxide_screen", "T1", 2.0), ("peroxide_screen", "C1", 8.0)], **checks))
    assert not tubes.batch_ok.any() and why in tubes.batch_note.iloc[0]
    res = B.regrowth_compare(tubes, "peroxide_screen", ["T1"], ["C1"], B.S3_REGROW_MARK)
    assert res["decision"] == "INCONCLUSIVE" and np.isnan(res["estimate"])


def test_peroxide_screen_pass_h5_and_half_life():
    log, lay = peroxide_data()
    res = B.run(log, screen_tubes(lay), **SETTINGS)
    assert get(res, "S3-cut").estimate == pytest.approx(0.8, abs=0.01)
    assert get(res, "S3-cut").decision == "PASS"
    rg = get(res, "S3-regrowth")
    assert rg.estimate == pytest.approx(0.75) and rg.decision == "PASS"
    assert get(res, "S3").decision == "PASS"
    assert "0.8 mg/L, up to 3 doses" in get(res, "S3-choice").endpoint
    h5 = get(res, "H5")
    assert h5.decision == "PASS" and h5.estimate == 3        # ranking holds at all 3 doses
    assert get(res, "half-life", endpoint="seawater_h2o2").estimate == pytest.approx(12.0, rel=1e-6)
    assert get(res, "half-life", endpoint="h2o2_0.8 nanno").estimate == pytest.approx(6.0, rel=1e-6)


def test_peroxide_screen_fail():
    log, lay = peroxide_data(pulse_cut=0.0)
    res = B.run(log, screen_tubes(lay), **SETTINGS)
    assert get(res, "S3-cut").decision == "FAIL" and get(res, "S3").decision == "FAIL"


def test_peroxide_screen_bleached_not_killed_is_inconclusive():
    log, lay = peroxide_data()
    res = B.run(log, screen_tubes(lay, pulse_growth=7.0), **SETTINGS)     # regrowth cut 12.5% < 25%
    assert get(res, "S3-cut").decision == "PASS"
    assert get(res, "S3-regrowth").estimate == pytest.approx(0.125)
    s3 = get(res, "S3")
    assert s3.decision == "INCONCLUSIVE" and "bleached or damaged, not killed" in s3.note


def test_peroxide_screen_needs_a_valid_regrowth_result():
    log, lay = peroxide_data()
    assert get(B.run(log, None, **SETTINGS), "S3").decision == "INCONCLUSIVE"          # no tubes at all
    res = B.run(log, screen_tubes(lay, heat_killed=3.0), **SETTINGS)                   # batch check fails
    assert get(res, "S3-regrowth").decision == "INCONCLUSIVE" and get(res, "S3").decision == "INCONCLUSIVE"


def test_open_settings_are_reported_as_not_defined():
    log, lay = peroxide_data()
    res = B.run(log, screen_tubes(lay))             # no size order, no kit step, no slopes
    assert get(res, "H5").decision == "NOT DEFINED"
    hl = get(res, "half-life")
    assert np.isnan(hl.estimate) and "NOT DEFINED" in hl.endpoint
    order = B.parse_size_order("nanno,dino,thal")   # the other order: thal now expected least cut
    assert get(B.run(log, screen_tubes(lay), size_order=order), "H5").decision == "FAIL"
    with pytest.raises(ValueError):
        B.parse_size_order("nanno,thal")
    assert B.parse_chlk("nanno=0.02,dino=0.05") == {"nanno": 0.02, "dino": 0.05}
    with pytest.raises(ValueError):
        B.parse_chlk("akashiwo=0.02")


# --- exclusions -----------------------------------------------------------------------------
def test_manual_exclusion_only_changes_per_protocol():
    log, lay = aeration_data(dino_cut=0.5)
    bad = tid(lay, "high", "dino", 3)
    log.loc[(log.tank_id == bad) & (log.timepoint_h > 0), "fl_counts"] *= 3       # this flask grew a lot
    log.loc[log.tank_id == bad, ["excluded", "exclusion_reason"]] = [1, "equipment: air line off 14 h"]
    res = B.run(log)
    pp, allv = get(res, "S1a"), get(res, "S1a", "all-vessels")
    assert pp.n == "2 v 3" and allv.n == "3 v 3"
    assert pp.decision == "PASS" and allv.estimate < pp.estimate
    ex = res[(res.hypothesis == "exclusion") & (res.analysis_set == "per-protocol")]
    assert bad in ex.endpoint.iloc[0] and "air line" in ex.note.iloc[0]


def test_too_few_vessels_is_inconclusive():
    log, lay = aeration_data(dino_cut=0.5)
    gone = [tid(lay, "high", "dino", r) for r in (1, 2)]
    log.loc[log.tank_id.isin(gone), ["excluded", "exclusion_reason"]] = [1, "lost"]
    assert get(B.run(log), "S1a").decision == "INCONCLUSIVE"


def test_dose_error_rule():
    log, lay = peroxide_data()
    bad = tid(lay, "h2o2_1.6", "thal", 2)
    log.loc[(log.tank_id == bad) & (log.timepoint_h == 0.25), "h2o2_mgL"] = 0.5      # 31% of 1.6
    excl = B.exclusions(B.prepare(log))
    assert list(excl) == [("peroxide_screen", bad)] and "dose error" in excl[("peroxide_screen", bad)]


def test_airflow_rule_needs_two_checks_in_a_row():
    log, lay = aeration_data()
    bad = tid(lay, "high", "nanno", 1)
    log.loc[(log.tank_id == bad) & (log.timepoint_h == 24), "airflow_mL_min"] = 200.0   # 33% low, once
    assert B.exclusions(B.prepare(log)) == {}
    log.loc[(log.tank_id == bad) & (log.timepoint_h == 48), "airflow_mL_min"] = 200.0   # twice in a row
    assert ("aeration_screen", bad) in B.exclusions(B.prepare(log))


def test_microscope_rule_two_checks_in_a_row_and_mix_is_not_contamination():
    log, lay = aeration_data()
    nanno, dino = tid(lay, "still", "nanno", 1), tid(lay, "still", "dino", 1)
    for t in (nanno, dino):
        log.loc[(log.tank_id == t) & log.timepoint_h.isin([0, 48]), ["grazers_seen", "foreign_gt10pct"]] = [0, 1]
    excl = B.exclusions(B.prepare(log))
    assert ("aeration_screen", nanno) in excl and ("aeration_screen", dino) not in excl
    log.loc[(log.tank_id == dino) & log.timepoint_h.isin([0, 48]), "grazers_seen"] = 1
    assert "grazers" in B.exclusions(B.prepare(log))[("aeration_screen", dino)]
    log.loc[(log.tank_id == nanno) & (log.timepoint_h == 48), "foreign_gt10pct"] = 0   # one check only
    assert ("aeration_screen", nanno) not in B.exclusions(B.prepare(log))


# --- tank run -------------------------------------------------------------------------------
UNTREATED_UGL = {22: 6.0, 23: 9.0, 24: 12.0, 25: 15.0, 26: 12.0}     # made-up bloom, then 4 ug/L
TREATED_UGL = {22: 6.0, 23: 9.0, 24: 11.0, 35: 1.5}                  # made-up, then 3 ug/L


def tank_data():
    """14 made-up tanks: 2 ug/L through day 21, then the series above. Every treated tank: forecast
    fires (model) and treatment starts on day 22, OFF on day 25, one HUMAN on day 30."""
    lay, rows = B.layout("tank_run", 20990104), []
    for v in lay.itertuples():
        base = dict(experiment="tank_run", arm=v.arm, species=v.species, tank_id=v.tank_id,
                    replicate=v.replicate, volume_L=6.0)
        treated = v.arm != "untreated"
        for d in range(46):
            ugl = 2.0 if d <= 21 else (TREATED_UGL.get(d, 3.0) if treated else UNTREATED_UGL.get(d, 4.0))
            rows.append(dict(base, day=d, do_mgL=5.5 if d == 33 else 8.0, ph=8.1, temp_c=21.0,
                             air_on_h=24.0 if (treated and "air" in v.arm and d in (23, 24)) else np.nan,
                             **fl(ugl / K)))
        if treated:
            events = [(22, "FORECAST", "model"), (22, "ON", np.nan), (25, "OFF", np.nan), (30, "HUMAN", np.nan)]
            if "peroxide" in v.arm:
                events += [(22, "PULSE", np.nan), (23, "PULSE", np.nan), (24, "SKIP", np.nan)]
            for d, ev, trig in events:
                rows.append(dict(base, day=d, event=ev, trigger=trig, dose_mgL=0.8 if ev == "PULSE" else np.nan))
    return pd.DataFrame(rows), lay


def tank_tubes(lay, treated_growth=2.0):
    return batch("T1", [("tank_run", v.tank_id, 8.0 if v.arm == "untreated" else treated_growth)
                        for v in lay.itertuples()])


def test_tank_descriptive_metrics():
    log, lay = tank_data()
    tab = B.tank_run(B.prepare(log), B.prepare_regrowth(tank_tubes(lay)), SETTINGS["chlk"]).set_index("tank_id")
    assert len(tab) == 14
    u = tab.loc[tid(lay, "untreated", "dino")]
    assert (u.peak_ugL, u.peak_day, u.days_above, u.first_day_above) == pytest.approx((15.0, 25, 3, 24))
    assert np.isnan(u.forecast_day) and np.isnan(u.lead_days) and u.doses == 0 and u.air_h == 0
    assert u.low_ratio == pytest.approx(1.0) and not u.below_floor
    t = tab.loc[tid(lay, "3_days_later:air_peroxide", "dino")]
    assert (t.peak_ugL, t.peak_day, t.days_above, t.first_day_above) == pytest.approx((11.0, 24, 1, 24))
    assert (t.forecast_day, t.lead_days, t.treat_start_day) == (22, 2, 22) and t.start_signal == "model"
    assert (t.air_h, t.on_episodes, t.doses, t.doses_skipped) == (48.0, 1, 2, 1)
    assert t.h2o2_mg == pytest.approx(2 * 0.8 * 6.0)
    assert t.warmup_mean == pytest.approx(2.0 / K)
    assert t.low_ratio == pytest.approx(0.75) and bool(t.below_floor)      # 1.5 / 2.0, under 0.80
    assert (t.min_do, t.safety_stops, t.human) == (5.5, 0, 1)
    assert t.regrowth_cut == pytest.approx(0.75)                 # grew 2 x vs untreated dino 8 x
    air = tab.loc[tid(lay, "at_forecast:air", "thal")]
    assert (air.air_h, air.doses) == (48.0, 0) and air.regrowth_cut == pytest.approx(0.75)


def test_tank_run_has_no_pass_or_fail_and_reports_no_bloom():
    log, lay = tank_data()
    nanno = tid(lay, "untreated", "nanno")
    sel = (log.tank_id == nanno) & log.fl_counts.notna()
    log.loc[sel, "fl_counts"] = (log.loc[sel, "fl_counts"] - BLANK) / 2 + BLANK      # peaks at 7.5 ug/L
    res = B.run(log, tank_tubes(lay), **SETTINGS)
    tank = res[res.experiment == "tank_run"]
    assert set(tank.decision) == {"REPORTED"} and tank.lo.isna().all()
    nb = tank[(tank.hypothesis == "no-bloom") & (tank.analysis_set == "per-protocol")]
    assert len(nb) == 1 and nanno in nb.endpoint.iloc[0]
    peak = get(res, "tank", endpoint=f"{tid(lay, 'untreated', 'dino')} (dino, untreated): highest chlorophyll")
    assert peak.estimate == pytest.approx(15.0) and peak.units == "ug/L"


def test_tank_without_slope_backup_rule_and_failed_batch():
    log, lay = tank_data()
    t = tid(lay, "at_forecast:peroxide", "dino")
    log.loc[(log.tank_id == t) & (log.event == "FORECAST"), "trigger"] = "rule"
    tubes = B.prepare_regrowth(tank_tubes(lay))
    tab = B.tank_run(B.prepare(log), tubes, {"dino": K}).set_index("tank_id")
    assert np.isnan(tab.loc[t, "forecast_day"]) and "the forecast gave no lead time" in tab.loc[t, "note"]
    n = tab.loc[tid(lay, "at_forecast:peroxide", "nanno")]           # no slope given for nanno
    assert np.isnan(n.peak_ugL) and np.isnan(n.days_above) and "--chlk" in n.note
    assert n.low_ratio == pytest.approx(0.75) and n.doses == 2      # numbers that need no slope stay
    bad = B.prepare_regrowth(batch("T1", [("tank_run", v.tank_id, 2.0) for v in lay.itertuples()], untreated=2.0))
    tab = B.tank_run(B.prepare(log), bad, SETTINGS["chlk"]).set_index("tank_id")
    assert np.isnan(tab.loc[t, "regrowth_cut"]) and "INCONCLUSIVE" in tab.loc[t, "regrowth_note"]


def test_tank_crash_rule_and_both_analysis_sets():
    log, lay = tank_data()
    t = tid(lay, "at_bloom:air", "dino")
    log.loc[(log.tank_id == t) & (log.day == 21) & log.fl_counts.notna(), "fl_counts"] = 0.05 * 2.0 / K + BLANK
    excl = B.exclusions(B.prepare(log))
    assert list(excl) == [("tank_run", t)] and "crashed" in excl[("tank_run", t)]
    tabs = B.tank_tables(log, tank_tubes(lay), SETTINGS["chlk"])
    assert t not in set(tabs[tabs.analysis_set == "per-protocol"].tank_id)      # the hole is left empty
    assert t in set(tabs[tabs.analysis_set == "all-vessels"].tank_id)
    assert len(tabs[tabs.analysis_set == "per-protocol"]) == 13


def test_full_run_prints(capsys):
    a, _ = aeration_data()
    p, play = peroxide_data()
    t, tlay = tank_data()
    log = pd.concat([a, p, t], ignore_index=True)
    reg = pd.concat([screen_tubes(play), tank_tubes(tlay)], ignore_index=True)
    res = B.run(log, reg, **SETTINGS)
    B.print_table(res, B.tank_tables(log, reg, SETTINGS["chlk"]))
    out = capsys.readouterr().out
    assert "Primary decisions that change when exclusions are ignored: none" in out
    assert "Tank run, one tank per group" in out
    with pytest.raises(ValueError):
        B.prepare(log.assign(experiment="aeration_loop"))       # an old-plan file is refused


# --- rows that used to drop out without a word (review of 2026-12-08) -------------------------
def test_constant_blank_tube_still_gives_a_growth_ratio():
    reg = batch("R0", [("peroxide_screen", "T1", 0.0), ("peroxide_screen", "T2", 0.0),
                       ("peroxide_screen", "C1", 8.0), ("peroxide_screen", "C2", 8.0)])
    reg.loc[reg.role == "blank", "fl_counts"] = 10.0             # the blank reads the same every day
    tubes = B.prepare_regrowth(reg)
    dead = tubes[tubes.tank_id == "T1"].iloc[0]
    assert tubes.batch_ok.all() and dead.no_regrowth
    assert dead.growth == pytest.approx(B.MIN_DETECT_COUNTS / 50.0)
    res = B.regrowth_compare(tubes, "peroxide_screen", ["T1", "T2"], ["C1", "C2"], B.S3_REGROW_MARK)
    assert res["n"] == "2 v 2" and res["estimate"] > 0.99 and "left out" not in res["note"]


def test_regrowth_rows_that_match_nothing_stop_the_run():
    log, lay = peroxide_data()
    reg = screen_tubes(lay)
    one = reg[reg.role == "sample"].tube_id.iloc[0]
    with pytest.raises(ValueError, match="not in the tank log"):
        B.run(log, reg.assign(tank_id=reg.tank_id.where(reg.tube_id != one, "PS7")), **SETTINGS)
    with pytest.raises(ValueError, match="unknown experiment"):
        B.run(log, reg.assign(experiment=reg.experiment.where(reg.tube_id != one, "peroxide screen")), **SETTINGS)
    for col, why in (("experiment", "sample row"), ("tank_id", "sample row"), ("batch", "no batch")):
        with pytest.raises(ValueError, match=why):
            B.run(log, reg.assign(**{col: reg[col].where(reg.tube_id != one)}), **SETTINGS)


def test_rows_without_arm_or_species_still_count_for_their_tank():
    log, lay = tank_data()
    want = B.tank_run(B.prepare(log), B.prepare_regrowth(tank_tubes(lay)), SETTINGS["chlk"])
    bare = log.copy()
    bare.loc[bare.event.notna(), ["arm", "species"]] = np.nan    # event rows with only the tank code
    got = B.tank_run(B.prepare(bare), B.prepare_regrowth(tank_tubes(lay)), SETTINGS["chlk"])
    pd.testing.assert_frame_equal(got, want)
    a, alay = aeration_data()
    dino = tid(alay, "still", "dino", 1)
    checks = pd.DataFrame([dict(experiment="aeration_screen", tank_id=dino, timepoint_h=t, grazers_seen=1)
                           for t in (0, 48)])
    assert ("aeration_screen", dino) in B.exclusions(B.prepare(pd.concat([a, checks], ignore_index=True)))
    with pytest.raises(ValueError, match="more than one arm"):
        B.prepare(pd.concat([a, checks.assign(arm="high")], ignore_index=True))
    with pytest.raises(ValueError, match="no tank_id"):
        B.prepare(pd.concat([a, checks.assign(tank_id=np.nan)], ignore_index=True))
    with pytest.raises(ValueError, match="no species on any row"):
        B.prepare(checks.assign(arm="still", species=np.nan))


def test_device_event_labels_count_one_episode():
    log, lay = tank_data()
    t = tid(lay, "at_forecast:air", "dino")
    base = log[log.tank_id == t].iloc[0][["experiment", "arm", "species", "tank_id", "volume_L"]].to_dict()
    log = log[~((log.tank_id == t) & log.event.isin(["ON", "OFF"]))]
    dev = [(22, "START"), (23, "ON"), (24, "ON"), (25, "OFF_FLOOR"), (31, "START"), (32, "idle"),
           (33, "ON"), (39, "STOP_MAX_ON")]                       # the labels the device prints
    log = pd.concat([log, pd.DataFrame([dict(base, day=d, event=e) for d, e in dev])], ignore_index=True)
    r = B.tank_run(B.prepare(log), B.prepare_regrowth(tank_tubes(lay)), SETTINGS["chlk"]).set_index("tank_id").loc[t]
    assert (r.on_episodes, r.treat_start_day, r.floor_offs, r.max_ons) == (2, 22, 1, 1)
    with pytest.raises(ValueError, match="unknown event"):
        B.prepare(log.assign(event=log.event.replace("START", "BEGIN")))


def test_h2o2_total_uses_the_tank_volume_or_is_not_defined():
    log, lay = tank_data()
    t = tid(lay, "at_forecast:peroxide", "dino")
    log.loc[log.event == "PULSE", "volume_L"] = np.nan           # volume logged on reading rows only
    tubes = B.prepare_regrowth(tank_tubes(lay))
    r = B.tank_run(B.prepare(log), tubes, SETTINGS["chlk"]).set_index("tank_id").loc[t]
    assert r.doses == 2 and r.h2o2_mg == pytest.approx(2 * 0.8 * 6.0)
    r = B.tank_run(B.prepare(log.assign(volume_L=np.nan)), tubes, SETTINGS["chlk"]).set_index("tank_id").loc[t]
    assert r.doses == 2 and np.isnan(r.h2o2_mg) and "H2O2 dosed not defined" in r.note


def test_a_regrowth_path_that_does_not_exist_stops_the_run(tmp_path, capsys):
    log = tmp_path / "log.csv"
    aeration_data()[0].to_csv(log, index=False)
    out = ["--out", str(tmp_path / "res.csv"), "--tanks-out", str(tmp_path / "tanks.csv")]
    with pytest.raises(SystemExit, match="regrowth file not found"):
        B.main(["--log", str(log), "--regrowth", str(tmp_path / "regrowh.csv")] + out)
    assert not (tmp_path / "res.csv").exists()
    if not os.path.exists(B.IN_REGROWTH):                         # no path given: it says so and goes on
        B.main(["--log", str(log)] + out)
        assert "no regrowth file at" in capsys.readouterr().out and (tmp_path / "res.csv").exists()


def test_tank_table_and_result_rows_come_from_one_pass():
    log, lay = tank_data()
    res, tanks = B.run_all(log, tank_tubes(lay), chlk=SETTINGS["chlk"])
    pd.testing.assert_frame_equal(tanks, B.tank_tables(log, tank_tubes(lay), SETTINGS["chlk"]))
    pd.testing.assert_frame_equal(res, B.run(log, tank_tubes(lay), chlk=SETTINGS["chlk"]))
    assert list(tanks.analysis_set.unique()) == ["per-protocol", "all-vessels"] and len(tanks) == 28
