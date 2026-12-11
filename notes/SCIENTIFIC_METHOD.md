# The project as one experiment — scientific-method summary

**Update this file at the end of every work session.** It is the single place
where the project's question, hypotheses, variables, controls, results, and
conclusion are kept current. Last updated: 2026-09-23 (label rebuilt on the lab scale).

## Overarching question

Can chlorophyll-a blooms in Long Island Sound be forecast far enough ahead to
be useful to a monitoring program, using the water-quality data the state
already collects?

## Phase 1 — Build and test the forecast (2026-05 → 2026-08)

- **Hypothesis:** bloom exceedances (chlorophyll > 10 µg/L) can be predicted
  21 days ahead from routine in-situ measurements.
- **Independent variables:** the predictors — chlorophyll history, temperature,
  salinity, dissolved oxygen, nutrients, tidal anomalies, wind, season, station.
- **Dependent variable:** forecast skill on held-out years — AUC, precision,
  recall (POD), lift over climatology.
- **Controls:** trivial reference forecasts — always-alert, persistence
  ("was it blooming last visit?"), station × season climatology.
- **Constants:** 21-day horizon, 10 µg/L threshold, train ≤2019 / val 2020–22 /
  test 2023–25 (and rolling-origin CV 2015–2025), threshold chosen on
  validation only, station-year clustered bootstrap (n=2000, seed 42) for every
  interval claim.
- **Result — partly supported.** Ranking skill is real (AUC 0.875; beats
  always-alert decisively) but precision caps at 0.14 and the model is not
  clearly better than climatology. Thirteen pre-registered improvements
  (nutrients, wind, satellite chl, calibration, XGBoost, station gating, a
  912-config basin search at the 52nd percentile of chance, …) were rejected.
  Side findings: low DO raises bloom odds (0.19 → 0.30); temperature is
  uninformative; no point of no return; the 2016 rust tide was invisible to
  the data.

## Phase 2 — Explain the ceiling (2026-08-31 → 09-01)

- **Hypothesis (pre-registered):** the precision ceiling is caused by sampling
  cadence — 21-day gaps vs blooms that develop faster than that.
- **Independent variable:** sampling interval (15 min → 1, 3, 7, 14, 21, 28 d),
  varied by subsampling Narragansett Bay's continuous sonde record.
- **Control:** Narragansett Bay at full cadence — same recipe, same features,
  same bloom definition, same evaluation. 4.52M readings, 18 stations,
  2005–2023.
- **Pre-registered criterion:** precision at 21-day cadence < 0.30 confirms.
- **Result — rejected.** Dense data: onset precision 0.66 [0.62, 0.69] over
  nine test years, beats every trivial rule. Thinned to 21 days: 0.52, not
  0.14. LIS's own 15-minute buoys: 0.16–0.18 (boat level). Cadence costs
  ~0.3 precision but is not the primary cause.
- Also measured, newly possible with dense data: median bloom lasts 4 days,
  ramps in ~3; DO conditioning and no-PONR replicate across bays;
  temperature dependence does not (flat in LIS, strong in Narragansett).

## Phase 3 — The revised explanation (2026-09-01)

- **Hypothesis:** precision is bounded by event rarity.
- **Tests:** (a) make Narragansett's bloom definition as rare as LIS's (5% of
  days → chl > 52.5 µg/L sonde) and rerun; (b) examine LIS bloom frequency by
  year, with Narragansett as the untreated control.
- **Result — supported.** (a) At matched rarity precision falls to LIS level
  (0.14 single-year; 0.29–0.48 pooled). (b) LIS station-days > 10 µg/L:
  42–59% in 2009–2013 → 9% in 2014 → 3–11% every year since; Narragansett
  held at ~30–40% throughout. (Attribution to the nitrogen TMDL was withdrawn
  2026-09-05: see the satellite cross-check below.)
- **Secondary finding:** at matched rarity, dense sampling still gives
  7–8× lift [lower CI 5.3–6.0] vs the boat network's 2.7× — sensors improve
  *where to look*, not *how often alerts are right*.
- **Tuning search (360 configs, pre-registered):** the reference model is
  already the optimum at its bloom definition; a lift-maximising rule merely
  chases rarer labels.

**Satellite cross-check (2026-09-05).** The 2014 cliff in the lab record
could be a lab/method change, so it was tested against an instrument with no
2014 change: MODIS-Aqua L3m daily chlor_a, 4 km grid, 5×5-pixel patch (~20 km)
around each of the 50 stations (`data/modis_station_daily.csv`; script
`src/models/experiments/cliff_satellite_check.py`, criterion fixed in the
docstring before the run). *Criterion:* station-days with valid_frac ≥ 0.5;
threshold = 75th percentile of satellite chl over 2005–2013 pooled
(= 10.6 satellite units, n = 40,241); R = share(2015–2023) / share(2009–2013),
station-year clustered bootstrap (n = 2000, seed 42); step confirmed if
R < 0.5 with CI upper < 0.7, no step if CI lower > 0.8. *Result:* satellite
share above threshold 0.240 (2009–2013, n = 22,547) → 0.202 (2014, n = 4,225)
→ 0.260 (2015–2023, n = 41,212); **R = 1.08 [1.01, 1.16] — NO STEP.**
Sensitivity at an absolute 10: R = 1.08 [1.01, 1.16]. Annual mean satellite chl
7.4–11.1 throughout (8.9 pre, 9.3 post). The lab record over the same years:
0.469 (n = 1,877) → 0.092 (n = 401) → 0.060 (n = 3,361), R = 0.13 [0.10, 0.15];
restricted to the same station-days on which the satellite is valid (so not a
coverage artefact): lab 0.395 (n = 408) → 0.037 (n = 107) → 0.040 (n = 891),
R = 0.10 [0.07, 0.14], while the satellite on those very days is 0.348 → 0.421
→ 0.339, R = 0.97 [0.83, 1.16]. Matched-day 2×2: pre-2014 (n = 810) lab and
satellite exceed together 104 times vs 74 expected by chance, kappa 0.18; from
2014 on (n = 1,147) 16 vs 17 expected, kappa 0.00 — the weak day-level
agreement that existed vanishes exactly in 2014. Satellite valid-day fraction
is flat (0.21–0.28 per year; 0.23 in 2014), so the satellite population did
not change. *Meaning for the thesis:* an independent instrument sees no change
in LIS surface chlorophyll across 2014, so the cliff most likely lives in the
lab record (method, lab, or protocol change), not in the Sound. The "LIS is
bloom-rare because the TMDL worked" reading (Phase 3 result (b), §15 of the
fork) is therefore not supported and must be softened to: the *label* became
rare in 2014 for reasons not yet established, and that label rarity — whatever
its cause — is what caps precision. The rarity mechanism (Phase 3 (a), matched-
rarity test) stands; the ecological attribution does not. *Limits:* MODIS
chlor_a is biased in optically complex estuarine water and averages a 20 km
patch around a point sample, and even before 2014 it agreed with the lab only
weakly (kappa 0.18–0.25), so it is a coarse witness; but a 5–8× fall in
exceedance frequency would move a 20 km surface mean, and the satellite moved
by +8 % [+1, +16]. Only 24 % of station-days are satellite-valid (cloud, land
adjacency), so matched-day n is modest (43–155 per year). Written to
`data/cliff_satellite_check.csv` and `figures/model/fig_cliff_satellite.png`; the
draft email to CT DEEP / UConn (`notes/EMAIL_DRAFT_2014_CLIFF.md`) should now
ask specifically about a 2014 chlorophyll method change.

**The cliff is in the sensor, not the lab (2026-09-23).** CT DEEP replied on
2026-09-22: same sampling procedures, analysis methods and analytical laboratory
for 30+ years; they recall a region-wide change in chlorophyll and blooms
"around 2011". That ruled out the lab-change reading above, so the label source
was checked. `bloom_28d` is built from `Chlorophyll`, the CTD fluorometer, not
lab CHLA. Matched to surface lab CHLA on the same station-date
(`src/models/experiments/sensor_vs_lab_chl.py`, `data/sensor_vs_lab_chl.csv`),
sensor ÷ lab (median per year) is 2.08-4.79 in 1994-1999, 0.96-1.37 in
2003-2008, 1.77-3.22 in 2009-2013, 0.80-1.05 in 2016-2021 and 0.86-1.31 in
2022-2024. `Corrected_Chlorophyll` is 0.82-1.35 of lab in every year 1995-2021,
and empty for 2022-2024. Lab exceedance share (>10 µg/L) has no 2014 step: it is
0.10-0.23 in 2008-2011, 0.03-0.07 in 2012-2017 and 0.10-0.19 in 2018-2021, a
real temporary low that fits DEEP's recollection (lab n is low in 2012-2013).
*Meaning:* the 2014 label cliff is mostly a sensor scale change on top of a
smaller real dip. Training labels are inflated in 1994-1999 and 2009-2013; the
test years are near lab scale. The "cliff lives in the lab record" sentence
above is withdrawn. *Next:* the label rebuild is pre-registered in
`notes/LABEL_REBUILD_PREREG.md` (primary S1 = Corrected_Chlorophyll with a
documented gap fill; S1 becomes the headline whichever way it moves). All LIS
headline numbers stand as "original sensor-scale label" until it runs. The user
replied to the whole thread on 2026-09-23, asking whether the fluorometer or its
calibration changed around 2014 and whether the corrected field is the one to use;
the 2022-2024 gap question is held for the next reply.

**Label rebuilt on the lab scale (2026-09-23), per `notes/LABEL_REBUILD_PREREG.md`.**
`src/models/label_rebuild.py` rebuilds `Chlorophyll` and every chlorophyll-derived
feature for each series. Gate G1 passed: rebuilding the original sensor series (S0)
reproduced all 14 columns to 2e-13, and test AUC 0.8150 / precision 0.500 exactly.
The headline, S1 (DEEP's `Corrected_Chlorophyll`, gap-filled), gives test AUC
**0.804 [0.706, 0.878]**, base rate 6.3%, and at t=0.60 precision **0.316
[0.179, 0.424]**, recall 0.477, lift **5.03 [3.50, 6.88]**. The original label gave
0.815, 7.2%, 0.500, 0.486 and 6.99. The training positive rate falls from 22.7% to
5.5%. S2 (sensor divided by the yearly sensor/lab ratio) agrees: AUC 0.799, lift 4.05
[3.17, 5.32]. S3 (label from lab samples only, 161 test rows, 15 events): AUC 0.760
[0.52, 0.92]. All five pre-registered predictions were right. *Meaning:* ranking
skill survives the correction almost unchanged, but alert precision at the old 0.60
threshold drops from one in two to about one in three. Lift stays around 4-5×
because the base rate barely moves. The old precision was partly the model learning
the sensor's inflated scale. S1 now replaces S0 as the headline. Still to re-run on
S1: per-station operating points, the 21-day operating point, decision value, IEC
zero-shot, the rarity/overlap comparison, then KEY_NUMBERS, CLAUDE.md, the README,
the deck and the board.

**DEEP: use the lab data (2026-09-23, 11:52).** O'Brien-Clayton: "I would not use
the in situ fluorometer data at this point. Use the lab data." The CTD changed from a
SeaBird to a YSI EXO2 around 2009/2010, which fits sensor ÷ lab rising from 1.37 in
2008 to 1.84-2.25 in 2009-2010. A DEEP seasonal is comparing lab and in-situ values. So
Amendment A1 added S4 before it was run: chlorophyll features and label both from lab
surface CHLA only. Its result is test AUC **0.782 [0.595, 0.921]**, lift 5.0
[0.0, 9.9], on 161 rows with 15 events. ERDDAP lab data end 2024-06-04, so the test
covers only 2023 to May 2024. Both predictions were right (P6, P7). The interval is
wider than 0.30, so under the pre-registered rule S4 is "consistent with S1, not yet
measurable on its own". **Reporting from now on:** the label definition is the lab
(S4). The skill estimate is S1's, AUC 0.804 [0.706, 0.878] and lift 5.0 [3.5, 6.9] *(superseded 2026-09-28 by the leak fix: AUC 0.789, and lift 5 withdrawn because t=0.60 was test-chosen; see the entry of that date)*, on
the full 2023-2025 test, with S4's interval beside it. S4 becomes final when DEEP
releases lab chlorophyll after June 2024. *Open design question:* lab chlorophyll
arrives months after sampling, so a real-time forecast can't use lab-based
chlorophyll features. The label should be lab. Real-time features will have to come
from sensors (LISICOS buoys for the prospective season), which is a separate question
from the one settled here. M. Lyman (DEEP) then confirmed that the corrected
chlorophyll "has been corrected against the lab data", which supports using S1 as the
full-coverage skill estimate. The one gap still open is 2022-2024, where the corrected
field is empty.

### Session addenda (2026-09-01, evening)
- Pre-registered 360-config tuning search: the reference model is the
  optimum at its bloom definition; lift-maximising selection chases rarity.
- Lift at LIS rarity over nine CV years: 7–8× vs 2.7× (dense sampling
  triples ranking skill; precision still rarity-capped).
- The 2014 cliff: LIS bloom-days 42–59% (2009–13) → 9% (2014) → 3–11%
  since; Narragansett flat — awaiting DEEP/UConn confirmation (email drafted).
- Probability 21 d before onset: LIS median 0.46, Narragansett 0.85; most
  of the 3-week signal is seasonal; Narragansett curve flat −21→−1.
- Calibration: LIS days scored ≥0.9 bloomed 58% of the time (7/12) — ranking
  monotonic, confidence inflated; report lift/ranking, not raw probabilities.
- Positioning vs CyFi / Mermer 2024 / NOAA: different question (forecast vs
  nowcast), stricter evaluation; never "better".

## Phase 4 — Does the model transfer? (2026-09-03)

**Question.** Is the bloom-precursor signature learned in Narragansett specific
to that bay, or general?

**Test 1, export (fork findings §19).** The frozen Narragansett model, applied
with no retraining to six other systems (Chesapeake Bay, six NERRS reserves,
UK shelf via Cefas SmartBuoys, Australian IMOS moorings, western Lake Erie,
SF Bay/Suisun Delta; 124k–144k station-days), after quantile-rescaling each
site's chlorophyll. IV: training site. DV: onset-only lift over always-alert,
AUC, station-year bootstrap CIs. Control: a model refit on each site's own
data, a chl>c rule, climatology. Result: exported model within CI of the local
refit at NERRS, UK, Australia and Lake Erie; clearly below it at Chesapeake and
SF Delta (both tidal-fresh). Raw transfer without rescaling never alerts
anywhere; rescaling is the whole trick. No method beats the simple rule by much
at any estuary; the model's edge is ranking (AUC 0.86 vs 0.73 in the UK).

**Test 2, import (§20).** A model trained on all six foreign sites, never shown
Narragansett, tested on Narragansett 2023: lift 1.64 [1.31, 2.10], AUC 0.76 vs
the local model's 2.00, 0.84. Transfer is asymmetric: exports well, does not
replace local data where blooms are strong.

**Test 3, water-type models (§22, pre-registered).** Hypothesis: models per
salinity regime (fresh / estuarine / marine) would fix the tidal-fresh
failures. Leave-one-site-out across 12 site×regime holdouts. Regime model
pooled lift 1.36 [1.32, 1.40] vs single Narragansett model 1.45 [1.37, 1.54]
vs all-sites-pooled 1.37. **Rejected.** Water type carries no information
beyond data volume; the run-up shape is universal, only its strength varies.

**Deliverable.** `predict_anywhere.py` + a 122 kB frozen model: anyone with
sub-daily chlorophyll (plus optional temp/sal/DO) can score their site.
Verified to reproduce the harness to three decimals (Lake Erie, SF Bay); does
not reproduce LIS (a 7-day daily-sonde model asked a 21-day question on
boat visits: AUC 0.77 vs 0.875 for the LIS-trained model).

**Also this session.** Narragansett's nitrogen load fell >50% after 2006 with
no exceedance cliff, which weakens the pure-TMDL reading of the LIS 2014 step;
reply drafted to the existing June thread with CT DEEP (O'Brien-Clayton) and
UConn (O'Donnell, Fake) asking whether 2014 was a method change.

## Phase 5 - Can the model go global on satellite data? (2026-09-04)

**Question.** Sub-daily sondes exist at a few hundred stations; satellites see
every coast daily. Does a satellite-chlorophyll-driven version of the model
keep useful 7-day onset skill?

**Design (pre-registered).** 89 sonde stations across seven systems; daily
satellite chlorophyll at each from four products (OLCI 300 m, gap-filled 2 km,
VIIRS 4 km, OLCI 4 km) plus 1 km SST; features from the satellite series only;
truth from the sondes. GO if satellite-refit onset lift >= 1.3 (CI > 1), beating
a satellite threshold rule, with >= 60% of onsets observable in the prior week.

**Result.** NO-GO at every resolution. Satellite refit lift 1.07-1.26 (CIs
above 1 but below the bar); climatology with no satellite data beats it
everywhere but the open shelf; the exported Narragansett model gets nothing
from satellite input (lift ~1.0). Satellite chlorophyll agrees weakly with the
sondes inside estuaries (Spearman 0.1-0.2; 0.4-0.8 offshore) and is visible
only 20-40% of days. Scored against its own label the satellite model reports
lift 1.75, i.e. it predicts itself, not the water: the key caveat for any
satellite HAB product validated without in-situ truth. Fork findings 23, fig 10.

**Also this session.** A pre-registered test of water-type ("regime") models
also failed (fork 22): regime lift 1.36 vs the single Narragansett model 1.45.
Coverage roadmap therefore stands at: exported Narragansett model at any site
with sub-daily sondes (predict_anywhere.py), local refit where >= 3 years of
local data exist, satellites for nowcast screening only.

## Phase 6 - How many sites can the model run on today? (2026-09-05)

**Question.** With satellites ruled out (Phase 5), coverage is the set of public
sub-daily chlorophyll sondes. How many exist, and does the exported model work
on them blind?

**Method.** Crawled the 48 public fixed-platform ERDDAP servers for datasets
with a chlorophyll variable and a measured cadence of 1-60 min; 325 found,
172 eligible fixed sondes (~1,400 station-years) after removing cruise,
glider and duplicate records. Ran the frozen Narragansett model on the 100
longest, scoring each with the section-19 protocol (own-site p75 label,
onset rows, one calibration slice for the threshold, station-year bootstrap).

**Result.** 87 new sites with predictions, 74 scored: median onset lift
1.58, 67 of 74 with a CI above 1.0, none below, median AUC 0.74.
Gulf of Mexico, Florida, Carolinas, California, Great Lakes, Alaska, British
Columbia, New Hampshire, Hawaii and six other Pacific islands. Same skill band
as the seven-network test. Fork findings 24, fig 11, data/registry/.

**Where the project now stands.** One model, trained on one bay, produces a
useful 7-day bloom-onset probability at every public sub-daily chlorophyll
sonde tested (80 systems), with skill set by each site's bloom
statistics rather than by the model; it cannot be driven by satellites.
Retraining on a site's own data was tested three ways (seven-network refits,
regime models, refits at the 11 best ERDDAP sites) and never beat the exported
model on marine or open-coast sites (median delta lift -0.06 at the ERDDAP
sites); it helps only in tidal-fresh and estuarine water with 3+ local years.

## Phase 7 - Is every result documented and reproducible? (2026-09-05)

**Question.** Could a stranger regenerate every number in both repos from the
notes, the scripts and the public data, without asking us anything?

**Method.** Audited both repos: git status, every findings section checked
for a named script, every referenced script checked for existence, every
data source checked for a fetch script or download URL, then the committed
`environment.yml` built from scratch into a fresh conda env and used to run
the pipeline.

**Result.** Code was fully committed and every data source had a documented
route, but four gaps would have stopped a stranger. (1) Fork findings §7-13
and §15 named no script; §15 (the 2014 cliff) was an inline calculation with
no script at all. (2) §6 and §17 cited scripts that live in this repo without
saying so. (3) The Cefas download is a manual, login-gated portal export and
the notes did not say what was requested. (4) `environment.yml` had never been
built and did not describe the environment that produced the results: it
pinned Python 3.11, pandas 3.0 and scikit-learn 1.8, while every run used
Python 3.13, pandas 2.3.3 and scikit-learn 1.7.2, and the released model
file unpickles with version warnings under 1.8.

**Fixes.** A Reproducibility map (section, script, inputs, output) now heads
the fork findings note; `src/models/experiments/bloom_rate_by_period.py`
regenerates the §15 table exactly; cross-repo references are labelled; §19
records the exact Cefas export request; `environment.yml` is re-pinned to
the real versions with torch/xgboost/shap moved to an optional block, and a
clean `conda env create` was verified to build and run inference, a model
fit and a warning-free load of the released model. The "hab env is broken"
note described one damaged local env, not the recipe.

**Not covered.** This repo's older LIS chapter was not re-audited beyond
confirming its evidence map; this repo's own `environment.yml` still lists
the deep-learning extras unpinned to the base env.

## Phase 8 - Does the skill hold prospectively? (built 2026-09-05; not started)

**Question.** Do forecasts issued before the outcome is known show the same
onset lift as the retrospective tests?

**Method (pre-registered, fork notes/PROSPECTIVE_PROTOCOL.md v1.0, amended 1.1 and 1.2 on 2026-09-06 before any issuance).** Frozen
model (sha 5c0f7a17), threshold 0.50, 20 live sonde stations in four groups
(LIS buoys WLIS/EXRX via UConn ERDDAP; two Kachemak Bay NERRS; six Maryland
Eyes on the Bay; ten IOOS ERDDAP sites chosen by a written rule), each
station's own p75 frozen from its history. Weekly issuance appended to a
tracked ledger; outcomes scored 9+ days later; station-week clustered
bootstrap; nothing reported below n >= 30 rows and 5 positives. Expected
bands: LIS buoys 1.1-2.5x (revised 2026-09-06 from a retrospective zero-shot
run of the frozen model on WLIS/EXRX: EXRX lift 1.9-2.5, AUC 0.81-0.84; WLIS
1.1-1.5, AUC 0.63, its fluorometer gain drifts 7x; fork findings 25.1),
NERRS/Chesapeake 1.3-2.0x, ERDDAP 1.5-2.5x. This is also the first time the
exported Narragansett model was applied to any LIS data; section 12 had only
retrained the recipe. Narragansett cannot be included: RIDEM has no live feed.

**Pre-start health check (2026-09-06).** 11 of 20 stations current. Dead at
source: both Kachemak NERRS sondes (no chlorophyll channel in 2026) and Indian
River Lagoon Banana River (sonde out since July). Caught before issuance:
Scripps pier's catalogued chlorophyll channel had read a constant zero flagged
QARTOD 4 since April; amendment 1.1 switches it to the pier's live ECO channel
(fresh site, p75 1.33 on 21 months, site threshold withdrawn), drops readings
flagged 4/9 at all ERDDAP sites, and documents the NERRS NaN-flag rule.
Amendment 1.2 revises the LIS-buoy expectation band (above). Dry run under
1.1: 10 ok, 3 stale, 4 warm-up, 3 feed_down.

**Positioning (notes/BENCHMARKS.md, 2026-09-06).** Eight operational HAB
products tabulated with sources: every one forecasts a species or toxin for
one region with a locally trained model, none states a base rate, one (Gulf
HAB-OFS) tests against chance. This work forecasts chlorophyll onset at any
sonde with no retraining and always shows base rate and a trivial baseline.
Framing stays "different question, stricter evaluation", never "better".

**Status.** Code built, protocol frozen at 1.2, dry-run verified; no forecast
issued. Formal start after the ISEF Form 1A adult-sponsor signature. Results
will be added here.

### Decision value (2026-09-06)

**Question.** What is the forecast worth in the unit a monitoring manager
budgets in: station-visits per confirmed bloom, under a fixed monthly budget?

**Method (`src/models/decision_value.py`).** Per bay, per calendar month of
the out-of-sample period, per budget V in {4, 8, 12} station-visits a month,
five ways of choosing which station-days to visit: calendar (even spacing,
fixed station rotation), random-uniform (= always-alert / base rate, 200
seeds), climatology (station x month bloom rate from training years only),
alert-directed top-V by out-of-sample probability within the month, and a
causal alert variant that spends budget day by day on rows above the shipped
t* (LIS 0.35, Narragansett 0.50; unspent budget stays unspent). A visit
confirms a bloom if the station-day's label is 1. Totals over months; 95 %
CI by resampling months (n = 2000, seed 42). Inputs: LIS = the locked
walk-forward frame (LR fit <= 2019, test 2023-25, 956 station-days, 48
blooms, 28 months); Narragansett = pooled rolling-origin out-of-fold GB
tier-A probabilities, onset rows only (chl <= 10), 2015-23 (15,118
station-days, 3,964 blooms, 108 months). Sanity check reproduced exactly:
at the full budget the alert precision equals the published lift x base rate
(LIS 0.132 = 2.63 x 0.050; Narragansett 2023 single split 0.696 = 2.00 x
0.347).

**Results at V = 8 (data/decision_value.csv, figures/model/fig_decision_value.png).**

| Strategy | LIS visits/bloom [95% CI] | LIS share caught | Narragansett visits/bloom [95% CI] | Narragansett share caught |
|---|---|---|---|---|
| Calendar (fixed rotation) | 15.4 [8.4, 44.0] | 0.29 | 3.81 [3.36, 4.41] | 0.057 |
| Random / always-alert | 18.7 [10.0, 51.9] | 0.24 | 3.51 [3.13, 4.00] | 0.062 |
| Climatology | 9.3 [5.3, 24.4] | 0.48 | 1.76 [1.58, 2.01] | 0.124 |
| Alert-directed (top-V per month) | 8.3 [4.9, 21.6] | 0.54 | 1.45 [1.34, 1.58] | 0.151 |
| Alert-directed (causal, t*) | 6.9 [3.5, 38.6] | 0.31 | 1.60 [1.45, 1.78] | 0.113 |

- LIS: With 8 station-visits a month, calendar sampling confirms 4.7 blooms
  per season (15.4 visits per bloom [8.4, 44.0]); alert-directed sampling
  confirms 8.7 (8.3 visits per bloom [4.9, 21.6]). Season = test year (3
  years, 2025 partial).
- Narragansett: With 8 station-visits a month, calendar sampling confirms
  25.2 blooms per season (3.8 visits per bloom [3.4, 4.4]); alert-directed
  sampling confirms 66.3 (1.4 visits per bloom [1.3, 1.6]). Season = test
  year (9 years).

**Conclusion.** The alert roughly halves the cost of a confirmed bloom in
LIS (1.9x, wide CI: 48 blooms) and cuts it 2.6x in Narragansett; the ordering
is the same at V = 4 and 12. Two caveats the lift numbers hid: (i) in LIS the
free climatology forecast gets most of the way there (9.3 visits per bloom
vs 8.3 for the alert; CIs overlap), so the model's marginal value over "use
the season" is small in the bloom-rare Sound and clear only in Narragansett
(1.76 vs 1.45, CIs disjoint); (ii) the causal t* variant spends only about
half its LIS budget (104 of 215 visits) because alerts are sparse, which
makes its visits-per-bloom look best while it catches fewer blooms (0.31 vs
0.54 of the season's). The earlier "2.5-3x better than the calendar" claim
is now replaced by these scripted numbers.

## Phase 9 - Would a neural network do better? (2026-09-10)

**Question.** The LIS chapter chose logistic regression because every neural and
tree alternative lost on 11k station-days and 74 test blooms. Narragansett has
4.5M raw 15-minute sonde rows, 42k labelled station-days and 380 bloom events,
and §11 showed skill falling when cadence is thinned below daily. Does (a) a
sequence model on the raw 15-minute record beat the daily-feature GB, and (b) a
pooled multi-site network with a learned site embedding close the
reverse-transfer gap (§20: pooled GB blind on Narragansett AUC 0.76 / lift 1.64
vs local 0.839 / 2.00)?

**Method (both pre-registered in fork findings §26-27 before any run; env
`hab-nn` = base pins + CPU torch, `environment-nn.yml`; `src/nn/`).** (a) A 2x2
on identical rows: input (23 daily tier-A features vs a 7-day window of 672
15-minute steps of chl, temperature, salinity, DO with missingness masks) x
model (GB vs neural), plus a hybrid; train <= 2020, val 2021-22, test 2023 onset
rows (1,697 after a >= 50 % window-coverage rule; base 0.347; 13 station-year
clusters); 5 seeds per network, 5-seed mean-probability ensemble as the primary
object; *paired* station-year clustered bootstrap (same resamples for every
model, verified to reproduce the fork's marginal `boot_ci` to 4 dp). GO if
paired dAUC(CNN - GB) CI excludes 0 and point >= +0.02. (b) The §20 pooled rows
(six foreign systems, 144k station-days, Narragansett never in training), MLP
with a 4-d site embedding and an UNK token used for the unseen bay, early
stopping on a 15 % foreign holdout, Narragansett 2021-22 for the threshold only.
GO if AUC >= 0.80 and paired dLift vs pooled GB CI excludes 0 and lift >= 1.82.

**Result (a): NO, and reliably so.** GB-daily 0.839, MLP-daily 0.829, CNN-15min
0.822, Hybrid 0.827 on the same 1,697 rows; paired dAUC(CNN - GB) -0.017
[-0.027, -0.002], 0 of 5 CNN seeds above GB, all four cells at lift 1.83-1.85
with overlapping CIs. The architecture control (MLP ~ GB) says model class is
not the lever; the hybrid (~ MLP) says the 15-minute structure adds nothing on
top of the daily aggregates. The daily-mean contract is the right resolution;
the 15-minute record's value is in building dense daily rows (§11-13), not in
feeding a sequence model. Fig 12.

**Result (b):** NO-GO on every bar, and in the wrong direction. Pooled GB
(re-run) 0.762 / lift 1.57; pooled MLP without embedding 0.719; with the UNK site
embedding 0.700 / lift 1.36, paired dLift vs pooled GB -0.21 [-0.45, -0.05]; mean-of-sites
embedding 0.723. The networks fit the *foreign* holdout as well as the GB (AUC
0.84-0.85) and transfer worse, so the §20 gap is not site identity that an
embedding can absorb; it is the weak-event problem named there (foreign "blooms"
are 75th-percentile wiggles), and a more flexible model learns those wiggles
without learning anything that carries to a strong-bloom bay. Fig 13.

**The ceiling as geometry (2026-09-11, fork findings §28; `src/models/lr_geometry.py`,
`figures/model/fig_lr_geometry.png`).** Because LR matches every other model, the decision
surface is close to a plane; projecting test-period onset rows onto the LR
log-odds axis draws the ceiling. Reading rule fixed first: if the class overlap
(OVL, integral of the smaller of the two class densities) differs by < 0.10
between bays while the bloom share differs ~7x, the precision gap is rarity.
Result: OVL 0.44 in LIS vs 0.52 in Narragansett (LIS separates *better*, AUC
0.855 vs 0.810), bloom share 0.036 vs 0.347, precision at t* 0.11 vs 0.64.
About three quarters of blooms in both bays sit inside the no-bloom central
band, which is why every model family lands at the same AUC. The first
number on the figure is the one to put beside the precision-vs-base-rate
result on the board.

**What this settles.** Across both bays and four model families (LR, GB, MLP,
1-D CNN) plus tree ensembles, the ranking skill of the precursor signature is
~0.82-0.84 AUC on onset rows and does not move with model class, input
resolution or training-set size. Rarity, not modelling, sets alert precision
(Phase 3). No further architecture work is planned; any new one needs its own
pre-registered section with the prior that it must overcome a reliably
negative ~0.02 rather than a null.

## Phase 10 - Does the LIS model hold on a second agency's record of the same water? (pre-registered 2026-09-14, before any run)

**Question.** The LIS model has only ever been scored on CT DEEP's own
cruises. The Interstate Environmental Commission (IEC) samples the western
Narrows with its own boat, crew and lab: 22 stations, weekly late June to
mid-September and monthly the rest of the year since 2018, lab chlorophyll a,
DO, temperature, salinity (EPA Water Quality Portal, org 31ISC2RS_WQX, records
to 2025-12-09; raw pull `data/iec_wqp_raw.csv`). Does the frozen LIS model
beat always-alert on IEC station-days with no retraining?

**Why this is a real test.** Same instrument class as training (bottle
chlorophyll from boat visits, so no sonde rescaling), but a different agency,
lab method (Standard Methods 10200 H and EPA 445.0 vs DEEP's), a bloom rate
about ten times LIS's (41% of IEC samples since 2018 exceed 10 ug/L), and
winter coverage DEEP never had. IEC stations A4, B3, C1 and C2 sit within
~1 km of DEEP stations of the same names, which allows a same-week
cross-lab check.

**Hypotheses.** H10a: onset-only lift of the frozen LIS model on IEC
2018-2025 has a station-year bootstrap CI entirely above 1.0. H10b: AUC on
the same rows is within 0.70-0.85. H10c: same-week DEEP vs IEC chlorophyll at
the four paired stations agree within a factor of two (median ratio in
0.5-2.0), so the 10 ug/L label means the same thing in both records.

**Method (fixed before running).** `src/transfer/iec_zero_shot.py`.
- Model: locked spec from `src/models/locked_pipeline.py` fit on LIS rows
  to 2019-12-31 with the 21-day, >10 ug/L label; scaler and imputation
  medians from LIS training only. IEC data never touches the fit.
- IEC rows: Sound stations only (Byram River sites BR1-BR10 dropped);
  surface = shallowest depth <= 1.5 m per station-date parsed from the
  activity ID; one row per station-date; 2018-01-01 to 2025-12-09 primary
  (year-round period); 1991-2017 summer-only rows reported as secondary.
- Features: the 35 locked features built by the LIS recipe (visit-based
  lags and rolling means, station-month climatology from the IEC record,
  three-nearest-station neighbour mean on the same survey date, monthly
  tidal anomalies by date, ERA5 gust by date). Nutrient lags and
  percent_saturation are unavailable for 2018+ and take the LIS training
  median, as half of LIS rows already do.
- Label: any chlorophyll > 10 ug/L within 21 days after the visit at the
  same station; right-censored windows excluded (locked rule).
- Scoring: onset rows (today <= 10 ug/L). Two operating points: the LIS
  global threshold 0.60, and a threshold chosen on IEC 2018-2019 rows for
  POD >= 0.6 then applied to 2020-2025. Metrics: precision, POD, lift =
  precision / base rate, AUC; 2000-draw station-year clustered bootstrap
  (seed 42). Baselines: always-alert, station-month climatology, chl > c
  rule with c chosen on 2018-2019. Secondary label: own-station p75.
- Cross-lab check: DEEP and IEC chlorophyll at A4/B3/C1/C2 paired within
  +/-3 days, 2018-2025; report n, median ratio, Spearman r.

**Expected bands (written before the run).** Base rate on onset rows
0.30-0.55, so the ceiling on lift is about 2-3. Expect lift 1.2-1.8, AUC
0.70-0.85, precision 0.45-0.70. A lift CI including 1.0 rejects H10a. If
H10c fails (ratio outside 0.5-2.0) the p75 label becomes primary and the
10 ug/L result is reported as method-confounded.

**What it is not.** Not a prospective test (IEC posts with a lag of
months); not a refit (a fourth model would add nothing to the claim). It
is the outside-agency confirmation (workstream C1) using data already
public.

**Result (run 2026-09-14, same day, `src/transfer/iec_zero_shot.py`;
`data/iec_zero_shot_results.csv`, `figures/model/fig_iec_zero_shot.png`).**
5,204 IEC station-days, 34 stations, 1991-2025. Primary rows: 949 onset
station-days 2020-2025, base rate 0.13 (below the 0.30-0.55 band: the
monthly winter cadence leaves most 21-day windows with one or no visit, so
onset-row positives are rarer than the 41% sample share suggested).

| Model (2020-2025 onset rows, h21, >10 ug/L) | Prec | POD | Lift [95% CI] | AUC [CI] |
|---|---|---|---|---|
| LIS frozen, t=0.60 (LIS global threshold) | 0.24 | 0.62 | **1.84 [1.59, 2.11]** | 0.73 [0.68, 0.78] |
| LIS frozen, t=0.82 (chosen on IEC 2018-19 for POD>=0.6) | 0.34 | 0.44 | 2.53 [2.08, 3.00] | same |
| Station-month climatology (2018-19) | 0.20 | 0.80 | 1.50 [1.37, 1.65] | 0.73 [0.68, 0.78] |
| chl > 3 rule (2018-19) | 0.17 | 0.90 | 1.26 [1.17, 1.35] | 0.61 |
| Always-alert | 0.13 | 1.00 | 1.00 | 0.50 |

- **H10a holds**: lift CI entirely above 1.0 at both thresholds; lift 1.84 is
  at the top of the pre-registered 1.2-1.8 band. Precision 0.24 is below
  the 0.45-0.70 band only because the base rate came in at 0.13, not 0.4.
- **H10b holds**: AUC 0.73 [0.68, 0.78], inside 0.70-0.85. But
  station-month climatology reaches the same AUC (0.73); the model's edge
  over climatology is in lift at a fixed operating point (1.84 vs 1.50, CIs
  touching; 2.53 vs 1.50 at t*), not in ranking. Same pattern as the
  Narragansett trivial-rule comparison (fork findings 8): the model wins,
  modestly.
- Secondary: own-station p75 label lift 1.73 [1.52, 1.94], AUC 0.72;
  1991-2017 summer-only rows lift 1.20 [1.15, 1.25], AUC 0.71 (weekly
  summer cadence, higher base rate 0.27, so less headroom). All rows
  2020-2025 (not onset-only) AUC 0.79 [0.76, 0.81]. 13 stations have >=30
  onset rows; every per-station lift point estimate is above 1 (1.4-3.2),
  five with CI above 1.
- **H10c holds on the ratio, weakly on agreement**: 60 same-station pairs
  within +/-3 days 2018-2025, median IEC/DEEP ratio 1.25 [IQR 0.75-1.95],
  Spearman r = 0.38, bloom/no-bloom agreement 0.68. Across all 243 pairs
  since 1991, r = 0.07. Two labs sampling the same station in the same
  week agree on the 10 ug/L label about two times in three. The label is
  noisy at the visit level; the model's skill survives that noise.

**The 2014 step, second witness (unplanned, run after the above).** Summer
(Jun-Sep) share of samples > 10 ug/L at the four paired stations:

| Network, paired A4/B3/C1/C2 | 2005-2013 | 2014-2025 |
|---|---|---|
| CT DEEP | 0.50 (n=271) | **0.07** (n=344) |
| IEC | 0.66 (n=107) | **0.47** (n=136) |

DEEP's paired-station share is 0.00 in each of 2014-2017; IEC's is 0.55,
0.50, 1.00, 0.25 in the same years, at the same stations. All-station
figures: DEEP 0.44 -> 0.04, IEC 0.61 -> 0.54. An independent agency's lab
saw no cliff in the same water. With the MODIS null (Phase 3), the 2014
step now has two witnesses against it being ecology. This is the
strongest evidence yet that the LIS label rarity after 2014 is a property
of the DEEP chlorophyll record.

**Conclusion of Phase 10.** The LIS precursor signature is a property of
the western Sound, not of DEEP's dataset: it transfers to a second
agency's record with no retraining (lift 1.84 [1.59, 2.11]). Its margin
over climatology is real but modest. And the same record shows the 2014
cliff is not in the water.


## Phase 11 - Can the forecast trigger a mitigation that leaves nothing on the bottom? (designed 2026-09-15; bench work not started)

**Question.** Aeration cannot prevent a bloom (notes/AERATION_RESEARCH.md); the
only in-water mitigation with an operational record is modified-clay
flocculation, which sinks the floc onto the bed (notes/CLAY_FLOCCULATION_RESEARCH.md).
No study has combined clay flocculation with retrieval of the floc in seawater,
and none has dosed on a forecast (notes/CLAY_RETRIEVAL_RESEARCH.md s9). Does a
magnetite-kaolin-PAC clay, dosed when a test ledger row alerts (bench: ledger-triggered,
controller-timed, student-mixed), remove a
Long Island Sound diatom at pre-bloom density and come back out on a magnet?

**How the design was reached.** A builder agent drafted the device; three
independent reviewers critiqued v1, v2 and v3 in turn (notes/device_reviews/);
a scientist verifier then graded every component WORKS / PLAUSIBLE /
UNSUPPORTED (notes/DEVICE_VERIFICATION.md). Frozen design: notes/DEVICE_PROTOTYPE.md
(v7-final; a second loop of three reviewers and a freeze audit,
notes/device_reviews/review4-6, took v4 to v7; frozen Fri Nov 6, 2026, or
Nov 13 if the culture arrives after Oct 8). Decisions that survived review: no flotation (the one brackish DAF trial
fell to 21% chlorophyll removal at 19-20 ppt); a physical blend of magnetite
pigment, EPK kaolin and PAC powder rather than co-precipitated magnetic clay
(same material once PAC bridges it in seawater, no hot iron chemistry for a
school lab); capture by settling first, then a floor raster of square-tube
NdFeB stacks with release after every pass; a minimum viable January program
with recovery fraction as the headline number and the two-density dose study
deferred to summer 2027. The field concept is documented but marked "concept,
not performed"; the verifier rates it UNSUPPORTED (tidal timing inconsistent,
bed shear 0.06-0.09 Pa resuspends fresh PAC floc, natural magnetite in LIS
sediment confounds a bed survey, permits are agency-led).

**Pre-registered hypotheses (bench, MVP; bands written before any run).**
- **H11a (removal).** Magnetic PAC-kaolin at 0.2 g/L (product basis; stock route S or D
  per the Oct 30 amendment) removes *Skeletonema marinoi* (CCMP1332, Milford CT isolate) at
  1e4 cells/mL by 70-95% at 5 h (control-normalised Sedgewick-Rafter counts,
  n = 3 batches), and within +/-15 points of plain PAC-kaolin at the same dose.
  Pass: mean RE >= 70% with the n = 3 CI lower bound > 50% and
  |magnetic - plain| <= 15 points. Mean >= 70% with a lower bound of 40-50%
  reads "consistent, underpowered", not failed (verifier risk 3); the
  interval is a t-interval on three batch REs (t = 4.30), and "consistent,
  underpowered" is the pre-registered likely reading. The stock route (S or
  D) is logged as a dated amendment on Fri Oct 30 from the six pilot counts,
  before batch 1; decision rule: a route that wins by > 15 RE points (mean of
  two) becomes the recipe, a tie within 15 points keeps route S, route P
  enters the pilot only if its week-1 floc photo beats S and D. Below 50%:
  rerun at 0.6 g/L and report both.
- **H11b (recovery).** The settle-raster-column sequence recovers 75-95% of
  dosed magnetite-equivalent by pull test on homogenised pad aliquots and >= 70% of total dry product in the winning route's
  blank, 60-90% / 50-85% with culture, and <= 10% of plain PAC-kaolin
  (one plain tank blank, n = 1, reported as a description with its ~2-3%
  solids floor). Pass: mean magnetite-equivalent >= 70% over
  n = 3 tank runs, each >= 60%; total >= 50%; plain <= 10%. A blank below
  70/80 is a design failure (gate), not a hypothesis failure.
- **H11c (dose-density), MVP version.** RE at 1e4 cells/mL rises
  monotonically by ordered means over 0.05, 0.1, 0.2 g/L (three means with
  t-intervals); D90 by log-linear interpolation only when bracketed by two
  adjacent means, otherwise reported as "> 0.2 g/L" or "< 0.05 g/L". Pass:
  ordered means non-decreasing and, when bracketed, D90 in 0.05-0.2 g/L; an
  unbracketed D90 reads "not testable". Full version
  (summer 2027): D90(1e5)/D90(1e4) in 1.5-4x, bootstrap CI lower bound > 1.0.

**Two edits the verifier requires before the build (adopted).** (1) Week-1
clay-only trial of routes S, D and P (floc photo, detachment test): the two
best sources on PAC-clay in seawater (Yu et al. 2016; EPA/WHOI ECOHAB report)
show that ageing and storing the stock in seawater costs floc size and dose;
culture pilot on the first Tue-Thu after carboy B reaches 1e5 cells/mL
(target Wed Oct 28) with the routes that passed the Oct 23 recovery gate,
n = 2, six jars in two blocked rig rounds; decision Fri Oct 30 by the rule in
H11a. (2) Tank runs take DO spot reads at T30 and T111 (protocol
control), four 750 nm floor samples in the long-wall margin, T30 and T51
counts for a within-tank resuspension index (+/-20%), and every recovery miss
is attributed by tube rinse, floor rinse and a 5 L supernatant pull test with
its 0.5% detection floor, so raster resuspension is a measured quantity.

**What is not claimed.** Not bloom prevention (a p75 exceedance is a
top-quartile day, not a harmful bloom, and pre-emption is only coherent in an
enclosed volume); not nutrient removal (one 600 m3 treatment would export
~0.1 kg N while adding ~3 kg Al and ~32 kg Fe); not "no habitat impact"
(dissolved Al from PAC is likely above the 24 ug/L marine guideline for hours
regardless of retrieval, and the documented clay harm to clams is
resuspension, which a raster causes); not field-ready. Board sentences and
the reject list are in DEVICE_PROTOTYPE.md s9 with the verifier's two
qualifications (split jar removal from the tank trigger; "no HAB clay study",
not "no study"), and reviewer 5's three ("ledger-triggered (test row)",
"magnetite-equivalent by pull test", "were not tested").

**Gates.** Forms 1/1A/1B/3 signed by Sep 25; week-1 chemistry by Oct 9;
route blanks S (Oct 14) and D (Oct 15) and a plain blank (Oct 20), each route
passing or failing on its own blank Oct 23, retry Oct 30 on S with a rebuilt
8-tube frame; culture >= 5e5 cells/mL in 20 L by Nov 6; freeze Nov 6 (Nov 13
if the culture arrives after Oct 8); counting checkpoint Nov 20; controller
gate Dec 4 (pump and paddle from a test row, student mixing); three tank runs
by Dec 15. Fallbacks and what the board shows at each
failure: DEVICE_PROTOTYPE.md s11.

**Addendum 2026-09-16.** Capture before settling (pumping the vessel through a
magnetic trap during the slow mix) is the mechanism that separates magnetic
clay from plain clay in tidal water; it is deferred to summer 2027 as a
pre-registered comparison against the January settle-and-raster result
(DEVICE_PROTOTYPE.md s12a). Not in the January build.

**Predicted before measurement (2026-09-16; notes/DEVICE_SIMULATION.md).**
Magpylib field model reproduces the reviewers' hand numbers (single block 0.32 T
at 3.2 mm, stack repulsion 116 N) and shows the six-stack array gives 0.22 T at
the capture surface. A Smoluchowski floc model says floc size at 15 min depends
almost entirely on collision efficiency (D50 2-22 um at low efficiency, ~140 um
at full charge neutralisation or with a pre-aggregated stock). A Monte-Carlo
raster model predicts magnetite-equivalent floor-raster recovery of about
94-96% if flocculation is good and 54-72% if poor, insensitive to rake speed
(0.5-2 cm/s), skid height (0-6 mm) and Ms (60-80); the no-magnetite control
recovers 0%. These are upper bounds: pad stranding, resuspension and floc
stripping are not modelled. H11b bands unchanged. The model also shows the
8-tube 30 mm contingency frame does not fit 1-1/4 in tubes on a 250 mm floor.

**Amendment A1, 2026-09-16 (before any bench work; DEVICE_PROTOTYPE.md A1).**
Settings changed to the simulation optimum: magnetite 20% of the dry blend
(was 37.5%); slow mix G ~60 for 10 min and settle 10 min (were G ~30, 15 and
15); 5 magnet stacks (was 6); 2 floor passes with the frame against each long
wall (was 3 at 11/41/11 mm) at 2 cm/s (was 1) and one column cycle; the
recovery-gate contingency is a diagnosis (column count, floc photo, tube
rinse) instead of an 8-tube frame, which does not fit the floor. Run clock
becomes T1-T11 paddle, T11-T21 settle, T21-T33 raster and column, resuspension
index T33/T20. H11c's MVP dose screen adds 0.4 g/L (12 jars). H11a, H11b and
H11c bands do not move. Predicted recovery under A1: ~95%
magnetite-equivalent, upper bound.

**Analysis frozen before the data exists (2026-09-18/19).** The whole of the
Phase 11 analysis is now code, written and verified months before the first
measurement: `src/lab/lab_schema.py` (the s9 row contract and a validator),
`src/lab/synth_lab_data.py` (a synthetic season generated under a known planted
truth) and `src/lab/analyze_lab.py` (control-corrected removal, the t-interval at
t = 4.30, H11a including the "consistent, underpowered" reading, recovery and the
H11b three-part test, the magnetite mass balance with the s7 8 mg / 20 mg floors,
the resuspension index, H11c with D90 interpolated only when bracketed, and
counter agreement by MARD and Lin's concordance). No band was touched.

Verified on four synthetic seasons whose truth was planted in advance, so the
code's answers can be scored rather than trusted: with a planted removal of 92.0%
and recovery of 88.0% it returned 92.1% and 91.9%; the `underpowered` scenario
(seeds 99 and 101) returned "consistent, underpowered"; the `fail` scenario
returned the pre-registered rerun at 0.6 g/L; the `unbracketed` scenario refused
to report a D90 and printed "not testable". Six deliberately corrupted rows each
drew a readable complaint from the validator and nothing raised. Figure:
`figures/lab/fig_lab_results.png`. What this buys is narrow and worth stating
plainly: in December the numbers go into a pipeline fixed before anyone knew what
they would be, so no choice in the analysis can be made to flatter the result.

**Result.** _pending_

### Session log, 2026-09-18/19 (desk work, no lab access)

UConn replied: J. O'Donnell is interested in the work and offered a slot to
present to his group once he is back from a conference; availability was sent the
same day. A 15-slide talk and a spoken script were built for it
(`notes/TALK_UCONN.md`), with two constraints carried from the thread: results
stop at 2025, and nothing is claimed about 2026 observations until his student
publishes.

Two errors in the record were found and fixed while building it. First, the
research plan that attaches to ISEF Form 1A still claimed "no hazardous
materials" and "no fieldwork", which stopped being true when the bench
workstream was added; sections B, C, D, E, F and G were rewritten so a sponsor
asked to sign Form 3 reads an accurate hazard list
(`notes/ISEF_RESEARCH_PLAN.md`). Second, `notes/COMPETITION_CHECKLIST.md` said
Form 3 was "not needed - no hazards" and dated the forms to Oct 5; both are
corrected, and the Sep 25 hard stop is now a row of its own. Also written:
`notes/SPONSOR_ASK.md` (the sponsor is still unnamed and is the critical path)
and `notes/ORDER_LIST.md`.

One inconsistency is recorded and not resolved: the repository carries two
operating points for the same model, a 28-day label at threshold 0.60 with
precision 0.500, and a 21-day label at t* = 0.35 with precision 0.125 and POD
0.875. Both are correct for their own label and neither file mentions the other.
The talk uses the first and states the second out loud. Which one is the headline
needs deciding before February.

## Conclusion (current)

Blooms can be forecast; the model's ranking skill is genuine in both bays.
Alert precision is set by bloom rarity — not model class, features, training
data volume, or sampling frequency — and the LIS bloom *label* became rare
in 2014. Whether that is ecology or a change in the lab chlorophyll record is
unresolved: MODIS satellite chlorophyll over the same stations shows no 2014
step (ratio 1.08 [1.01, 1.16]) while the lab record falls to 0.13 [0.10,
0.15], and lab–satellite agreement drops to zero from 2014, so the evidence
currently points to the record, not the Sound (Phase 3 cross-check; CT DEEP
asked 2026-09-05; confirmed by the IEC record in Phase 10: an independent lab at
the same four stations shows 0.66 -> 0.47, not 0.50 -> 0.07). In a bloom-rare system the forecast's value
is triage (at 8 station-visits a month one confirmed bloom costs 15.4 calendar
visits vs 8.3 alert-directed in LIS, 3.8 vs 1.4 in Narragansett;
src/models/decision_value.py), and
continuous sensors would roughly triple that.

## Variables that turned out not to matter (a finding in itself)

Model class (LR ≈ GB in LIS; GB slightly ahead in Narragansett; a 15-minute
sequence CNN and a tabular MLP both at or slightly below GB, Phase 9), input
resolution finer than daily (Phase 9), extra
features (13 LIS attempts; stratification, pH, diel DO, chl acceleration in
Narragansett), more training data (14k → 34k station-days: no change),
temperature in LIS.

## Limitations

Sonde fluorescence reads ~1.3–1.6× above lab chlorophyll (n=734 pairs; lab 10
≈ sonde 13–16); LIS buoy tests rest on two buoys (§12: 78 positives; zero-shot
§25.1: WLIS transfers weakly, AUC 0.63, with a fluorometer gain that drifts 7×);
the 2014 step is now more likely a lab-record change than ecology and awaits
DEEP/UConn's answer (email drafted, to be sent 2026-09-08); the LIS decision-value
numbers rest on 48 blooms and carry wide CIs; nothing has yet been tested
prospectively; all findings are correlational — low DO marks bloom-prone water,
it does not cause blooms.

## Where the evidence lives

Parent repo: notes/LIS_FINDINGS_ARCHIVE.md Findings (the README before 2026-12-10), notes/KEY_NUMBERS.md, notes/BENCHMARKS.md (incl.
operational-products table), src/models/decision_value.py + figures/model/fig_decision_value.png,
src/models/lr_geometry.py + figures/model/fig_lr_geometry.png + data/lr_geometry_*.csv (Phase 9 geometry),
src/models/experiments/cliff_satellite_check.py + figures/model/fig_cliff_satellite.png,
notes/ISEF_RESEARCH_PLAN.md, notes/COMPETITION_CHECKLIST.md.
Fork (../hab-bloom-predictor-narragansett): notes/NARRAGANSETT_FINDINGS.md
§1–28, figures/narragansett/nar_fig1–14, predict_anywhere.py + release/, data/registry/, src/nn/ + environment-nn.yml (Phase 9),
notes/PROSPECTIVE_PROTOCOL.md + src/deploy/prospective_*.py + data/prospective/ (ledger, tracked). Every number has a script under src/;
the **Reproducibility map** at the top of the fork's findings note lists, per section, the script, inputs and
output (added 2026-09-05 after an audit found §7–13 and §15 named none; §15 was an inline calculation and now has
`src/models/experiments/bloom_rate_by_period.py`, which reproduces the 2014-cliff table exactly). Cross-repo
dependencies: fork §12 and §17 read this repo's `src/models/experiments/{lis_buoy_recipe,prob_before_onset_lis}.py`
outputs; fork §15 reads this repo's `data/hab_features_tidal.csv`. Cefas is the one manual download.

**Downstream results on the rebuilt label (2026-09-23; `notes/LABEL_REBUILD_PREREG.md`
§14).**
- **21-day operating point** (t*=0.35): precision 0.117, POD 0.744, lift 2.59, against
  0.132, 0.917 and 2.63 on the old label. Still clearly better than always-alert. Against
  climatology it was not tested fairly: climatology's own threshold degenerated to t=0.
- **Decision value** (8 visits/month): 17.8 → 9.7 visits per confirmed bloom, against
  15.4 → 8.3.
- **Per-station:** no western station clears P>0.5 with R>0.4. The C1 precision of 1.000
  no longer holds.
- **IEC transfer:** lift 1.57 [1.41, 1.75], against 1.84; AUC 0.707, against 0.732.
  Better than chance, level with climatology.
- **Rarity/overlap flips.** The Sound's OVL is now 0.620 against Narragansett's 0.516
  (it was 0.445). Lower precision in the Sound is rarity **and** weaker separation, so
  "not skill" is withdrawn.

*Overall:* the Sound model is a modest forecaster. Its ranking survives (AUC about 0.80)
and it roughly halves the visits per bloom. Its alerts are right about one time in three
at 0.60, and it does not beat a calendar climatology on another agency's data. That is
what the evidence supports. Narragansett and the 74-site transfer are unaffected.

**Migration completed (2026-09-23, later).** S1 is now the default input for every locked
script. `HAB_FEATURES_CSV=data/hab_features_tidal.csv` reproduces the sensor label, and the old
outputs are archived in `data/archive_sensor_label/`. Gate: the default run gives 0.8036, the
env-var run 0.8150.

Re-runs on S1:
- Pooled 21-day rolling CV: AUC 0.772 (was 0.852).
- Frozen t*=0.35: POD 0.791, precision 0.114. The pre-registered POD ≥ 0.8 rule now selects
  t*=0.20. **Open decision for the user**; deploy keeps 0.35.
- Basin search: validation lift 2.05× at the 70.5th percentile of the null. Still noise, conclusion
  unchanged.
- Point of no return: analogue risk peak 0.42. Still no point of no return.
- The fork's matched-rarity tests are unchanged on the Narragansett side. At 5% rarity precision is
  0.09-0.14, and the Sound's 0.117 sits inside.
- IEC's chlorophyll method switched from 10200H to EPA 445.0 in 2017-18, before the 2020-25
  transfer window, so no re-score was needed.
- Live-season rule written down (prereg §15): lab label, sensor inputs, prospective buoy scoring
  unchanged, and a secondary lab cross-check.

All documents in both repos now take current LIS numbers from `notes/S1_NUMBERS_SHEET.md`. History
files keep their old numbers under a dated pointer.

**Mitigation pivot and Layer 1 (2026-09-24).** The counselor rejected clay flocculation: it changes
the environment and can't be retrieved in open water. The literature review in
`notes/HAB_MITIGATION_LITERATURE.md` has 245 agent-read entries and a 3,352-paper citation
snowball. From it, the forecast-triggered process is specified for five low-impact methods in
`notes/mitigation/` (a shared on/off control loop, rules fixed before any run); bubbles and
seaweed are the leads. Layer 1 (`src/models/control_loop_sim.py`) replayed the loop on untreated
history:
- **Narragansett, daily sensors:** the loop was ON at 79-81% of bloom starts (a median 3 days
  early). 24-29% of episodes were false alarms, at 13 (bubbles) to 19 (seaweed) treatment-days per
  bloom caught. Its ON days were better placed than random (39.7% vs 33.7% [33.1, 34.2] pre-bloom).
- **Long Island Sound, boat visits every ~17 days:** ON at 27-35% of bloom starts, with 91-93%
  false-alarm episodes, and no better than random (6.4% vs 5.5% [4.3, 6.7]).
- **Conclusion:** the loop needs a continuous sensor at the site. The off rule can't be judged
  on untreated water (79-90% of episodes hit the time cap). Details in
  `notes/mitigation/LAYER1_RESULTS.md`.

**Evidence reviews, scoreboard and full texts (2026-09-25/26).**
- **Evidence reviews:** each of the five loop methods now has 20-27 sourced papers in `notes/mitigation/evidence/`, and `notes/mitigation/EXECUTION_PLAN.md` sets out five short screens followed by two full loop runs.
- **Scoreboard:** 256 papers across 15 methods (`notes/mitigation/scores/`, built by `src/lit/build_scoreboard.py`). Separate agents rated each paper 1-5 on reproducibility, effectiveness, cost, time and environment. A method's score uses only papers that test it on algae; safety, mechanism, feeding and misfiled papers are listed but not counted.
  - Scorer agreement on 6 shared papers: 87% of scores within 1 point.
  - A Crossref check found 20 of 20 DOIs real.
- **Full texts:** 197 of 256 papers were read in full (open-access copies, plus paywalled papers through Columbia Libraries), merged by `src/lit/merge_fulltext.py` and re-scored.
- **Ranking:** unchanged at the top. Seaweed 3.55, peroxide 3.25 (equal weights); phosphorus inactivation is last at 1.63.
- **What the full texts corrected:**
  - Abstracts often overstated effects: some reported the share remaining as if it were the reduction, and some headline "%" figures came from highlights or single tanks.
  - Sung & Gobler 2026 (bubbles): 21-58% and 34-63% cuts at 300 mL/min into 500 mL (0.6 L/min per L). The bubble screen now copies that setup.
  - Seaweed stimulated the target alga at low dose in one study.
  - Curcumin's 99% kill fell to 47% when the trial was repeated.

**Layer 2 tank simulation (2026-09-26).** `src/sim/tank_model.py`, `loop_controller.py` and `method_mc.py` simulate full bench runs (arms A-D, n = 3; 2,000 Monte-Carlo draws per method). Every parameter comes from `src/sim/method_params.csv` with source paper ids, and a draw is kept only if it reproduces its calibration paper.
- **Checks:** the controller matches Layer 1's `run_loop` with 0 mismatches over 77,958 station-days; the integration matches `solve_ivp` within 0.06%.
- **Predicted peak cut and chance of a ≥ 50% cut:**
  - seaweed 2 g/L: 75%, 99%;
  - shellfish at 1 tank volume/day: 31%, 16% (94-95% at 2 volumes/day);
  - peroxide on small cells: 95%, 100%;
  - curcumin: 92%, 100%;
  - bubbles: 20%, 3% (they mostly delay the bloom).
- **Late treatment cut the peak 0-4% for every method.**
- **Decisions:**
  - full runs = seaweed and shellfish (stocked for 2 volumes/day);
  - peroxide target 1.6 → 0.8 mg/L (non-target harm 36% → 0%);
  - curcumin capped at 2.5 mg/L;
  - H1 split into H1a (≥ 50% cut) and H1b (beats late treatment), because "less treatment than late" can't pass. The simulation showed late treatment is short and useless.
- Details in `notes/mitigation/LAYER2_SIM_RESULTS.md`.

**Alerter hardware, stages 1-2 built (2026-09-26).** `hardware/alerter_uno/alerter_uno.ino` runs
the loop's ON/OFF rules on an Arduino Uno for one tank. It gets `day p chl` over USB and drives
LEDs, a passive buzzer and a relay (PN2222A + 1N4007 flyback diode on D10).
- **Check:** two test sequences give the same states as `src/sim/loop_controller.py`, and the bench build passed both, including the relay clicking.
- **Build plan:** 9 stages in `hardware/alerter_uno/README.md`: temperature, pH, a DIY fluorometer, hand kits, the laptop link, then a 2-week dry run before the Nov 10 warm-up.
- **Wiring pictures:** circuito.io, a Fritzing-art breadboard drawing, and a schematic.
- **Materials:** a per-experiment list is in `notes/mitigation/MATERIALS_LIST.md`.
- **Laptop link (2026-09-27):** `hardware/alerter_uno/alerter_link.py` sends each day's `p` and chl to the Uno and logs its decisions. On the real board it replayed all 3,287 Narragansett F7 days (10 episodes) with **0 mismatches** against `loop_controller.py`, including days with missing `p` or chl. `--today` restores the Uno's state after a USB reset.
- **New board (2026-09-30):** a replacement Elegoo Uno (COM5) passed Tests A, B and C (handover + H4 floor) line for line, and the relay clicked on D10 under the alerter sketch and `hardware/relay_click_test/`. Next: stage 3, the temperature probe.
- **On-device model (2026-10-01):** for a standalone, computer-free device, the fork's `src/deploy/export_c_model.py` writes the Narragansett v2 model (300 trees, 4,236 nodes) as C (`release/bloom_model.h`, ~38 KB of tables). On 5,000 station-days (1,657 with a missing input) the C version gives the same alert as Python on every day at t = 0.45 (max probability difference 9e-4, from float32 thresholds). Too big for the Uno's 32 KB flash; it fits an ESP32 (4 MB). Feature building (lags, rolling means, prior-years climatology, quantile rescaling) still has to be ported to the device.

**Significance checks on the LIS model (2026-09-28, exploratory, not pre-registered).** On the S1
test set (1,034 station-days, 65 positive rows = 38 independent episodes; predictions reproduce
exactly from `final_evaluation_threshold_sweep.py`):
- *(These checks used the pre-leak-fix predictions; the corrected re-run is in the "Leak fix" entry below.)*
- Better than chance: AUC 0.804, p < 0.0001 (Mann-Whitney; label permutation; circular shift within station over 2023-2025). Precision @0.60 vs the 6.3% base rate: p < 10⁻¹³.
- Better than a month-of-year baseline: AUC 0.80 vs 0.71, +0.09 [−0.01, +0.20] (station-block bootstrap), one-sided p = 0.03. The baseline used the test set's own monthly rates, so it's generous to the baseline.
- **Timing within a season is not shown:** with labels shifted within each station-year the null reaches AUC 0.81 (p = 0.06); within June-September only, p = 0.64.
- **Conclusion:** the model ranks high-risk stations and seasons, not the week within a season. Consistent with the precision-ceiling finding, and with the loop design: the forecast narrows where and when to watch, and the sensors confirm the week.

**Make-or-break review of the five methods (2026-09-28).** Fixes added to `notes/mitigation/`
(`EXECUTION_PLAN.md` §11, `00_CONTROL_LOOP.md` and each method file):
- Arm C redefined from "after the peak" (a strawman, 0-4% cut by construction) to a reactive start at 50% of the expected peak. The Layer 2 simulation must be re-run with it before `LOOP_PREREG.md`.
- Pre-registered handover from the model trigger to the rule trigger (2 days).
- A pilot bloom run during warm-up.
- Fluorometer sampling rules: same time daily, 15 min dark, glow per cell.
- *Skeletonema* as the lead diatom.
- Per-method fixes:
  - kelp cold holding and a seaweed-only control;
  - market-oyster backup and a daily ammonia test;
  - a gentle-bubbling CO₂ control;
  - a low-range peroxide kit, pump-dosed liquid H₂O₂ and a 5 µm size-fraction;
  - a curcumin fluorometer correction curve and photodegradation checks.
- Total tanks: 21 → 24.

**Layer 2 re-run with the reactive arm C (2026-09-28).** With arm C starting at 50% of the expected untreated peak (set by a simulated pilot bloom run), C cut the peak 6-25% vs B's 30-96%; B beat C in 98-100% of runs for every method. Even a reactive start at 10-20% of peak (2-3 days after B) did worse than B (seaweed C 33-52% vs B 75%). The simulated bloom rises to its peak in ~5 days, so lead time is what matters; the pilot bloom run will measure the real speed. Details: `notes/mitigation/LAYER2_SIM_RESULTS.md`.

**H4: trim the bloom, don't remove the algae (2026-09-28).** Diatoms at normal levels make oxygen and feed the food web, so a new pre-registration item says arm B's chlorophyll must never fall below 80% of the warm-up (normal) level, with daytime DO logged, and a floor OFF rule (2 days below 80% → OFF). The simulation can't test it: it has no nutrient recycling, so its treated tanks drift below normal weeks after OFF, and a floor rule never fired during treatment. The bench measures it.

**Pond-management sources added (2026-09-28).** Texas A&M AgriLife's *Managing and Controlling Algae in Ponds* (RWFM-PU-154) and the AquaPlant filamentous-algae page are now cited for:
- H4: planktonic algae make oxygen, and rapid die-off causes fish kills, which is why ponds are treated 20-25% at a time;
- peroxide: a registered pond algaecide, 75-89% control of planktonic algae;
- shellfish: ponds have no practical grazer of planktonic algae, and bivalves fill that gap in salt water;
- a reframing of bubbles: aeration mainly prevents the oxygen crash rather than the bloom, with dawn DO added to the screen.

**Sound-matched tank water (2026-09-28).** `src/lab/lis_water_recipe.py` averages DEEP's western-Sound data (surface, 2014-2025) into a baseline, recorded in `notes/mitigation/WATER_RECIPE.md`:
- **Warm-up water:** salinity 27.5, with nutrients at the post-spring-bloom low (0.7 µM N, 1.1 µM P, 2.2 µM Si).
- **Bloom pulse:** the real winter-to-spring drawdown, +7.1 µM N, +1.0 µM P and +35 µM Si. That's about 100× less nitrate than f/2, so tank blooms will be smaller and more realistic; the pilot bloom run checks the fluorometer can see them.
- Starter cultures must be grown in f/20 or rinsed, so their medium doesn't swamp the pulse.
- The silicate unit (SiO₂ vs Si) is inferred and is to be confirmed with DEEP.

**Peroxide method: calcium peroxide swapped for sodium percarbonate (2026-09-28).** The loop doses liquid 3% H₂O₂ by pump; it is stable for weeks, which suits autonomy. The screen adds sodium percarbonate (pure oxygen bleach), the active ingredient of registered pond algaecides, at the same peroxide dose (0.8 mg/L H₂O₂ ≈ 2.9 mg/L), with a matched sodium carbonate control. The calcium peroxide "tea bag" is dropped: percarbonate dissolves in minutes, so a bag can't be retrieved, and peroxide breaks down to water and oxygen in 1-2 days anyway, so the loop controls exposure by dose and timing. Updated in the method file, plan, procedures, materials list and Form 3.

**Leak fix and threshold correction (2026-09-28).** A review of the never-merged `worktree-climatology-fix` branch (2026-08-26) found two defects still live in `main`:
1. **Feature leak.** `chl_climatology`, `chl_anomaly`, `tidal_gt_anom` and `tidal_msl_anom` were anomalies against climatologies averaged over all of 1993-2025, so test-year data leaked into training rows. They now use only data dated before each row. The 3 earliest years of tidal anomalies and 1.6% of chlorophyll climatology cells are left empty (imputed).
2. **Label and threshold.** The 28-day label scored unresolvable windows (running past a station's last visit) as "no bloom"; they are now dropped (83 test rows). The headline threshold 0.60 had been picked on the test sweep, so it is withdrawn. The project's pre-registered rule (highest t with validation POD ≥ 0.8) now sets it.

**Results (test 2023-25, S1):**
- AUC **0.789 [0.690, 0.864]** (was 0.804).
- At the validation t* = 0.25: precision **0.119**, recall **0.846**, lift **1.74 [1.46, 2.04]**.
- Still better than chance (block permutation p < 0.001) and than a month-of-year baseline (+0.093 AUC, one-sided p = 0.033).
- At the old 0.60, lift is 4.82, but that point is not an independent estimate.
- The 21-day system barely moved: pooled CV AUC 0.759 (was 0.772); at t* = 0.35, precision 0.111, POD 0.698 (was 0.114 / 0.791); station-day lift 2.48 (was 2.59).

**Meaning:** ranking skill was real and survives. The "5× lift" headline came from a threshold tuned on the test years. The honest, validation-chosen high-recall setting catches 85% of blooms at 1.7× lift.

**Also:**
- Declared 20 missing dependencies (including the hardware scripts' pyserial and trimesh) and added `tests/check_dependencies.py`.
- Noted a remaining within-month look-ahead in the monthly tidal values, not yet fixed.
- Basin search, decision value, IEC transfer, rarity/overlap and point-of-no-return are marked "pre-leak-fix, not re-run" in `notes/S1_NUMBERS_SHEET.md`.

**Alert-budget operating point (2026-09-28).** A second threshold rule, fixed by capacity rather than by a test score: the lowest threshold whose 2020-22 validation alerts average at most **8 per month** (the project's existing sampling budget from `decision_value.py`). It gives **t = 0.47**. On test: 6.4 alerts a month, precision **0.223 [0.125, 0.311]**, recall **0.615**, lift **3.27 [2.43, 4.15]**. It sits between the high-recall rule (t* = 0.25, lift 1.74) and the withdrawn test-chosen 0.60. *Disclosure:* this rule was added after the test sweep had been seen; the budget number itself predates it.

**Tank-only features (2026-09-28; fork finding 29).** On real Narragansett data (test 2023, onset rows, GB spec):
- The full model scores AUC 0.839 (reproduced).
- Tank-measurable inputs only (chlorophyll, temperature, month) score **0.810**. The deployed model with the missing inputs median-filled also scores **0.810**. Chlorophyll alone scores 0.805.
- The tank trigger is therefore a forecast about 0.03 AUC weaker than the field model. The tank tests the loop; forecast skill comes from field data.
- The fork's `chl_climatology` has the same full-record leak as the LIS one. Its effect there is small (−0.005 AUC); it is not yet fixed in the build script.

**Model vs calendar, pre-registered (2026-09-28; `notes/CALENDAR_BASELINE_PREREG.md`).**
- Walk-forward 2016-2025 (121 events): the locked 21-day model beats a past-years station-month calendar, AUC 0.693 vs 0.616, +0.077 [+0.034, +0.121], p < 0.001. It wins 6 of 10 folds.
- In 2022-25 the calendar ties or edges it (2023-25: −0.013, p = 0.64), and its top-10% lift is similar (2.8 vs 2.6).
- The model adds skill over the season on average, not in every year.

**Calendar + conditions model, pre-registered (2026-09-28): not adopted.** Adding a causal station-month calendar rate as a 36th input lowered development AUC slightly (0.668 vs 0.676) and tied on 2023-25 (0.735 vs calendar 0.749). The locked model already encodes season and site, so the recent-years tie with the calendar is a limit of the current features. The locked model stays; the clean test is the 2026 prospective season.

**Full audit of both repos (2026-09-28).** Four independent audits: LIS features, LIS evaluation, bench/firmware, and the Narragansett fork.

**LIS fixes:**
- Tidal anomalies now use the previous month against a prior-years climatology.
- One shared label rule: unobserved or unfinished windows are NaN, not 0. This removed about a third of rows.
- Train/val purge.
- One 21-day threshold constant, t* = 0.20, from the pre-registered rule (it was "open").
- The per-station script uses all 35 features.
- IEC features are causal, and its baseline threshold comes from calibration rows.
- Basin CIs use month blocks.
- Committed significance scripts.
- Stale docs corrected.
- Stated convention: an end-of-day-t forecast using day-t measurements.
- Disclosed: the feature selection partly used 2023-25; 2022-24 S1 is raw-sensor scale; lab latency.

**New numbers:**
- 28-day test AUC 0.767 [0.647, 0.857]; alert-budget t = 0.47: precision 0.354, lift 3.72.
- 21-day walk-forward AUC 0.693.
- Model vs calendar (pre-registered): better over 2016-2025, p < 0.001; tie in 2023-25.
- 21-day station-day lift 1.63.
- IEC transfer AUC 0.667 (vs calendar 0.566).
- Basin search still noise.

**Bench fixes (fix agent):**
- Peroxide is modelled as a pulse; S3 is restated as 3 × 0.8 mg/L pulses vs 1.6 mg/L.
- The floor and handover rules are in the simulation, firmware and link, plus servo support.
- The simulation is re-run at recipe scale: seaweed 72%, shellfish 81%, peroxide pulses 74%, curcumin 63% (was an inflated 92%), bubbles 25%; B beats reactive C 99-100%.
- Docs reconciled; Form 3 corrected.

**Narragansett fixes:** in progress.

**Narragansett audit fixes and calendar test (2026-09-28).**
- **Home model:** onset AUC 0.829, precision 0.68, lift 1.94. Model v2 has a prior-years climatology, and a label needs ≥ 4 observed days.
- **Beats the calendar on bloom starts:** pre-registered, 9 of 9 years, +0.060 pooled (p < 0.0001), +0.066 in 2023 (p = 0.0005).
- **74-site transfer**, leak-free (calibration-years rescaling and climatology): median lift 1.51.
- **Local refit** helps modestly (+0.05 lift at 10 of 16 sites). This reverses the "refitting buys nothing" claim.
- **Tank-sensor forecast:** 0.804 via the real tool path. This corrects the earlier 0.810, and the fork climatology leak is now fixed.
- **Thesis:** LIS boat data ties the calendar in recent years, while daily sensors beat it every year.

**Bench plan change: aeration and peroxide only (2026-10-01, decided with the counselor before any tank data).** The device has to sit on the water fully autonomously, so a treatment stays only if the device can switch it (relay or pump), it needs no living stock, and it runs for weeks with at most a refill. Details: `notes/mitigation/EXECUTION_PLAN.md`, "Plan change 2026-10-01".
- **Dropped:** seaweed (live kelp kept cold and swapped; sugar kelp dies back above ~18-20 °C, the summer bloom season); shellfish (always filtering, so not switchable; live animals; permits; stops feeding in dense blooms); curcumin (its yellow colour absorbs the ~470 nm excitation light and blinds the device's fluorometer, giving a false "bloom gone"; effective dose ≥ 3 mg/L overlaps the zebrafish larval LD50 of 1.8-2.8 mg/L; one organism tested). The Layer 2 results for them stay as a record.
- **Bench question:** can a forecast-triggered, fully autonomous device hold back (aeration) or cut (peroxide) a tank bloom of non-toxic algae, without harming non-targets or pushing the algae below normal? Target setting: enclosed or semi-enclosed water (harbors, shellfish beds, aquaculture pens, coastal ponds); never the open Sound, and not field-ready.
- **Hypotheses (to be pre-registered in `LOOP_PREREG.md`):**
  - **Aeration, primary (H1-delay):** arm B stays below `C_ok` for more days than untreated arm A, reported with hours ON and number of ON episodes (reruns). The ≥ 50% peak cut is secondary for aeration. Reason, written before data: in real water, tides flush nutrients and conditions change, so holding a bloom back lets its window pass, and the device re-runs when the forecast fires again.
  - **Peroxide, primary (H1a/H1b):** arm B's peak is ≥ 50% below arm A's, and B beats reactive arm C.
  - **H2** (false alarm safe), **H3** (regrowth after OFF; for aeration it tells how often reruns are needed) and **H4** (never below 80% of warm-up) unchanged.
  - **H5 (secondary, screens):** peroxide sensitivity falls with cell size (*Micromonas* ≈ *Nannochloropsis* > *Skeletonema* > *T. weissflogii* > *P. micans*), as Randhawa et al. 2012 reported.
- **Variables.** Independent: treatment timing (arm A none, B forecast loop, C reactive at 50% of the expected peak, D false alarm); in the screens, airflow (still, gentle, 0.05, 0.6 L/min per L) and peroxide dose (0-6.4 mg/L, 3 × 0.8 mg/L pulses), across a cell-size species panel. Dependent: days below `C_ok`, hours ON, ON episodes, days to regrowth (aeration); peak chlorophyll and cell counts, small- vs large-cell chlorophyll (peroxide); *Artemia* survival; daytime and dawn DO. Controlled: Sound-matched water (salinity 27.5, recipe nutrients), 12-15 °C, light cycle, inoculum, n = 3 tanks per arm.
- **Species panel (both screens):** *Micromonas pusilla* (~2 µm, NCMA), *Nannochloropsis* (2-3 µm, live reef-aquarium food), *Skeletonema*, plus *Akashiwo sanguinea* / *P. triestinum* (aeration) or *T. weissflogii* and *P. micans* (peroxide). The ~2 µm cells are measured by fluorometer with hemocytometer counts at 400× as a check, which is a stated limitation.
- **Layout:** two loop runs at once, 28 tanks (each culture gets its own arm A and 2 pilot tanks; 23 if both screens pick the same culture). Updated: `00_CONTROL_LOOP.md`, `01_BUBBLES.md`, `03_PEROXIDE_BAG.md`, `PROCEDURES.md`, `MATERIALS_LIST.md`, Form 3; `02`, `04`, `05` carry a "Dropped" banner.
- **Results:** none yet (no bench work has started).

**2024 put on the lab scale (2026-10-02).** DEEP (M. Lyman) sent 2024 - Jul 2026 profile chlorophyll (raw and corrected) and lab chlorophyll a. DEEP's correction is an exact per-cruise line; it reproduces our 2025 corrected values with zero difference and our 2024 raw matches theirs on all 812 depth samples (362 casts), so 2024 now uses it (`label_rebuild.fill_corrected`). Result: 2024 bloom days 13.3% → 4.1%; the 28-day test (2023-25) drops to AUC 0.590 [0.427, 0.757] on 25 events (2024 alone 0.952; 2023 0.433; 2025 0.537). The old 0.767 rested on raw-sensor 2024 "events". The pre-registered calendar test still passes over 2016-2025 (+0.088, p < 0.001); in 2023-25 the calendar is ahead (not significant). Conclusion unchanged and sharper: boat-sampled LIS data gives seasonal skill over the decade but not reliably in recent years; daily sensors (Narragansett) beat the calendar. The 2026 season is pre-registered as the first clean test (`notes/PROSPECTIVE_2026_PREREG.md`); 2022-23 corrected data and 2026 CTD profiles requested from DEEP.
- **Remaining LIS analyses rerun on corrected 2024 (2026-10-02, `data/rerun4_*.log`):** on the 28-day split the month-of-year baseline beats the model (AUC 0.698 vs 0.590; baseline > model, one-sided p ≈ 0.02, post hoc); decision value shows no demonstrated gain over calendar sampling; LR-geometry onset AUC 0.643. LIS forecasting claims now rest only on the 2016-2025 walk-forward edge; the forecasting headline is Narragansett. Device design adds autonomous accuracy checks (daily reference target, wiper, drift alarm) so calibration doesn't need a person between service visits.
- **Peroxide dosing module (2026-10-03):** the field design keeps **7% H₂O₂** (below the ~8% corrosive line; 2.4× less volume than 3%) and **dilutes it inline**: a circulation pump draws water in, a peristaltic pump meters the 7% into the stream, and a mixing hose blends it (~1:150, ~470 mg/L at the outlet), so there is no concentrated hot spot. Sizing: 0.0112 L of 7% per m³ per 0.8 mg/L pulse (200 m³: 2.24 L per pulse; ~7 L typical, 31 L worst case per 2 weeks). The bench uses the same module with the 0.1% working dilution. Firmware `USE_DOSER` adds prime → dose → flush, a no-flow abort and a reservoir-low `REFILL` alert. Pass test before the loop run: far corner 0.8 ± 0.2 mg/L by 15 min, outlet < 5 mg/L at 5 min. No results yet.
- **Tiered dosing simulation (2026-10-04, exploratory, `src/sim/tiered_dosing.py`):** half-dose-first and aeration-first were compared with the full 0.8 mg/L pulse on the same 2,000 Layer 2 draws. False-alarm harm is already 0% with the full dose (one pulse sits just under the 0.86 mg/L krill threshold), so tiering removes no modelled harm. It costs real blooms 7 points (half first) or 3 points (aeration first) of peak cut, and H1a's honest pass chance falls from 81% to 60-66%. Decision: keep the full dose for the tank runs; aeration-first is the better tier if one is wanted for the field.
- **LR vs gradient boosting, pre-registered (2026-10-05, `notes/MODEL_CLASS_PREREG.md`):** on the 2016-2022 development folds GB scored 0.648 vs LR 0.676 (−0.028 [−0.068, +0.011]), so the rule fails and LR stays. The 2023-25 held-out years tie (0.622 vs 0.602, p = 0.39). The model class is not the limit; sparse sampling is.
- **Same comparison in Narragansett (existing walk-forward CV, post-audit 2026-09-28; fork `data/rolling_origin_cv_nar_pooled.csv`):** GB onset AUC 0.877 vs LR 0.865, and GB wins 8 of 9 years (1 tie); the difference is small and was not formally tested. With dense daily data (3,964 onset events) the flexible model edges ahead; with sparse boat data (94 events) it overfits. The deployed Narragansett model stays GB.
- **CSEF registration (2026-10-04):** entering through Westhill (school registration due Oct 31). Bench work will be at Bi-Cultural Hebrew Academy under adult sponsor and direct supervisor Meghana Fernandez. Forms 2A, 3 and 6A are filled in and waiting for signatures; 2C is signed after the experiments. Forms live in the local, git-ignored `forms/` folder. Method changes written into Form 3 and the registration research plan: no seawater collection or heating (P1 uses artificial sea salt), all cultures from NCMA, BSL-1. No bench work starts before Form 3 and 6A approval.
- **Hardware and sourcing (2026-10-05..07):** the temperature probe (12-bit), TSL2591 light sensor and pH board all read on the new Uno; pH calibration waits on buffers. The ESP32 buoy sketch compiles (26% flash) and its feature code reproduces the training columns exactly (B3, 0 alert disagreements); not yet run on a board. Device validation by a 2-4 week side-by-side with a RIDEM or NBNERR sonde is now plan §12. The salinity sensor is deferred (dropping salinity and DO costs ~0.02 onset AUC, fork §29). Cultures re-sourced for cost: *Akashiwo sanguinea* NCMA CCMP3776 ($210 non-profit + $71.74 S&H), *Thalassiosira* sp. Carolina 153110 ($10.50), *Nannochloropsis* from an aquarium supplier; requested through the CSEF Urban School Challenge mini-grant ($418, teacher applies).
- **Harbor scale: the warning is the product (2026-10-08).** No treatment can reach a whole tidal harbor (flushing washes it out), so the claim is split: the forecast scales to whole harbors and bays (more buoys, more coverage); treatment is only for enclosed water (pens, hatchery tanks, gated basins, ponds). Newport Harbor (Narragansett water) was suggested as a pilot site; no Newport sonde is in our data yet.
- **Harbor early-warning test, pre-registered (2026-10-08, fork `notes/HARBOR_WARNING_PREREG.md`, findings §31):** scored by events over 2015-2023 walk-forward folds, 419 bloom onsets. The model warned **85% of onsets 1-7 days ahead** [81, 89] with a **median of 1 false alarm per site per season**; a simple chlorophyll rule (chl ≥ ~7) warned 95% with 3 false alarms. Rules 1-2 pass, rule 3 (warn at least as many as the rule) fails, so the result is **FAIL**. Exploratory: at matched false-alarm rates the model warns more (86-92% vs 65-78%) and earlier (74-80% vs ~51% at ≥ 3 days ahead).
- **Does the label mean a real bloom? (2026-10-08, descriptive, findings §32):** on 734 same-day lab samples, sonde chl > 10 was lab-confirmed > 10 on 51% of days (lab > 5 on 89%), and the sonde caught 86% of lab-confirmed blooms. The model forecasts elevated-chlorophyll events, about half of them full lab-scale blooms; it says nothing about species or toxins. Next: check alerts against independent records (URI plankton counts, RIDEM HAB closures, hypoxia).
- **ESP32 harbor bulletins (2026-10-08):** the buoy now sends plain-language messages (Bloom WARNING with suggested actions for growers, hatcheries and managers; All clear; Bloom detected; Buoy check needed) over ntfy, and prints them as `MSG` lines in demo replays. A `site` name is stored on the board.
- **Hardware bench check (2026-10-09/10):** the Uno alerter now drives a 1-channel relay module (stand-in pump LED on for a 3 s pulse, 3 beeps). The ESP32 buoy ran its sensor build on the real board: self-test PASS, temperature probe, light sensor + fluorometer LED, relay and pH board (through a 2-resistor divider) all read, and it ran alone on a power bank. Nothing is calibrated yet (chlorophyll and pH), so the board has scored no real day. New: `hardware/buoy_esp32/dashboard.py` (live readings in a browser).
- **ESP32 runs the whole loop (2026-10-10):** the treatment ON/OFF rules were ported from the Uno to the ESP32 (`hardware/buoy_esp32/loop_control.h`). Against the Python controller: 0 mismatches over 2,000 random scenarios (53,793 days) on the PC, and 0 mismatches over a B3 2023 season replay (150 days) on the real board; pulse mode ran the real relay for 2 s. The board also serves its own web page (hotspot or home Wi-Fi) and sent a phone alert through ntfy. Not ported: the two-pump dosing module. Still no calibrated chlorophyll, so no real forecast yet.
- **ESP32 demo mode and display (2026-10-10):** `demo` replays a real season (B3, 2023, 150 days) on the board itself through the normal code path, with every bulletin marked DEMO; a full run on the real board gave 14 bulletins and 11 treatment starts and then restored the real state. A 16x2 I2C LCD shows the forecast, temperature and treatment state (faint at 3.3 V). The load cell (50 kg, 3-wire half bridge) was set aside: no reservoir is built and a float switch covers the low-level alert.
- **Sensing-head decision (2026-10-11):** the fluorometer will read the water directly through a submerged optical head (sealed clear housing, LED and sensor behind one window with a divider, black shroud), because a cuvette needs a person and the device samples every 15 minutes; flow-through is the fallback. Not built. The sonde comparison is now planned as a one-day indoor dilution series beside a real sonde (plan §12-13). Why the sonde scale: a lab-calibrated device would read about 20% low for the model (sonde 10 ≈ lab 7.8).
- **Sensing-head prototype, first readings (2026-10-11, no red filter yet):** a "glass-bottom" head was built: blue LED and TSL2591 on a black-taped cardboard disc with a divider, looking down through the bottom of a glass jar. Light signal (LED on minus off, mean of 10 readings): white table 103-126, water in a white bowl 102, black surface in air 5.2, water over a dark bottom 3.0-3.1. So clear water adds almost nothing, the signal comes from below the glass, and stray light inside the head is about 3-5 counts. Reseating the disc moved the white reading by about 10% each time, so the optics must be fixed rigidly before calibration (3D-printed housing planned). Without the red filter this is reflected blue light, not chlorophyll fluorescence; the spinach, food-colouring and milk checks wait for the filter. In the same water the DS18B20 read 17.2 C and the pH pin settled at 2.13-2.15 V (about 4.3 V at the pH board). The pH board's offset screw reached its end stop there and could not centre to 1.25 V at the pin; turning it the other way hit the 5.1 V ceiling. The alkaline side has full range, so calibration with the 6.86 and 9.18 buffers is still planned; the gap between the two buffer readings will show whether the probe needs replacing. `dashboard.py` gained a large per-sensor chart page (click a tile).
- **Figures sorted into subfolders (2026-10-11):** in both repos every figure now sits in `figures/<group>/`: `eda`, `model`, `warning`, `precursors`, `intervention`, `lab`, `deploy`, `sim`, `device_concept`, and in the fork `narragansett` (all `nar_fig*`) and `data`. The scripts and notes point to the new paths; no figure or number changed.
- **Deck for the UConn call, culture panel and silicate unit (2026-10-11):** a nine-slide deck was prepared for a call with Dr. Penny Vlahos (UConn Marine Sciences) on Mon 2026-10-12, 2 pm; it quotes the Narragansett walk-forward numbers (onset AUC 0.877, precision 0.67, lift 2.47 vs random alerting, calendar beaten 9 of 9 years, 74-site median lift 1.51) and states that the model predicts chlorophyll, not species or toxin. New slide figures: `figures/fig_control_loop.png`, `fig_forecast_example.png` (station B3w, onset 2023-02-05, GB fit on <= 2020 and scored on 2023, alert line 0.45, 3 days of continuous warning; a picked example: of 13 clean 2023 onsets, 5 had >= 3 days of continuous warning and 6 had none before the day), `fig_aeration_tank.png`, `fig_aeration_tank_wide.png`, `fig_nutrient_recipe.png`. **Culture panel cut to the three cultures being bought:** *Nannochloropsis* (aquarium supplier), *Thalassiosira* sp. (Carolina 153110) and *Akashiwo sanguinea* (NCMA CCMP3776); *Micromonas*, *Skeletonema*, *T. weissflogii*, *P. micans*, *P. triestinum* are dropped. `EXECUTION_PLAN.md`, `00_CONTROL_LOOP.md`, `01_BUBBLES.md`, `03_PEROXIDE_BAG.md`, `PROCEDURES.md` and `MATERIALS_LIST.md` were updated; screens shrink to 36 and 60 flasks. **H5 reworded before any data:** percent cut ranks *Nannochloropsis* > *Thalassiosira* > *Akashiwo*, larger cells spared at 0.8 mg/L; none of the three was tested in Randhawa et al. 2012, and with one species per size, size and taxon cannot be separated. Stated limitations: the dominant Sound diatom (*Skeletonema*) is not tested; *Akashiwo* is non-toxic but a real bloom-former (its foam has killed seabirds), so it needs sponsor approval and bleach before disposal, and no backup dinoflagellate is on the order. **Silicate unit:** the UConn/DEEP parameter guide (http://lisicos.uconn.edu/NutrientID.pdf) lists `SIO2-LC` as Dissolved Silica, mg/L, Lachat 30-114-27-1-A, EPA 370.1, which supports the recipe's mg/L SiO2 reading (the guide does not write "as SiO2"); `WATER_RECIPE.md`, `LIS_WATER_STATS.md` and `src/lab/lis_water_recipe.py` now cite it. **Narragansett data ends 2023-12-31:** RIDEM has not published the 2024 or 2025 sonde archives (checked 2026-10-10), so there are no 2024-25 Narragansett numbers. The network's sondes are YSI EXO2 (earlier YSI 6600 EDS), which is the instrument to calibrate the device against. No bench results yet.
- **2022-23 on the corrected scale, and the first prospective test (2026-10-14):** DEEP (M. Lyman) sent corrected chlorophyll for 2022-23 and the January-July 2026 profiles. The whole LIS label is now on the lab-corrected scale; 2022-23 bloom days fell from 7.6% and 3.1% to 1.0% and 0.3%. 28-day test 2023-25: AUC 0.818 [0.672, 0.937] on 15 events (9 in 2024); 21-day walk-forward still beats the calendar over 2016-25 (+0.134, p < 0.001) and is level with it in 2023-25. **Pre-registered 2026 test** (data to 2026-07-17, 66 resolved rows, 6 events; both reproduction gates passed before scoring): model AUC 0.814 vs calendar 0.883, −0.069 [−0.121, −0.005], p = 0.98, so the LIS boat-data model does **not** beat the calendar on unseen data. Reported as is; full-season rerun when DEEP sends August-October. Narragansett remains the forecasting headline. Older LIS side analyses (`rerun4_*`) are not yet re-run on the 2022-23 correction.
- **First pH calibration and sensing-head zero (2026-10-14, buoy ESP32):** red gel (2 layers) on the sensing head cut the reflected-blue signal over a white table from 103-126 to ~1.6-1.9 counts (same in bright and dim room), and the dark-bottom water zero was saved (`blank` 1.3 counts). pH probe two-point calibration with buffer powders made up in tap water (no distilled on hand): 6.86 -> 2.103 V, 9.18 -> 1.955 V at the ESP32 pin (0.148 V span; probe kept). Each point was saved only after the reading held steady for several minutes (the probe needs about 10 min per buffer). A first attempt was spoiled by a dashboard bug: `read` requests piled up faster than the board answered, typed commands ran minutes late, and a delayed `cal918` saved the probe-in-air voltage; fixed by sending one `read` at a time. Accuracy to quote: about +/-0.1 pH. First chlorophyll response, same evening: at medium gain a light-green spinach extract over a thin water film was indistinguishable from plain water; at max gain (`gain x`), with the jar sides taped black and the jar raised ~1 cm on a black spacer so water fills the gap under the glass, plain water reads 322 +/- 0.4 counts and a dark-green spinach extract 685 +/- 1.3 (+363, ~900x the noise). New zero `blank` 321.7 at gain x. The 322-count background in plain water (blue leaking past the theatre gel) is the main limit. Next: dilution series (1/2 ... 1/32) for linearity and detection limit; still not calibrated to ug/L.
- **Sensing-head dilution series, drift and milk test (2026-10-15, cardboard prototype, gain x, 200 mL in a black-taped bowl, jar on a ~1 cm spacer):** zero 311.0 counts. Spinach stock (one day old) +120 over zero at full strength, +140 at 1/2 (inner-filter effect: the dense extract absorbs its own excitation and glow), then +60 (1/4), +57 (1/8), +25 (1/16), +7 (1/32), -2 (1/64); from 1/16 down each halving roughly halves the signal (proportional range). A final plain-water check read 300 (zero shifted ~10 counts with handling). An untouched 30-min plain-water log: steady to +/-0.5, drift ~0.1 count/min (312.1 -> 310.4 over minutes 11-30, water 20.8 -> 21.0 C); the jumps seen earlier were all from touching or reseating the jar, so mechanical seating, not electronics, limits the prototype (practical detection ~ +15 counts, between 1/16 and 1/32 of the stock). Turbidity control: slightly milky water read +11 to +15 (two seatings), so scattered blue light leaks past the theatre gel and can mimic chlorophyll; fix = a glass long-pass filter (and optionally a scatter channel). Green-dye control: done 2026-10-19 (see that bullet below). Next: printed head (`hardware/sensing_head/make_head.py`: converging vs straight optics, glass window, shroud with fixed 12 mm gap) and the sonde comparison for ug/L.
- **Sensing-head parts ordered (2026-10-17, ~$74):** glass windows, HB650 650 nm long-pass filters, PG7 glands, aquarium silicone, 6-conductor cable (list and ASINs in `hardware/sensing_head/README.md`). The STLs went to a friend to print in black PETG. Planned comparison once built: converging vs straight optics on the same spinach dilution series and milk test, HB650 vs theatre gel. Note on inputs (fork findings, tank feature check): the deployed model with only chlorophyll + temperature keeps onset AUC 0.804 vs 0.829 with DO and salinity, so EC/DO sensors are optional, not required.
- **Calibration route changed, and expert advice (2026-10-18):** call with Dr. Penny Vlahos (UConn, 2026-10-15): chlorophyll cannot identify harmful species (say "algal bloom", not "HAB detected"); aeration is preferred over peroxide (peroxide only as an acute response; measure its half-life); N:P below 16 makes Long Island Sound nitrogen-limited, so rain-driven N pulses plus warm water drive blooms; for treatment tests use percent change per tank confirmed by hemocytometer counts. **IMPORTANT, to do once the printed head is built:** the sensor gets its µg/L scale from extracted chlorophyll on the school spectrophotometer (plan §14), which replaces the sonde visit as the main calibration route.
- **Green-dye control (2026-10-19, same cardboard prototype and setup):** zero 312.2 counts (sd 0.4, 15 readings, 21.4 C); very dark green food colouring (darker than the 1/4 spinach dilution) read 320.1 (sd 1.6), **+8 counts, inside the +/-15 detection floor and the ~10-count reseating shift**, against +60 for 1/4 spinach and +120 for full stock. So colour alone barely registers: the signal is chlorophyll's red glow, not the water's tint. Scatter (milk, +11 to +15) remains the one known interference, for the HB650 glass filter to fix. Parts arrived 2026-10-19: silicone, cable, PG7 glands; glass ~Oct 27, HB650 Nov 9-18. A tea (CDOM-like) control was skipped.
- **Narragansett GIS package (2026-10-20, descriptive; fork findings §33):** for the GIS-trained teacher who is registering the project, `src/viz/nar_station_gis.py` (fork) writes QGIS-ready station points (18 codes) with bloom-day share and per-station out-of-fold forecast skill at the device threshold, a reference layer of the two upper-bay sewage plants, and fig 15. Bloom days run from 0.63 (Greenwich Bay) to 0.05 (GSO Dock); per-station AUC 0.76-0.94, beating the calendar at every main site except Bullock Reach (level). The lower bay is weakest (GSO Dock: 36% of bloom starts warned). Fixed a RIDEM coordinate typo for GSO Dock. Next, only after pre-registration: test whether distance from the nitrogen sources explains where blooms and skill are highest.
- **Blooms vs distance from the sewage plants (2026-10-24, EXPLORATORY; fork findings §34):** across 11 Narragansett stations, the share of bloom days falls with distance through the water from the Fields Point and Bucklin Point plants (Spearman rho -0.64, one-sided permutation p 0.017; -0.93 without Greenwich Bay; -0.52, p 0.06, without the short-record T-Wharf site). Greenwich Bay blooms far more than its distance predicts (enclosed, poorly flushed), which supports treating only enclosed water. Forecast AUC also falls with distance (rho -0.77), but the share of bloom starts warned does not. Not a test: station rates were seen first, and distance is confounded with salinity and flushing. A testable version (before vs after the plants' nitrogen upgrades) still needs pre-registration.
- **Bench prep while parts arrive (2026-10-24):** (1) `src/lab/chl_calibration.py`: spectrophotometer extract (Jeffrey & Humphrey 1975, 90% acetone) to culture ug/L, then a fit of sensor counts against a dilution series that drops inner-filter points automatically (on the Oct 15 spinach series it keeps up to 1/8 and cuts from 1/4), and prints the firmware `blank` / `chlk` commands (sonde scale = lab x 1.28); 7 tests. (2) ESP32 auto-gain for the TSL2591 (`AUTO_GAIN`, `gain auto|l|m|h|x`): steps down before saturating in daylight, reports `fl` in max-gain counts so the calibration still applies, adds `fl_raw`, `gain`, `sat`; compiles, not yet run on the board; the nominal gain ratios need one bench check. (3) `notes/mitigation/BENCH_PREREG.md` + `src/lab/bench_analysis.py`: every tank-test hypothesis, endpoint (cell counts, per Vlahos) and PASS/FAIL/INCONCLUSIVE rule fixed before any tank data; 4 tanks per arm in the loop runs; pH ceiling = untreated pilot max + 0.2, within 8.6-9.0; 20 tests.
- **Printed head built; first water readings (2026-10-29 to 11-01):** both heads, the shroud and the glass arrived (glass fits; the lid is not printed yet). Glass siliconed in, 24 h cure. Soak test (1 h, towel inside): the angled head PASSED; the straight head may weep a little (to locate and reseal). The HB650 glass red filter arrived early and went into the angled head with the TSL2591 (chip and plugs face down onto the filter) and the blue LED. In the shroud, in tap water: **zero 3.6 counts (sd 1.3)**, against 312 for the cardboard prototype with theatre gel, so almost all of the old zero was blue light leaking through the gel and the glass filter removes it. A few drops of milk raised it to 8.6 (sd 0.9), **+5 counts** (the gel prototype: +11 to +15 at a much higher baseline). Whether +5 is small depends on the chlorophyll response, which is not measured yet (no spinach on hand; a leaf extract did not take): the spinach check comes next, then §14 calibration. Note: an ESP32 reset loop during the first attempt came from water touching the breadboard wiring at the tray edge, not from the head (no water inside); keep the electronics away from the tray.
- **Spinach dose-response on the printed head (2026-11-02):** spinach blended in hot water and strained (a suspension of leaf fragments, not a solvent extract), dosed by measuring spoon into 300 mL of tap water in a takeout container (1 tsp ≈ 1.6% v/v; the peak at 5 tsp ≈ 8% v/v), angled head in the shroud, room light. Zero 24.7 counts (sd 0.7). Readings at 1 to 5 tsp: 286, 467, 674, 875, 1102: **+210 counts per tsp, R² 0.998, every point within ±30 of the line**, against noise of about ±1 count. Past that it rolls over: 5.5 tsp 1086, 8.5 tsp **803** (water visibly bloom-green at the peak). This is the inner-filter effect: dense water absorbs the excitation and the emission. So the head is linear over the useful range, but a single reading is ambiguous above the peak (800 can be ~3.5 or ~8.5 tsp); a deployed head needs a second, attenuation-type reading to flag that side. Method lessons: the fragments settle and a dose takes minutes to reach the window, so stir near the head (lifting the head out and back in works) and read after 1-2 min; the transient right after stirring overshoots. **Correction:** the first trial's "+536 from 3 drops" was in fact about 3 eating spoons (15-30 mL), so the earlier "spinach ~150× milk" comparison is withdrawn: per volume added, milk (+5 from ~0.2 mL) and spinach are not yet compared fairly. Next: specificity at matched cloudiness (milk vs spinach at equal turbidity), then §14 calibration in µg/L by extraction and the school spectrophotometer.
- **Head assembled; new LED zero and drift (2026-11-08):** a fresh blue LED and the TSL2591 board hot-glued in the angled head (glue at the bore mouth and board edges only, off the light path), green power LED taped, PG7 gland fitted in the lid (dome outside, locknut inside). The lid stays loose for bench work; the 6-conductor cable is not yet soldered (no iron at home; to do at school), so the head is not submersible yet. In fresh tap water: **zero 19.3 counts over 8 min (146 samples, sd 1.7; per-minute means 18.6-20.6; drift -1.3)**, matching the old LED's 20-25. The spinach slope (+210/tsp) belongs to the old LED and is not re-measured; §14 calibrates whichever LED is final.
- **Auto-gain firmware on the board; light check and cloudiness control (2026-11-09):** uploaded the AUTO_GAIN build (`USE_TSL2591 1`; the repo default 0 builds DEMO mode with no `read`/`gain`). Same head, 300 mL tap water, room dark: **zero 13.9 (2 min, sd 1.5, drift -0.4)**. Phone flashlight at ~30 cm on clean water: **0/20 saturated** (the fixed gain would clip), but readings scatter -137 to +87 (mean -1.3), likely flashlight flicker between the LED-off and LED-on halves. **+1 tsp fresh spinach: 180.8 dark (sd 2.5, +167 over zero); 183.8 with the flashlight on (0/25 saturated)**: the signal survives bright light with averaging, so **auto-gain PASSES**; bench readings stay dark. **Cloudiness control:** a milk-water container judged *cloudier* than the spinach container (text through half-full glasses) read **9.2 (sd 1.4), at or below the clean-water zero**, vs +167 for spinach. Cloudiness alone gives no signal; the head reads chlorophyll fluorescence. Milk amount not measured (judged by eye), so this is qualitative; §14 still converts counts to µg/L.
- **First culture ordered (2026-11-09):** Algae Research Supply "Algae Culture Kit for Nannochloropsis" (live *Nannochloropsis* sp. starter, their one-bottle modified f/2, sea salts, 50 mL flask), bought out of pocket. Reef Legends *N. oculata* was sold out in every size. The diatom (*Thalassiosira*, needs silicate) and *Akashiwo* wait for the mini-grant. Plan: grow in distilled water + kit salts + f/2 at 1 mL/L, start small and scale up, then run §14 on this one species first. The supplier lists the strain as *Nannochloropsis* sp., not *oculata*: write it that way.
- **Mini-grant budget revised (2026-11-10), total $496.74:** *Akashiwo sanguinea* is now NCMA CCMP1837 (CCMP3776 is no longer listed), $210 non-profit + $71.74 shipping and handling (the $40 handling fee is inside the $71.74; an earlier note to add $40 on top was a double count). The diatom, its silicate and the f/2 all come from one Reef Legends order: *Thalassiosira weissflogii* "for culturing" 16 oz $30, silicate solution 250 mL $15, Florida Aqua Farms one-bottle f/2 8 oz $10, flat $20 shipping. Unchanged estimates: peroxide kit $55, GF/F filters $55, acetone $20, glass cuvettes $10 (glass because acetone dissolves plastic ones). *Nannochloropsis* is off the request (already bought). New Drive docs dated Nov 10; older versions renamed "OLD".
- **Status (2026-11-13):** the *Nannochloropsis* kit is due about Nov 19, so the culture should be dense enough for the §14 calibration around Dec 3-10. Samantha Wilder (IEC) replied that she would like to see the 2026 results and will say when the 2026 data is on the portal; the comparison stays limited to A4 and B3M, scoring planned for early January 2027. No reply yet from Dr. Hagy (EPA) to the Nov 3 email.
- **Culture kit arrived (2026-11-17),** two days early. Plan: follow the kit's card first; grow in distilled water + kit salts + f/2 at 1 mL/L under a cool LED at room temperature, swirl daily, keep a backup sub-culture, check cells under the microscope, and read a diluted sample on the fluorometer every day for a growth curve (dilute so readings stay below the inner-filter rollover). §14 calibration still targets Dec 3-10. Kit contents: 2 tubes of live culture, 1 tube of ARS f/2 nutrients, 8 seawater-salt packets (1 packet per 500 mL, = 30 g/L). The ARS manual (v3) says: f/2 at 1 mL/L (0.5 mL per 500 mL bottle; do not add the whole tube), dim light for 2 days then a 12 h light cycle, 18-25 °C, shake daily, lag 1-10 days, then add ~10% fresh media per day or replace half every ~2 weeks. Manual p8 gives a *Nannochloropsis* Secchi/dry-weight vs cell-count curve (up to ~6.5e5 cells/mL, ~0.55 g/L) as a density reference. **Correction (same day):** the research plan puts all culture work at Bi-Cultural Hebrew Academy under Ms. Fernandez after SRC approval of Forms 3 and 6A, so the culture is started in the lab, not at home; until then the tubes are only kept alive (caps loosened, room temperature, indirect light).

**Lab setup at Westhill (2026-11-29, decided by Vihaan before any tank data).** Loop-run tank volume will be **6 L** (inside the pre-registered 4-10 L range; to be fixed in `LOOP_PREREG.md`). Both runs stay (aeration and peroxide, at the same time, 4 tanks per arm + 2 pilots each = 36 tanks). Tanks sit on school lab benches in clear plastic storage boxes; screens use glass mason jars instead of Erlenmeyer flasks; one commercial air pump (12 tanks x 3.6 L/min = 43 L/min), a second only if measured flow falls short; the flow meter and 5 µm syringe filters are dropped (flow timed by displacement; cells already counted by size). Nutrient doses per 6 L tank = 0.6 x the per-10 L values. Setup plan and supply list: Google Doc "Westhill Algae Lab - Setup Plan", Sheet "Westhill Algae Lab - Supply List". Timeline: tank day 0 about Dec 21 (latest ~Dec 28) to finish by the Feb 15 project deadline.

**Bench measures revised (2026-12-01/02, BENCH_PREREG Amendment 2, DRAFT until Meghana Fernandez reviews it; before any inoculation).** On the Adult Sponsor's advice: the fluorometer, read daily, is the one measure that triggers treatment, switches it off and is graphed; live-cell counts (Evans blue) are taken before and after each treatment instead of every 2 days (about 400 counts in total). Because Evans blue only shows membrane damage, the final viability test is now a **regrowth assay**: 1 mL into 49 mL of fresh f/2, fluorometer on days 0/2/4/7, regrowth cut from day-7 readings (treated vs control). A loop result counts as PASS only if the sensor PASSES and regrowth confirms it (peroxide regrowth cut ≥ 25%, aeration > 0); otherwise it is INCONCLUSIVE. The peroxide screen's S3 also needs a regrowth cut of at least 25%. Each regrowth batch includes a heat-killed check and an untreated check.

**School lab, Ms. Grant and funding (2026-12-03/04).** Ms. Grant (Westhill science head) is helping set up the lab. Two Google Docs were written for her: a short plan ("Westhill Algae Lab - For Ms. Grant") and a full step-by-step procedure with every number explained and a school (6 L) vs home (4 L) scale table ("Westhill Algae Lab - Full Procedure (draft for Ms. Grant)"). The CSEF mini-grant is not running this year, so the grant items need another source; *Akashiwo* stays in the plan. From the meeting: she wants every variable controlled (light, temperature, salinity), a clear statement of each control, and a possible home fallback with a parent supervising. No experiment has started; nothing in the pre-registration changed. Open before the first screen: starting cell density, Evans blue protocol, heat-kill method, daily sensor routine for 36 tanks, forms (location and supervisor).

**Procedure doc diagrams (2026-12-05).** The Ms. Grant procedure doc is split into 10 tabs and now has 7 schematic diagrams (tank groups, 45-day timeline, device on/off logic, both screen layouts, experiment order, regrowth test) made by `src/viz/generate_procedure_diagrams.py` into `figures/lab/procedure/`. They restate the pre-registered design and contain no data. No experiment has started.

**Stock culture (2026-12-05).** CSEF referred the project to its SRC on Nov 30 and has not answered yet. The *Nannochloropsis* kit starter (arrived Nov 17, 1 mL tubes) is past the seller's "about a week" holding time but still green, so Vihaan decided to start the stock culture now to keep it alive (no money for a second kit). This is stock maintenance only: no screen flask or tank is inoculated, nothing is treated, and nothing measured on it counts toward any hypothesis. The pre-registered decisions still come before any experimental vessel is inoculated. Started at home on 2026-12-05 at about 01:20: media is one kit salt bag in 500 mL of distilled water with about 1.9 mL of f/2 (one eighth of the 15 mL vial); container A got a whole 15 mL starter tube plus 30 mL of media, container B about 10 mL of the second tube plus 20 mL of media, and about 5 mL stays in tube B as a reserve. Every step is dated in `notes/LOGBOOK.md` (L-009 to L-021).

**Brine shrimp test removed; school supplies (2026-12-05).** Meghana said to remove the brine shrimp (*Artemia*) safety test (reported by Vihaan; logbook L-028). `BENCH_PREREG.md` amendment 3 (DRAFT until she reviews the wording, written before any experimental vessel was inoculated): no *Artemia* assay anywhere; S3 passes on the 50% live-cell cut plus the 25% regrowth cut; H2 (false-alarm safety) is not tested and no claim is made that the treatments are safe for animals; arm D stays and is reported descriptively. *Artemia* survival is no longer a dependent variable. The school has acetone, nitrile gloves, bleach, pipettes, cups, and H2O2 test kits and strips (L-027, L-029); the supply sheet marks them Borrow and the two brine shrimp rows Cut (still to buy $1,531.92). Analysis code and the older procedure files still describe the assay and need updating before the first screen.

**Species (2026-12-05).** Vihaan decided not to buy *Akashiwo sanguinea* (logbook L-030). The three algae are *Nannochloropsis* (stock growing), *Thalassiosira* (to buy) and a big-celled alga from "David" (species, source and date not recorded yet). This is not in the pre-registration yet: the species swap needs a dated amendment before any experimental vessel is inoculated, and the aeration hypothesis depends on whether the new alga is a dinoflagellate. Other design ideas raised the same day (natural Sound water, one combined air-then-peroxide device, 10-18 tanks, one dipped sensing head) are proposals only; see `mitigation/LAB_SETUP_NOTES.md` open items. With the *Akashiwo* and NCMA shipping rows cut, the supply sheet's still-to-buy total is $1,250.18 (this replaces the $1,531.92 above). The Full Procedure Google Doc was updated on 2026-12-06 to match: every *Akashiwo* mention now reads "the big alga" (David's culture, species not picked), with a note that S1 and its 30% mark are rewritten before the screen if it is not a dinoflagellate; the supplies section lists what the school has.

**Tank design changed (2026-12-06, DRAFT).** Vihaan and Meghana replaced the two 18-tank loop runs with one 14-tank run (logbook L-033 to L-041; `BENCH_PREREG.md` amendment 4, draft and not in force). Main culture: algae harvested from a real waterway, strained, pending the SRC's answer on collected organisms; David's culture is the fallback. Tanks: 3 untreated (harvested, *Nannochloropsis*, *Thalassiosira*); 9 treated harvested tanks, three start times (7-day, 3-day, 0-day relative to the forecast and the 10 µg/L bloom line) by three treatments (air + peroxide, air, peroxide); 1 *Nannochloropsis* tank with peroxide and 1 *Thalassiosira* tank with air. Independent variables are now start time and treatment; with one tank per cell the tank results are descriptive (ordering of tanks, no PASS / FAIL). The sensor calibration to µg/L is now required before day 0. Open: the 3-day offset, the combined-treatment switch rule, side-tank timing, pulse size, whether the screens change, and per-tank firmware. The Dec 4 Full Procedure doc's tank section still describes 36 tanks; it is superseded by the doc below.

**New procedure doc and supply sheet (2026-12-06).** A new Google Doc, "Westhill algae lab: full procedure (version 2, 14 tanks)" (Drive id `18_j4tXnfQK87h6yIQizDZurGGT3vy0c-Om96Zie3RCc`), describes the 14-tank plan end to end: calibration required before day 0, a new harvest-and-strain procedure (P17), salinity by weight as the fallback for a refractometer, the three-arm trigger design, descriptive tank reporting, and a "Not decided yet" list (section 15). The three start times are: the day the forecast fires, 3 days after it fires, and the day the bloom is there (Vihaan, 2026-12-06, logbook L-044; the doc was changed from a proposed 4 days to 3 and split into 14 tabs the same day; a 15th tab, "16. Whole procedure", repeats everything as one start-to-finish checklist in 17 stages and adds no new decisions). Items written there as proposals, not decisions: backup rule kept; combined treatment switches to peroxide after 48 h of air if still above the line or rising; upper pH limit = same-alga untreated tank's highest pH + 0.2, held between 8.6 and 9.0; a trial jar decides whether the bloom pulse is scaled. The supply sheet was resized for 14 tanks (boxes 38 to 16, salt 2 bags to 1, water 75 to 40 gal, light bars 16 to 8 as a guess, gang valves 10 to 6, air stones 60 to 26, flask counts 27 and 42) and gained a strainer row and a borrowed volumetric flask row; still to buy is now $976.01 ($246.88 device, $729.13 experiments), replacing $1,250.18 above. `PROCEDURES.md`, `EXECUTION_PLAN.md`, `MATERIALS_LIST.md`, `bench_analysis.py`, the buoy firmware and the procedure diagrams still describe the older plans.

**Measurement plan changed; procedure doc rewritten (2026-12-06, later the same day; DRAFT until Meghana agrees).** Vihaan's decisions (logbook L-045 to L-048), now written into every tab of the procedure doc and into section 9 of draft Amendment 4 in `BENCH_PREREG.md`: (1) the hemocytometer, Sedgewick-Rafter slide and Evans blue are dropped, so there are no routine live-cell counts; (2) the dependent variable is the device fluorometer's daily reading in µg/L, and killing is shown by the regrowth test (treated and untreated samples from the same day in fresh f/2, growth ratio day 7 / day 0, extra reading at day 14); (3) the acetone and spectrophotometer session is only for calibrating the fluorometer, and now also measures its lower limit (blank mean + 3 x spread), which has never been measured; (4) paper chromatography of all 14 tanks before and after treatment is a poster visual, not data; (5) the two treated store-bought tanks start the day the forecast fires; the backup start rule is kept; the arms are named "at forecast", "3 days later", "at bloom". Still proposals: air in 24 h rounds (was 48 h) and the combined cycle (24 h air, one peroxide dose with air off, air back after 24 h, up to 3 rounds). S3 is now a >= 50% cut in the sensor reading at 72 h plus a >= 25% regrowth cut. This reverses the live-cell counts Meghana asked for in Amendment 2, so none of it is in force until she agrees. Not yet updated: the supply sheet (hemocytometer, Sedgewick-Rafter and Evans blue rows; centrifuge, chromatography paper and solvent to add; its still-to-buy total stood at $921.01, not the $976.01 above), `bench_analysis.py` (still count-based), firmware, diagrams.

**Main culture is a store-bought dinoflagellate mix; procedure doc updated (2026-12-06, evening; DRAFT).** Vihaan's decisions (logbook L-050 to L-056), now in 13 of the 15 tabs of the procedure doc and in section 10 of draft Amendment 4 in `BENCH_PREREG.md`: (1) the main tank culture is the Carolina Marine Dinoflagellate Mixture (item 151372; the listing names *Amphidinium*, *Gymnodinium* and *Prorocentrum*; $19.95 seen that day), three bottles planned, not ordered; Sound-collected water (only with Mrs. Brown's written answer) and David's culture are fallbacks to compare with it; "harvested mix" is now "dinoflagellate mix" everywhere; (2) the whole run is at room temperature; (3) combined treatment: air on for the whole episode, peroxide at 0, 24 and 48 h (three doses at most), each only if leftover peroxide is 0.5 mg/L or less; (4) the upper pH limit (same-alga untreated tank's highest pH + 0.2, held between 8.6 and 9.0) is decided; (5) no lower-limit test and no hemocytometer cross-check on calibration day; (6) regrowth tubes are 5 mL into 45 mL; (7) chromatography samples are vacuum-filtered through GF/F with the filtrate poured back, acetone for the extract and as the paper solvent, about 250 mL per sample as an estimate. The doc's Start here tab has a new table of the dinoflagellate sources compared that day (Carolina mixture, Carolina *Prorocentrum* 153300, Ward's *Amphidinium*, bioluminescent cultures, NCMA, and others) with the prices seen. Open: Carolina's reply on exact species, toxins, bottle volume and shipping (email drafted, not sent by Claude); light level; how fast the mix grows; whether the school has a vacuum filter; the SRC answer. The repo notes were brought in line the same evening: `mitigation/PROCEDURES.md` is now a text mirror of the procedure doc (the 36-tank version is in git history), `EXECUTION_PLAN.md` has a "Plan change 2026-12-06" section, `MATERIALS_LIST.md` opens with the current 14-tank list and the dinoflagellate sources compared, and `LAB_SETUP_NOTES.md` has the new decisions and open items. The supply sheet was updated late the same night: a row for the mix (3 bottles at $19.95, $59.85, not bought, shipping not priced); the Sedgewick-Rafter chamber and hemocytometer set to Cut; borrow rows for regrowth tubes, a vacuum filter set, chromatography paper and a hot plate (not priced); still to buy is now $897.05 ($246.88 device, $650.17 experiments), replacing $921.01. The seven procedure diagrams (`src/viz/generate_procedure_diagrams.py`, `figures/lab/procedure/`) were redrawn for the 14-tank plan and placed in the procedure doc for the first time (tabs Start here, 7, 8, 9 and 11); they are drawings of the design and contain no measurements. Not yet updated: `00_CONTROL_LOOP.md`, `bench_analysis.py`, firmware. No bench results yet.

**No blinding; device brief (2026-12-07; DRAFT).** Vihaan decided the bench experiment is not blinded (L-060): vessels
are labelled with their code, alga and treatment, and nobody holds a key. Random bench positions stay. The procedure
(`notes/mitigation/PROCEDURES.md`, doc tabs 2, 7 and 16) and draft Amendment 4 (section 11) say so; it is a stated
limitation, offset only by the readings being sensor numbers. The sensing head is reported built, not calibrated
(L-058). `hardware/DEVICE_BRIEF.md` now lists what the firmware lacks for the 14-tank run (one tank only, no start-time
arms, one relay, no dosing module). The supply sheet has separate nitrate, phosphate and metasilicate rows (Borrow);
still to buy is $867.05. `src/lab/bench_analysis.py`, its tests and templates were rewritten for this plan the same day
(sensor readings only, no counts, no *Artemia*, layouts of 27 / 42 / 14 vessels with plain labels; tanks get
per-tank numbers and no pass or fail; 38 tests pass on synthetic data with `pytest -p no:zarr`). It asks for three
things nobody has measured yet (calibration slopes, expected size order, the peroxide kit's lowest step) and prints
"NOT DEFINED" without them. Points where the draft amendment and the procedure disagree or are silent (S1 when
*Thalassiosira* is cut 20% or more; "slow recovery"; a reading at or below the blank; H3) are not settled.
`00_CONTROL_LOOP.md` has a table of what changed. The school has a vacuum filter (Ms. Dodita's Buchner funnel, L-066); its size, and so the filter size to buy, is not known. Firmware is not updated. No bench results yet.

**Warm-up nitrate from diluted f/2 (2026-12-07; DRAFT).** The seller's f/2 is one bottle holding nitrate, phosphate, trace metals and vitamins, and Algae Research Supply confirmed it does not sell the metals and vitamins separately (L-082 to L-084), so the old rule "add the f/2 metals and vitamins at the normal dose" would have added about 880 µM nitrate, roughly 100 times the 7.1 µM bloom pulse. Vihaan decided (L-085) that a diluted f/2 stock (1 mL in 99 mL distilled water) goes in at 0.1 mL per litre (0.6 mL per 6 L tank), which replaces the warm-up nitrate dose and gives about 0.9 µM N against the 0.7 µM target; warm-up phosphate and silicate and the whole pulse are unchanged. Stated limitation: vitamins and trace metals are at one thousandth of the f/2 dose (sea salt supplies metals but no vitamins, and dinoflagellates often need B12), so if cultures grow poorly in the screens the dose is raised and the added nitrate counted; this assumes the seller's f/2 follows Guillard's formula. It is in `PROCEDURES.md`, `WATER_RECIPE.md` and draft Amendment 4 (section 12), and waits for Ms. Fernandez's check.

**Sensing head in-water check (reported 2026-12-07; not a calibration).** Vihaan reports the head has been in water
(L-062): counts rose linearly as more spinach water was added, and it did not respond to green food dye or milk. The
numbers, date, settings and kind of water are not recorded, so this is an informal check, not a result. One head will
be carried from tank to tank (L-063); how readings are tied to tanks and how the head is rinsed between them is not
decided. No device parts (dosing pumps, dosing module, relay board) are ordered (L-064). There is no oxygen meter yet;
he wants to borrow a multiparameter meter (L-065). Whether the pump test stays before day 0 is undecided.

**Treatment housings (CAD, 2026-12-07; nothing printed or tested).** Air will be switched by a 12 V
valve on each of the 7 air lines, with one big pump (L-076). Printable housings are drawn in
`hardware/treatment_housings/`: a pod for one air valve, a tray with a bottle cup for the one dosing
set, the two in one body, and a holder that clips on the tank rim and keeps the airline and the
dosing hoses in the same place in every tank. They are checked on the computer only, against sizes
from seller pages; no bought part has been measured. The valve they are drawn around (Atlantic
Valves RSC-2-12VDC) is not ordered or tested. This changes no rule, dose or threshold of the experiment.

**Dry run of the housings on the computer (2026-12-07).** `hardware/treatment_housings/simulate.py`
prints each file layer by layer (nothing is laid in mid-air, so no supports), moves each bought part
into its place along a straight path, and finds how far each seller size can be off before the part
stops fitting. Checking every seller size against its page again found two mistakes in the dosing
tray, now fixed: the water hose was drawn too thin for the assumed pump (it needs 5/16 in ID), and
that pump has both hose barbs on one end, so the flow switch moved out of the tray onto the outlet
hose. A real slicer (PrusaSlicer) then warned that two of the holders had a small piece that could
come loose from the print bed; the tube clips were moved to one edge to fix it, which puts the
outlet hose 155 mm in from the rim (airline 130, intake 60). The dry run passes on the final files
and the slicer slices all nine with supports off and no warning: about 1.7 kg of filament and 58
hours of printing for the 14-tank run. For printing, the parts are laid out a full bed at a time
(`make_plates.py`): 6 passes on a 220 mm bed or 5 on a 256 mm bed instead of 28 separate prints.
The first pass is a one-tank fit test (pod, lid, holder, screen) to try the bought parts in before
the rest is printed; all 12 bed files slice with no warning. These counts assume a valve on all
seven air lines; under the partly manual proposal (one valve) the run needs one pod, about 0.8 kg
and 28 hours, so only the fit-test bed is to be printed until that is settled. The dry run uses plain blocks at seller
sizes; it is not a test of any real part. One pod and its lid were emailed to a friend to print on 2026-12-07 (the two parts needed under every plan). After the 2026-12-08 decisions (the peroxide dose goes straight in from the pump tube; one automatic tank) only that pod and lid still match the bench plan: the dosing tray, the hose holders and the intake screen belong to the full dosing module, which is now a later demonstration. Nothing is printed, ordered or measured yet, and no rule, dose or threshold
changed.

**Evening of 2026-12-07: three design proposals, a growth-rate finding, next steps (logbook L-094 to L-096; nothing here is decided except where marked).**
- *PROPOSAL (pending Ms. Fernandez / Meghana), main tank culture.* All three algae combined in every tank: one dinoflagellate (which one is not decided; Vihaan plans to phone Carolina Biological on 12-08 about species, toxins and volume; candidates are *Amphidinium* sp. 153240 and *Gymnodinium* sp. 153260, $10.55 each), plus *Nannochloropsis* and *Thalassiosira*. Ms. Fernandez's reply (L-094, L-095): it "would basically simulate the natural conditions", do batch cultures, and stagger them so there are replacements. Vihaan has not said it is final. If adopted it replaces "Carolina dinoflagellate mix in 10 tanks + 4 side tanks". Background: Carolina's 2012 culturing booklet advises against culturing its mixtures because one or two species take over.
- *PROPOSAL (Claude's suggestion, not chosen), tank layout.* Fewer groups with repeats: 4 untreated; air at the forecast 2; air at the bloom 2; peroxide at the forecast 2; peroxide at the bloom 2; 2 flexible. It drops the 3-days-later arm and the combined treatment. The alternative is to keep the 3 x 3 grid with one tank per cell. Claude checked that no PASS/FAIL rule depends on the 3-days-later arm (Amendment 4 is descriptive and still a draft). What would change: the second sentence of the research question ("does starting earlier help": four tanks in order become three), the written prediction of the order, and the tank tables and diagrams.
- *PROPOSAL (from Ms. Fernandez, as Vihaan reported it), freshwater.* Make two extra tanks freshwater "so we can see if our thing works in freshwater as well". Open: which tanks, which freshwater alga, which treatment, a freshwater medium, its own calibration, the fair forms, and whether the forecast model can run without salinity (`00_CONTROL_LOOP.md` lists salinity as an optional input).
- *FINDING (literature check by a research agent, medium to low confidence; no study matched about 30-55 µmol photons m-2 s-1, 12:12, 20-23 C, air only, low nutrients).* *Nannochloropsis* growth is probably about 0.2-0.4 per day with gentle bubbling and lower in still water, not the 0.8-1.4 per day that `src/sim/method_params.csv` assumes for `mu_small` (a value from *Micromonas*-type data). Going from 2.5 to 10 µg/L chlorophyll would then take about 5-10 days, not 1-2. Claude had told Vihaan earlier that day that a *Nannochloropsis*-dominated tank would bloom in a day or two; that came from the simulation value and is probably wrong. The simulation parameter was NOT changed. Sources and detail: `mitigation/LAB_SETUP_NOTES.md`. No experiment has tested this.
- *FINDING (rough arithmetic, not a measurement).* From a rule of thumb of about 1-2 µg chlorophyll per µmol nitrogen, the bloom pulse of about 7.1 µM N supports roughly 7-14 µg/L, so it may only just reach the 10 µg/L bloom line. The already-planned trial jar (it decides whether the pulse is multiplied) settles this.
- *Next steps (as of that evening; the day-0 date is Claude's estimate, not a decision).* Meet Ms. Dodita the morning of 12-08 (funnel plate size, vacuum type, glass fiber filters, supervision; a Google Doc question list exists); phone Carolina on 12-08; order device parts from the Google Doc "Device Parts List (order 2026-12-08)" ($132.15 before shipping and tax; 8-channel relay board on hold); Ms. Grant can give the materials but the lab space is not settled; a trial jar of the three-algae mix once the dinoflagellate arrives; day 0 on Dec 21 is unlikely and early January is more realistic.

**Code review, 2026-12-08 (no reported number changed; no bench data exist yet).** A cloud review of the unpushed commits and two read-only reviews (device firmware, LIS model code) were run.
- *Bench analysis (`src/lab/bench_analysis.py`), fixed and tested (38 tests pass).* Rows could drop out without a message: regrowth tubes when the blank tube read the same every day, regrowth rows with a mistyped tank code, and tank-log rows with an empty `arm` or `species`. These now count or stop the run. The `event` column accepts the device's labels (`START`, `OFF_FLOOR`, `STOP_MAX_ON`), counts an episode once, and refuses unknown words. H2O2 dosed is "not defined" when a dose row has no volume. A mistyped `--regrowth` path stops the run.
- *One new analysis constant, NOT in the pre-registration (Vihaan to confirm):* `MIN_DETECT_COUNTS = 1/3` count, the smallest value "3 x the blank's spread" may take in the regrowth test. It only matters when the blank tube's spread is under 1/9 count.
- *Model: no leak or label error found.* The 683 rows, 15 events and AUC 0.818 reproduce. `src/deploy/daily_inference.py` purged its training rows twice (training stopped 42 days before the target date, not 21); fixed. It affected live scores only, no evaluation number.
- *Check, not adopted: gust feature with calm days as 0.* `max_gust_3d` is empty when 2 of 3 days had no gust reported (46% of June-September days have none) and is then filled with the training median. Counting those days as 0 m/s gives a 28-day 2023-25 test AUC of 0.828 against 0.818 as reported (validation 0.667 against 0.697; per year 0.803 / 0.973 / 0.600 against 0.818 / 0.962 / 0.493). The difference is far inside the interval for 15 events, validation got worse, and choosing on the test years is not allowed, so the locked model is unchanged. That an empty gust value means a calm day is assumed, not checked (the raw airport files are not on this computer).
- *Firmware:* the review found dosing-safety problems (the `stop` command is not immediate, relay polarity default, the 48-readings-a-day rule). They are being fixed in a separate session and are not recorded here.

**Bench design changes, 2026-12-08 and 2026-12-09 (no experiment has started; no bench data exist).** Details and sources are in `LOGBOOK.md` L-113 to L-132.
- *Dosing (decided, L-113).* The bench run doses peroxide straight into each tank from the pump's thin tube, with ten slow stirs after each dose and the same stirs in every other tank (L-123). No circulation loop on the bench.
- *What "autonomous" means (decided, L-114 to L-117).* The device's rule decides every treatment in every tank. In one tank (air and peroxide) the device also delivers every treatment by itself; a person places the sensing head for the daily reading. In the other tanks a person carries out what the rule says.
- *One reading per day (decided, L-118).* For the tanks, one reading per tank per day is the day's value, with the reading count logged. The forecast model was trained on 48 readings a day; this difference must be stated in the write-up.
- *Firmware (written, not run on a board; L-122, L-125).* Second relay output, a manual stop that acts at once and survives a restart, saved relay polarity, dry demo mode, input checks, rejected bad sensor reads, and a tank mode (`tank on`, `take`). A laptop tool (`src/lab/tank_decisions.py`) runs the same rule for the hand tanks. Compiled for the ESP32 in three builds; tested on a PC only. Not yet decided: whether every tank's forecast uses chlorophyll only.
- *Regrowth detection floor (decided, pre-registered as Amendment 5 before any data).* "3 x the blank's spread" is never taken as less than 1/3 count.
- *Tank size and place (decided 2026-12-09, L-129; draft Amendment 6).* 4 L tanks in place of 6 L, every per-litre setting unchanged; home is the likely place because the school lab is probably not available. Sampled water is replaced with seawater in every tank. Not yet answered by the fair contact: whether the algae may be grown at home, whether the move needs new forms, and whether acetone may be used at home.
- *Species (not settled).* Meghana advised mixing *Nannochloropsis* and *Thalassiosira* (L-124); Ms. Grant advised one species per tank, because the sensor reads total chlorophyll and cannot tell them apart (L-130). Vihaan told Ms. Grant he will use one species per main tank (L-131); Meghana's reply is not in yet. With no dinoflagellate in the plan, aeration has no alga it is expected to affect.
- *Calibration instrument (open).* The school colorimeter stops at 635 nm and cannot read 664 nm. A spectrophotometer covering 630 to 750 nm has not been found.
- *Dose timing (open).* The dosing pump is rated up to 100 mL per minute, so a 3.2 mL dose takes about 2 seconds. A weaker working solution (0.01%, 32 mL per dose) is proposed, not decided.
- *Wording rule (Ms. Grant, L-130).* Results are reported as changes in the sensor reading, not as "kills". Only the regrowth test speaks to whether cells are dead.

**Evening of 2026-12-09 (no experiment has started; no bench data exist).** Details and sources are in `LOGBOOK.md` L-133 to L-146.
- *Thalassiosira stock (started, L-142 to L-146).* The *Thalassiosira weissflogii* culture arrived on 2026-12-09 and three stock jars were started the same night (medium with f/2, silicate added per jar, 50 mL of culture each as planned; amounts actually measured not recorded). This is keeping stock alive; nothing is measured on it for the experiment. The sensing head has not been tried on it, and it will need its own calibration slope.
- *Place and acetone (answered, L-135, L-136).* The fair contact said the algae may be grown at home and acetone may be used at home. This closes the open point in the block above.
- *Tanks (decided, L-137).* 14 tanks, with *Nannochloropsis* as the main target. Proposed and not yet approved by Vihaan: 12 *Nannochloropsis* tanks (3 untreated; 9 treated, as 3 start times x 3 treatments: air and peroxide, air only, peroxide only) and 2 *Thalassiosira* tanks (1 untreated, 1 air). Stated beforehand: air alone is not expected to lower the reading in *Nannochloropsis*. Vihaan's answer (L-147): the layout will change if the dinoflagellates become available, so it stays open until then.
- *Device parts (ordered, L-134, L-141).* Dosing pumps, air valve, relay, check valve; air stones, tubing tees and a salinity refractometer. Nothing has arrived, so no board or valve check has been done.
- *Clock module (firmware written, not run on a board; L-133).* The ESP32 sketch reads a DS3231 clock at start-up so timestamps survive a power cut. Compiled in four builds only.
- *Side test: does aeration lower a dinoflagellate culture? (decided to run, L-139; outside the 14-tank run and outside the pre-registration).*
  - Question: with no dinoflagellate in the tanks, aeration has no alga it is expected to affect. Does bubbling lower the chlorophyll reading of a dinoflagellate culture?
  - Hypothesis: aerated flasks end with a lower sensor reading than still flasks from the same batch. If they do not, air has shown no effect in this project.
  - Independent variable: air (bubbled) or no air. Dependent variable: sensor reading at the end, aerated as a percent of still. Held the same: one culture batch, flask size, medium (f/2 without silicate), light (12 h on), temperature (room), length (7 to 10 days). Three flasks per arm.
  - Cultures: Carolina *Gymnodinium* sp. (153260, main) and *Amphidinium* sp. (153240, backup); the supplier does not identify them below genus (L-102). A question about a species or strain name was sent to the supplier (L-141). Not ordered yet.
  - Limits to state: no forecast and no device are involved; the species is unknown, so published numbers for *Amphidinium carterae* (0.33 to 0.5 per day, Jiang et al. 2021 and Molina-Miras et al. 2022) may not apply; one of those papers shook its flasks at 190 rpm for 20 days and the cells still grew, so air may show nothing in *Amphidinium*; the supplier gave a doubling time of 7 to 10 days (L-104); how the flasks will be read with the tank sensing head is not decided.
  - Results: none.

**2026-12-10 (no experiment has started; no bench data exist).** Details and sources are in `LOGBOOK.md` L-147 to L-156.
- *Stock cultures.* The three *Thalassiosira* jars were swirled; the cells had settled and mixed back evenly (L-150, L-151). The two *Nannochloropsis* bottles looked greener each day and were fed for the first time (L-153). No counts or sensor readings were taken.
- *Light for the dinoflagellate side test.* Target at the flask is about 110 µmol/m²/s, which is about 6,400 lux for a 3000K LED (factor 0.0171 µmol/m²/s per lux). The stock lamp gave about 2,280 lux (L-087). Two clamp lamps and bright white 1600-lumen LED bulbs were bought (L-155, L-156). Not recorded: the bulbs' colour temperature. Not measured yet: lux at the flask with the new lamps.
- *Tank layout.* Still open. Vihaan's answer (L-147) is that it will change if the dinoflagellates are added.
- *Documents.* The repository README was rewritten for outside readers, a `hardware/README.md` was added, and the Narragansett repository's README was rewritten. The old README is kept as `notes/LIS_FINDINGS_ARCHIVE.md`. No result changed.
