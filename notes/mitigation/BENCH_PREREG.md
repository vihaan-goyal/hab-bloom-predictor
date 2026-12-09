# Pre-registration: the bench treatment experiments (aeration and peroxide)

**Written 2026-10-24. Status: written before any tank data. No flask or tank has been inoculated,
and no culture has been counted for an experiment.**

This file fixes, before any data exist, how every bench treatment experiment is judged: the
hypothesis, the one primary endpoint and its formula, the secondary endpoints, the design, the
exclusions, and what counts as PASS, FAIL or INCONCLUSIVE. It uses the same approach as the forecast
tests (`notes/CALENDAR_BASELINE_PREREG.md`, `notes/PROSPECTIVE_2026_PREREG.md`): rules first, data
second, and the result is reported as it comes out.

- **Code:** `src/lab/bench_analysis.py` computes every endpoint and decision below, exactly as
  written here. It was written and tested on made-up data before any real data exist
  (`tests/test_bench_analysis.py`). Data sheets: `src/lab/templates/tank_log.csv` and `regrowth.csv`.
- **Sources:** `EXECUTION_PLAN.md` (§2, §3, §6, §7, §14), `00_CONTROL_LOOP.md`, `01_BUBBLES.md`,
  `03_PEROXIDE_BAG.md`, `PROCEDURES.md`, `LAYER2_SIM_RESULTS.md`. Where they disagree, this file
  follows the newest dated decision and lists the disagreement under "Open questions for Vihaan".
- **`LOOP_PREREG.md`** (planned for Nov 16-25, after the screens) may only fill in the items the
  screens choose by the rules below: the loop culture, the loop dose, `C_ok` from the pilot tanks and
  the tank volume. It cannot change an endpoint, a mark or a decision rule in this file.
- **Changing anything here** after the first flask is inoculated is a protocol change. It is added
  as a dated amendment at the bottom, says why, and the original rule is still reported.

**What this tests and what it does not.** This is a tank-scale test of a warning-and-treatment loop
on non-toxic algae. It does not show that blooms can be prevented in open water. The target setting
is enclosed or semi-enclosed water (harbors, shellfish beds, aquaculture pens, coastal ponds).
Aeration is expected to be the main treatment (Dr. P. Vlahos, UConn, 2026-10-15); peroxide is tested
as a short, acute response only.

---

## Part A. Rules that apply to every experiment

### A1. What is measured

**Primary measure: cell counts, as percent change against each vessel's own start.** Treatments are
judged on the percent change in cells/mL of each flask or tank against its own starting count,
confirmed by microscope counts (Dr. P. Vlahos, 2026-10-15; `EXECUTION_PLAN.md` §14). No µg/L
chlorophyll is needed for any treatment result. Peroxide can dim the chlorophyll glow without
killing cells, so the counts are the proof of a reduction.

**How a count becomes cells/mL** (done in the code, never by hand):

    cells/mL = cells counted ÷ (squares counted × volume of one square in mL) × dilution factor

| Chamber | One square | Used for |
|---|---|---|
| Hemocytometer (Neubauer), large corner square, 400× | 0.1 µL = 1 × 10⁻⁴ mL | *Nannochloropsis* (2-3 µm) |
| Hemocytometer, small central square | 0.004 µL = 4 × 10⁻⁶ mL | *Nannochloropsis* when very dense |
| Sedgewick-Rafter, 1 mm square | 1 µL = 1 × 10⁻³ mL | *Thalassiosira*, *Akashiwo* |

- The dilution factor is (sample + diluent + fixative) ÷ sample; 1 if undiluted.
- **At least 50 cells per sample:** keep counting squares (or the whole chamber) until 50 cells are
  counted. Samples with fewer are kept but flagged in the output (their counting error is above 14%).
- A zero count stays 0 cells/mL. For logarithms, it is replaced by half a cell in the counted volume.
- Two chambers counted for the same vessel and time are averaged.
- Large cells are counted for the mixed peroxide tanks by size: "small" (< 5 µm, *Nannochloropsis*)
  and "large" (*Thalassiosira*).

**Secondary measure: the DIY fluorometer** (LED on − off counts, minus that day's clean-seawater
blank). Every primary endpoint is also computed on fluorometer counts and reported as secondary.
It does not decide anything until the sensor is calibrated (`EXECUTION_PLAN.md` §14). Glow per
cell is reported at each count.

### A2. Effect sizes

- **Percent cut** (screens and peaks). For each vessel, `r = ln(N_t ÷ N_start)`. For a treated arm
  against its control: `cut = 1 − exp(mean r_treated − mean r_control)`. A 50% cut means the treated
  vessels grew to half of what the control vessels grew to, each measured against its own start.
- **The 95% interval** comes from a Welch t-interval on the r values (it does not assume both arms
  have the same spread), converted to the percent scale.
- **Days** (aeration delay) and **survival points** (*Artemia*) use the Welch interval on the raw
  difference in means.
- **Exact permutation p** (one-sided) is printed next to each comparison as a check. With 3 vs 3
  vessels there are only 20 ways to split them, so the smallest possible p is 0.05; it does not
  decide anything.

### A3. How every test is decided

Each effect hypothesis has a **mark** (the effect it claims, e.g. a 50% cut).

| Decision | Rule |
|---|---|
| **PASS** | the estimate reaches the mark **and** the lower end of the 95% interval is above zero (the effect is real) |
| **FAIL** | the upper end of the 95% interval is below the mark (the data rule out an effect as large as claimed) |
| **INCONCLUSIVE** | anything else (with 3 vessels per arm the interval is often too wide to decide) |

Also printed for every PASS: whether the whole interval clears the mark (lower end ≥ mark). That is
the stricter reading the Layer 2 simulation called "the honest interval". With n = 3, a result can be
"consistent but underpowered", and it is reported that way.

**Safety checks (non-inferiority).** For *Artemia* survival, treated minus control, in percentage
points, with a margin of −20 points (`PROCEDURES.md` P5):
- **PASS (safe):** the lower end of the 95% interval is above −20;
- **FAIL:** the estimate is below −20;
- **INCONCLUSIVE:** otherwise. Safety is then **not** claimed.

The screens' go/no-go *Artemia* gates use the point estimate only (survival more than 20 points below
control fails), as `PROCEDURES.md` P5 already says.

### A4. Multiplicity: one primary per experiment

- There are **four primary hypotheses**, one per experiment: S1 (aeration screen), S3 (peroxide
  screen), H1-delay (aeration loop) and H1a (peroxide loop). Each answers a different question and
  decides a different thing. Each is tested once at the 95% level. A PASS needs the interval to
  exclude zero, which is a one-sided 2.5% test. If all four treatments truly did nothing, the chance
  that at least one passes by luck is at most about 10%. That is stated in the write-up.
- **Fixed sequence:** the key secondary of each loop run (H1b for peroxide; H1-delay B vs C for
  aeration) is tested only if that run's primary PASSES. Otherwise it is reported as "NOT TESTED".
- **Every other secondary** is printed with its unadjusted interval, labelled "secondary", and
  cannot turn a failed or inconclusive primary into a claim.
- **Safety (H2 and the gates) is not adjusted:** any FAIL counts.

### A5. Randomisation

- `python src/lab/bench_analysis.py layout --experiment <name> --seed <setup date as YYYYMMDD>` gives
  every vessel a neutral code (e.g. `AL07`) and a random shelf position. The seed is the setup date,
  written in the design log, so anyone can re-create the layout.
- Arms are mixed across the shelf and the light bank, so no arm sits in the brightest or warmest spot.
- The inoculum for each experiment comes from one mixed culture, split into all vessels, with the
  same starting count (P2, P4).

### A6. Blinding (where it can be done)

- **The person who counts cells does not know the arms.** Vessels carry only their neutral code. The
  code → arm key is kept by the other team member (or the Direct Supervisor). Counting is done from
  phone photos in ImageJ, by sample code, where possible.
- **The treatments themselves cannot be hidden:** bubbles are visible, and the pump is audible. The
  fluorometer and the alerter log are automatic, so they need no blinding.
- **Exclusions are decided before the arms are revealed** whenever the cause is visible without the
  key (contamination, a broken vessel).

### A7. Exclusions (fixed now; never based on the result)

A vessel is excluded from the main ("per-protocol") analysis only for one of these reasons. Each is
logged with its reason in the `excluded` and `exclusion_reason` columns.

| Reason | Rule | Checked by |
|---|---|---|
| Contamination | foreign cells > 10% of the cells seen, or grazers (ciliates, rotifers) seen, in **2 counts in a row** | code (from `foreign_cells`, `grazers_seen`) |
| Crash before treatment (loop runs) | any count before nutrients-in (day 21) below 10% of the vessel's day-0 count | code |
| Dose error (peroxide screen) | the first peroxide reading after dosing is outside 50-150% of the planned dose | code |
| Airflow error (aeration screen, low and high arms) | measured airflow > 25% off target on 2 checks in a row during the 48 h ON | code |
| Equipment failure | the vessel did not get its assigned treatment for > 12 h (pump, relay, air line), or the wrong dose went in | logged by hand |
| Lost vessel | spilled, broken, more than 10% of the volume lost, or wrong culture inoculated | logged by hand |

- **Not exclusions:** a safety stop, the floor OFF rule, `MAX_ON`, a crash *after* treatment starts,
  or a tank that does not bloom. These are outcomes, and the tank stays in its arm (like
  "intention to treat").
- **Both analyses are reported:** per-protocol (exclusions applied; this is the main one) and
  all-vessels (nothing excluded). The code prints every primary or safety decision that changes
  between the two.
- **Too few vessels:** if exclusions leave fewer than 2 vessels in an arm, that comparison is
  INCONCLUSIVE.

### A8. Validity checks (they exclude nobody, but can make a result INCONCLUSIVE)

- **Screen control crashed:** if the control arm's geometric-mean N_t ÷ N_start at the endpoint time
  is below 0.5, that species' comparison is INCONCLUSIVE.
- **No bloom in the loop:** if arm A's geometric-mean peak ÷ warm-up level is below 2, there was no
  bloom to treat, and H1a, H1b and H1-delay are INCONCLUSIVE for that run.
- **Pilot:** `C_ok` comes from the 2 pilot tanks. With no pilot data, the loop endpoints that need
  `C_ok` cannot be computed.

### A9. Stopping and safety rules (already in the plan; repeated here so they cannot drift)

- **Emergency OFF in that tank at any time:** DO < 4 mg/L; pH below 7.6 or above the pH ceiling (rule below); H₂O₂ residual
  > 2.8 mg/L (no more pulses this episode); *Artemia* survival more than 20 points below control.
- **Aeration's own limits:** water more than 2 °C above the untreated control (pump heat);
  evaporation over 5% of the volume (top up with fresh water).
- **Peroxide:** a new pulse only if the residual is ≤ 0.5 mg/L; at most 3 pulses per episode.
- **Floor OFF (H4):** a treated tank reading below 80% of its warm-up mean on 2 days in a row is
  switched OFF (not used in arm D).
- **Go rule:** a screen that fails its *Artemia* gate stops that method's loop run.
- Every stop is logged as an event and reported. The tank stays in the analysis.

### A10. Reported whatever the outcome

- Every vessel's raw counts, fluorometer readings, pH, temperature, DO and peroxide.
- Every exclusion with its reason, and both analysis sets.
- Every hypothesis, including the ones that FAIL or are INCONCLUSIVE, with its interval.
- Every safety stop, floor OFF, `MAX_ON`, skipped pulse, refill and human intervention.
- Treatment used (hours ON, ON episodes, mg of H₂O₂) and which trigger switched each tank ON
  (model, rule, reactive, forced).
- The fluorometer version of every primary endpoint, and glow per cell.

---

## Part B. The experiments

### B1. Aeration screen (S1)

| | |
|---|---|
| **Hypothesis S1** | At 0.6 L/min per litre (300 mL/min into 500 mL), the dinoflagellate *Akashiwo sanguinea* has ≥ 30% fewer cells after 48 h than the still control, and the diatom *Thalassiosira* is not reduced |
| **Design** | 500 mL cultures in 1 L flasks. 4 arms (still; gentle, a few bubbles per second as the CO₂ control; low 25 mL/min; high 300 mL/min) × 3 species (*Nannochloropsis*, *Thalassiosira*, *Akashiwo*) × n = 3 = **36 flasks**. Bubbling for 48 h, then OFF and 48 h of regrowth |
| **Counts** | 0, 24, 48, 72 and 96 h (± 4 h). pH and temperature in every flask daily; airflow checked daily; dawn DO in the high and still arms after 48 h |
| **Primary endpoint** | S1a: % cut in *Akashiwo* cells at 48 h, high vs still, `1 − exp(mean r_high − mean r_still)` with `r = ln(N_48h ÷ N_0h)`. Mark **30%**. S1b: the same for *Thalassiosira*; "not reduced" = point estimate of the cut **< 20%** |
| **Decision** | **S1 PASS** = S1a PASSES and S1b is below 20%. **S1 FAIL** = S1a FAILS, or the *Thalassiosira* cut is ≥ 20%. Otherwise INCONCLUSIVE |
| **Secondary** | high vs gentle (separates stirring from CO₂), and low vs still, for every species; *Nannochloropsis* high vs still (no mark); regrowth after OFF (days for each bubbled arm to reach the still arm's 48 h count, "> 2 days" if not reached by 96 h); pH and dawn-DO differences, high minus still; the fluorometer version of S1a; *Artemia* 24 h in high vs still water (gate, if run); cell shape under the microscope (broken or intact) |
| **What it decides** | The aeration loop culture is *Akashiwo* unless S1a FAILS. If it fails, the culture is the species with the largest point-estimate cut at 48 h (high vs still), and if no species shows any cut, *Akashiwo* anyway (`EXECUTION_PLAN.md` §10: run it and report the delay result honestly) |
| **Expected** | Unknown, which is why it is a screen. Sung & Gobler (2026) saw 21-63% cuts in a different dinoflagellate (*Margalefidinium*). Sullivan & Swift (2003) found some dinoflagellates unaffected or helped by stirring. Diatoms may be helped |

### B2. Peroxide screen (S3), including the size test (H5)

| | |
|---|---|
| **Hypothesis S3 (primary)** | Three daily 0.8 mg/L H₂O₂ pulses (the loop dose, each only if the residual is ≤ 0.5 mg/L) cut *Nannochloropsis* cells by ≥ 50% at 72 h against the untreated control, **and** *Artemia* survival in that water is within 20 points of control at both 24 h and 96 h |
| **Design** | 200 mL in 250 mL flasks. H₂O₂ 0, 0.8, 1.6, 3.2, 6.4 mg/L × 3 species × n = 3 (45); 3-pulse arm, *Nannochloropsis* (3); sodium percarbonate at 0.8 mg/L H₂O₂ × 3 species (9); sodium carbonate ~2.0 mg/L, *Nannochloropsis* (3). **60 flasks.** Doses through the 0.1% working solution (P6) |
| **Counts and readings** | Cells at 0, 24 and 72 h (hemocytometer at 400× for *Nannochloropsis*, Sedgewick-Rafter for the others). H₂O₂ with the low-range kit at 0 (15 min after dosing), 1, 4 and 24 h, and before each pulse |
| **Artemia** | Water drawn 1 h after the last dose (3-pulse arm: after the third pulse at 48 h; single-dose arms and control: 1 h after dosing), 10 nauplii per 10 mL, 3 wells per flask; survivors at 24 h and 96 h |
| **Primary endpoint** | % cut at 72 h, 3-pulse vs control, *Nannochloropsis*: `1 − exp(mean r_pulse − mean r_ctrl)`, `r = ln(N_72h ÷ N_0h)`. Mark **50%**. Gate: survival (3-pulse minus control) ≥ −20 points at 24 h and at 96 h |
| **Decision** | **S3 PASS** = the cut PASSES and both gates pass. **S3 FAIL** = the cut FAILS, or a gate fails. Otherwise INCONCLUSIVE |
| **Secondary** | (a) replication of the source: one 1.6 mg/L dose, *Nannochloropsis* cut at 24 h, mark 50%, with *Thalassiosira* and *Akashiwo* "spared" (point cut < 20%); (b) a single 0.8 mg/L dose at 24 h and 72 h ("transient" if the 72 h cut is smaller than the 24 h cut); (c) 3 × 0.8 against a single 1.6 at 72 h; (d) percarbonate against liquid H₂O₂ at 0.8 mg/L, each species, 72 h; (e) sodium carbonate against control: a cut ≥ 20% means part of percarbonate's effect is from carbonate and pH; (f) the fluorometer version of the primary (expected to over-state the cut, because peroxide dims the glow) |
| **H5 (secondary): sensitivity falls with cell size** | At 24 h, the % cut ranks *Nannochloropsis* > *Thalassiosira* > *Akashiwo*. **PASS:** the ranking holds at ≥ 3 of the 4 doses (0.8, 1.6, 3.2, 6.4) **and** both larger species have a point cut < 20% at 0.8 mg/L. **FAIL:** it holds at ≤ 1 dose. Otherwise INCONCLUSIVE. Stated limit: with one species per size, cell size and taxon cannot be separated |
| **What it decides** | Loop dose: 3 × 0.8 mg/L if S3 PASSES. Otherwise the lowest dose ≤ 2.8 mg/L that cuts *Nannochloropsis* ≥ 50% at 72 h and passes both *Artemia* gates, which can only be the single 1.6 mg/L dose. If none qualifies, the loop runs at 0.8 mg/L anyway and is reported (H1a is then expected to fail). A failed *Artemia* gate at the loop dose stops the peroxide loop run (go rule) |
| **Expected** | Randhawa et al. 2012: 24 h EC50 0.91 mg/L for ~2 µm cells, which suggests ≥ 50% at 1.6 mg/L and a smaller, transient cut at 0.8 mg/L. *Nannochloropsis* was never tested in our sources, so a miss is a real result about that species |

### B3. Peroxide half-life (added from the Vlahos call, 2026-10-15)

| | |
|---|---|
| **Question** | How fast does H₂O₂ disappear in our seawater, with and without algae? (Reported; no pass mark) |
| **Design** | Plain Sound-matched seawater with no algae: liquid H₂O₂ at 0.8 mg/L (3 flasks) and sodium percarbonate at the same H₂O₂ dose (3 flasks; this is also the percarbonate content check in `PROCEDURES.md` S3 step 1). Also every dosed screen flask (B2), from its 0, 1, 4 and 24 h readings |
| **Endpoint** | Per flask, a straight-line fit of ln(residual) against time over 0-24 h, using readings above the kit's lowest step (0.1 mg/L, see open questions) and at least 3 of them: half-life = ln 2 ÷ decay rate. Per group: geometric mean with a 95% t-interval |
| **Design check** | A 0.8 mg/L pulse falls to ≤ 0.5 mg/L within 24 h only if the half-life is ≤ 35.4 h. If it is longer, daily pulses would be skipped by the re-dose rule. That is reported as a design finding |
| **Expected** | 2.4-14.4 h, the range used in the Layer 2 simulation (`src/sim/method_params.csv`, < 10 h in coastal water); faster with algae and bacteria than in plain seawater |

### B4. Aeration loop run

| | |
|---|---|
| **Hypothesis H1-delay (primary)** | Forecast-triggered aeration (arm B) holds the bloom below `C_ok` for more days than untreated tanks (arm A) |
| **Design** | Tanks (4-10 L, volume fixed in `LOOP_PREREG.md`), the culture chosen by S1. Arms A untreated, B forecast loop, C reactive (ON when the count passes 50% of the expected peak), D false alarm (no nutrients, forced ON on day 21, floor off), **n = 4 each** (decided 2026-10-24), plus 2 pilot tanks: 18 tanks per loop experiment. Warm-up days 0-21, nutrients-in on day 21 (A-C), bloom phase days 21-40, cool-down days 40-45. Air at 0.6 L/min per litre, X = 48 h, `MAX_ON` 192 h per episode, bench trigger p ≥ 0.45 with the rule trigger and handover (`00_CONTROL_LOOP.md`) |
| **Counts** | Every 2 days, and daily around each ON and OFF. Fluorometer, pH, temperature and DO daily |
| **`C_ok`** | 50% of the mean pilot peak, in cells/mL (each pilot tank's highest count, averaged). Fixed from the pilots before nutrients-in |
| **Primary endpoint** | For each tank, the number of days from day 21 to day 40 (20 days) on which its count is below `C_ok`. Counts between count days are filled in by straight-line interpolation of ln(count). A tank with more than 2 uncovered days gets no value. Effect: mean days(B) − mean days(A), Welch 95% interval. Mark **2 days** (one X) |
| **Decision** | A3 rule with mark 2 days. INCONCLUSIVE if arm A did not bloom (A8) |
| **Key secondary** | H1-delay B vs C, same rule, tested only if the primary PASSES |
| **Secondary** | H1a (peak ÷ warm-up level, B vs A, % cut, mark 50%); H1b (B vs C on the peak, mark 0); the day of the peak in each arm; H2-B (*Artemia* in B vs A); the fluorometer versions of H1a and H1-delay |
| **H2 (safety)** | *Artemia* 24 h survival in tank water at each re-measure. Per tank, the worst assay between day 21 and day 45. D minus A in points, A3 safety rule (margin −20) |
| **H3 (reported)** | For each B tank, days from its last OFF until the count is back above `C_ok` ("more than N days" if not by day 45). For aeration it sets how often the device would re-run |
| **H4 (secondary)** | The warm-up mean is each tank's mean count from day 14 to day 21. **PASS** if arm B's 3-tank mean count ÷ warm-up mean never falls below 0.80 on any count day from 21 to 45, **and** arm B's mean daytime DO on each day stays at or above its warm-up mean minus 0.5 mg/L (kit resolution). Otherwise FAIL |
| **Reported** | Hours ON and ON episodes (reruns) per tank in B, C and D; safety stops; human interventions per tank per week; which trigger switched each tank ON |
| **Expected (Layer 2, chlorophyll not cells)** | Aeration mostly delays the bloom: a 25% peak cut [9, 48], B reaching `MAX_ON` in 99% of runs, the peak about 8 days later in the earlier run. H1-delay itself was not simulated for aeration, so there is no numeric expectation |

### B5. Peroxide loop run

| | |
|---|---|
| **Hypothesis H1a (primary)** | Forecast-triggered 0.8 mg/L peroxide pulses (arm B) cut the small-cell bloom peak by ≥ 50% compared with untreated tanks (arm A) |
| **Design** | As B4, with *Nannochloropsis* mixed with *Thalassiosira* (or the culture S3 points to), the dose chosen by S3, X = 24 h per pulse, `MAX_ON` 3 pulses, re-dose only if the residual is ≤ 0.5 mg/L. Residual measured before each pulse |
| **Counts** | As B4, counted by size: small (*Nannochloropsis*) and large (*Thalassiosira*) |
| **Primary endpoint** | Per tank, `r = ln(highest small-cell count from day 21 to day 45 ÷ warm-up mean (days 14-21))`. Effect: `1 − exp(mean r_B − mean r_A)`, Welch 95% interval. Mark **50%** |
| **Decision** | A3 rule with mark 50%. INCONCLUSIVE if arm A did not bloom |
| **Key secondary** | H1b: B's peak lower than reactive C's, `1 − exp(mean r_B − mean r_C)`, mark 0 (B simply better). Tested only if H1a PASSES |
| **Secondary** | H1-delay (days below `C_ok`, B − A); H5 in the tank (the large-cell peak cut, B vs A, set beside the small-cell cut: H5 expects small ≫ large); the fluorometer versions; H2-B |
| **H2 (safety)** | As B4, but at both 24 h **and** 96 h (delayed deaths); both must PASS to claim the false alarm was safe |
| **H3, H4, reported** | As B4, plus mg of H₂O₂ dosed per tank and skipped pulses |
| **Expected (Layer 2, chlorophyll not cells)** | B cuts the peak 74% [57, 83]; the 95% interval clears 50% in 80% of simulated runs with 3 tanks per arm (92% with 4). Reactive C cuts 24%. B − A days below `C_ok` +9.7 [6.7, 15]. False-alarm harm 0% |

---

## Part C. Summary

| Experiment | Hypothesis | Role | Endpoint (cells) | Mark | PASS / FAIL |
|---|---|---|---|---|---|
| Aeration screen | S1 | **primary** | *Akashiwo* % cut at 48 h, high vs still; *Thalassiosira* cut < 20% | 30% | A3 on *Akashiwo* and the diatom spared / A3 FAIL or diatom cut ≥ 20% |
| Peroxide screen | S3 | **primary** | *Nannochloropsis* % cut at 72 h, 3 × 0.8 vs control; *Artemia* gate at 24 h and 96 h | 50%; −20 points | A3 on the cut and both gates / A3 FAIL or a gate fails |
| Peroxide screen | H5 | secondary | ranking of % cuts by size at 24 h | ranking at ≥ 3 of 4 doses | ≥ 3 doses and both large species spared at 0.8 / ≤ 1 dose |
| Half-life | (none) | reported | H₂O₂ half-life, h | none | reported; > 35.4 h flagged |
| Aeration loop | H1-delay | **primary** | days below `C_ok`, days 21-40, B − A | 2 days | A3 |
| Aeration loop | H1-delay B vs C | key secondary | same, B − C | 2 days | A3, only if the primary PASSES |
| Peroxide loop | H1a | **primary** | small-cell peak ÷ warm-up, B vs A, % cut | 50% | A3 |
| Peroxide loop | H1b | key secondary | same, B vs C | 0 | A3, only if H1a PASSES |
| Both loops | H2 | safety | *Artemia* survival, D − A, worst assay | −20 points | lower end > −20 / estimate < −20 |
| Both loops | H4 | secondary | B lowest mean count ÷ warm-up; daytime DO | 0.80; −0.5 mg/L | both hold / either fails |
| Both loops | H3 | reported | days from last OFF back above `C_ok` | none | reported |

---

## Open questions for Vihaan

These are places where the existing notes disagree, or where a number had to be chosen for this
file. Each is decided as written above unless you change it **before the first flask is
inoculated** (then add a dated amendment).

1. **How strict is PASS?** Here PASS = the estimate reaches the mark and the interval excludes zero.
   The stricter reading (the whole interval clears the mark, Layer 2's "honest interval") is printed
   too. Which one is the headline? With n = 3, the strict one passes only ~80% of the time even if
   peroxide works as simulated.
2. **H1-delay mark of 2 days.** The plan only says "interval of B − A above 0". I added a 2-day mark
   (one X) so that a no-effect result can FAIL instead of always being INCONCLUSIVE. Keep it?
3. **H1b mark of 0.** As written ("B's cut is larger than C's"). Layer 2 also showed a 20-point margin
   (not pre-registered). Keep 0?
4. **pH limit: DECIDED 2026-10-24 (Vihaan) — measure it, by a rule fixed now.** A dense bloom raises pH
   by itself (photosynthesis uses up CO₂), so a fixed 8.6 could stop treatment because of the bloom, not
   the treatment. The rule:
   - **Measure:** log pH daily in the untreated pilot tanks through warm-up and bloom, and before and after
     every treatment in the flask screens (aeration, peroxide, percarbonate, carbonate control). Reported,
     not tested.
   - **Set:** pH ceiling = highest pH reached by the untreated pilot tanks + 0.2, **never below 8.6 and
     never above 9.0** (above 9, pH alone inhibits algae and would confound the result). The lower limit
     stays 7.6.
   - **When:** fixed from the pilots before the first loop tank gets nutrients (day 21), written in
     `LOOP_PREREG.md`, and used as the controller's `--ph-max` for both methods. Until then 8.6.
     `bench_analysis.py` computes it (`ph_ceiling`) and applies it to the safety checks.
   - This replaces both the 7.6-8.6 rule and the 9.0 in `03_PEROXIDE_BAG.md` / `PROCEDURES.md` for the
     loop runs.
5. **Cells, not chlorophyll, as the primary measure.** This follows the newest decision (Vlahos,
   2026-10-15, written 2026-10-18). The older files (`EXECUTION_PLAN.md` §2 and §3,
   `00_CONTROL_LOOP.md`) still say "peak chlorophyll (and cell count)" with `C_ok` in µg/L. The
   controller still switches on the fluorometer in its own units; the analysis's `C_ok` is in
   cells/mL, set from the same pilot tanks. OK?
6. **Peroxide loop primary = small cells only** (*Nannochloropsis*), not the total, because the large
   diatom is meant to be spared. OK?
7. **Your research plan (`forms/RESEARCH_PLAN_REGISTRATION.md`)** still lists the old species
   (*Skeletonema*, *T. weissflogii*, *Phaeodactylum*, *P. micans*, *P. triestinum*, *Micromonas*), "4
   species" in the aeration screen, and peroxide counts at 24, 48 and 72 h. The panel became the three
   bought cultures on 2026-10-11. You may want to update it yourself (and check whether the SRC needs
   to know).
8. **H₂O₂ reading times.** `03_PEROXIDE_BAG.md` says 1, 4, 12 and 24 h; `PROCEDURES.md` S3 and the
   Vlahos advice say 0, 1, 4 and 24 h. I followed 0, 1, 4, 24 h (a 12 h reading, if taken, is used in
   the fit).
9. **The kit's lowest step.** The half-life fit ignores readings ≤ 0.1 mg/L. That is a placeholder:
   replace it with your kit's real lowest step before the screen.
10. **Half-life flasks.** Liquid H₂O₂ in plain seawater (3 flasks) is new. The percarbonate check
    (3 flasks) was already planned. Are 6 extra flasks OK?
11. ***Artemia* in the aeration screen.** `EXECUTION_PLAN.md` §2 lists a 24 h *Artemia* check for
    bubbles, but `PROCEDURES.md` S1 does not include it. It is a gate here only if it is run. Run it?
12. **Warm-up window.** "Warm-up mean" is fixed here as days 14-21. The alerter's `warm` setting
    should use the same window.
13. **Script name.** `EXECUTION_PLAN.md` §4 and `PROCEDURES.md` say the loop runs are analysed with
    `src/lab/analyze_lab.py`. That is the Phase 11 clay script. The bench uses `bench_analysis.py`.
14. **Tanks per arm: DECIDED 2026-10-24, 4 per arm** for both loop experiments (Vihaan). With 4, the simulated peroxide effect clears the 50% mark in 92% of runs instead of 80%.
    The flask screens stay at n = 3.
15. **Counting at tank densities.** At about 10⁴ cells/mL, 4 hemocytometer squares hold only about
    4 cells. The 50-cell minimum means counting many more squares, using the Sedgewick-Rafter slide
    for large cells, or concentrating the sample (letting it settle). Try this on the pilot tanks.

## Amendments

### Amendment 1 (2026-11-30, Vihaan): smaller core screens; the cut arms become optional add-ons

**Written before any flask or tank has been inoculated and before any screen data exist.** Reason:
bench space and daily workload at Westhill. The original rules are kept for the add-ons.

**Core screens (run in all cases):**
- **Aeration screen (B1): 3 arms × 3 species × n = 3 = 27 flasks**: still, gentle, high. The **low**
  arm (25 mL/min) moves to the add-ons. S1 (high vs still, *Akashiwo* and *Thalassiosira*) and its
  decision rule are unchanged. The secondary "high vs gentle" stays; "low vs still" becomes add-on only.
- **Peroxide screen (B2): 39 flasks**: H₂O₂ 0, 0.8, 1.6 and 3.2 mg/L × 3 species × n = 3 (36) + the
  3-pulse arm on *Nannochloropsis* (3). Moved to the add-ons: the **6.4 mg/L** dose (9), the **sodium
  percarbonate** arm (9) and the **sodium carbonate** control (3). S3 (primary), its gates and the
  "What it decides" rule are unchanged (6.4 mg/L was already above the 2.8 mg/L ceiling for the loop).
  Secondaries (d) percarbonate vs H₂O₂ and (e) carbonate control become add-on only.
- **H5 with three doses (core):** the ranking *Nannochloropsis* > *Thalassiosira* > *Akashiwo* is
  checked at 0.8, 1.6 and 3.2 mg/L. **PASS:** it holds at all 3 doses **and** both larger species have
  a point cut < 20% at 0.8 mg/L. **FAIL:** it holds at ≤ 1 dose. Otherwise INCONCLUSIVE. (If the
  6.4 mg/L add-on is run, the original 4-dose rule is used instead and reported.)
- **Half-life (B3), core: 3 flasks** of liquid H₂O₂ at 0.8 mg/L in plain seawater, plus every dosed
  screen flask. The 3 percarbonate half-life flasks (and the percarbonate content check) move to the
  add-ons with the percarbonate arm.
- Total core flasks: 27 × 1 L and 42 × 250 mL (39 screen + 3 half-life). The two screens run one
  after the other.

**Optional add-ons (run only if time, space and materials allow):**

| Add-on | Flasks | Answers |
|---|---|---|
| Aeration low arm (25 mL/min) × 3 species × 3 | 9 × 1 L | low vs still (dose-response for bubbling) |
| H₂O₂ 6.4 mg/L × 3 species × 3 | 9 × 250 mL | top of the dose ladder; 4-dose H5 |
| Sodium percarbonate (0.8 mg/L H₂O₂) × 3 species × 3, + 3 half-life flasks | 12 × 250 mL | does the real pond-algaecide product act like liquid H₂O₂? |
| Sodium carbonate control (~2.0 mg/L) × *Nannochloropsis* × 3 | 3 × 250 mL | is any percarbonate effect from carbonate and pH? (only with the percarbonate arm) |

Rules for the add-ons:
- **Decided before the core screen starts, never after seeing its results.** Each add-on is either run
  alongside its core screen (same inoculum, same day, randomised together) or not at all; the choice
  is logged in the design log with the date.
- If run, an add-on is analysed exactly as the original pre-registration says and reported as
  **secondary**. An add-on can never change S1, S3 or a loop decision.
- The carbonate control is run only together with the percarbonate arm.
- If an add-on is not run, the write-up says so and why (space and time), and lists its question as
  future work.
- **To do before the first screen:** update `src/lab/bench_analysis.py` (`LAYOUTS`, the 3-dose H5
  rule, and optional add-on arms) to match this amendment, and re-run its tests.

### Amendment 2 (2026-12-01, Vihaan; DRAFT until Meghana Fernandez reviews it): sensors daily, live-cell counts before and after, regrowth as the final viability test

**Written before any flask or tank has been inoculated and before any screen data exist.** Reason:
advice from the Adult Sponsor (Meghana Fernandez, 2026-12-01). (1) Sensor readings alone can give the
wrong answer, so they need to be confirmed with cell counts. (2) Counts must tell live cells from
dead ones, especially at full bloom when cells clump. (3) The bloom must be called "down" with the
same measure that triggered the treatment, so it can be graphed on one axis. This also replaces the
every-2-days tank counts (about 830 counts) with about 400 counts in total.

**1. Live-cell counts (all experiments).**
- Every cell count is a **live-cell count**: a fresh sample is stained with **Evans blue**. Dead cells
  take up the dye and live cells stay clear. Live cells/mL is computed only from clear cells. Dead
  cells/mL is reported too.
- **Limit (revised 2026-12-02):** Evans blue only shows membrane damage. A cell with a damaged
  membrane can still recover, and a stressed cell with an intact membrane may never divide again. So
  an Evans blue count is a fast "intact-membrane" count, **not** the final test of whether cells are
  alive. The final test is the **regrowth assay** in section 5.
- The stain concentration and incubation time come from a published phytoplankton protocol. They go
  into `PROCEDURES.md` before the first screen and are checked once on a heat-killed sample, which
  must stain ≥ 95% blue, and on a live culture.
- Counts are done on fresh samples only. Lugol's preservation is **not** used, because it kills all
  cells. Each chamber is photographed by phone through the microscope and counted later in ImageJ,
  blind to the arms (A6).
- **Clumps:** before loading the chamber, the sample is mixed by pipetting gently up and down 10
  times. If cells still overlap too much to count, the sample is diluted and the dilution factor is
  used (A1). Each cell that can be seen in a clump is counted. If clumps hide cells that cannot be
  counted in more than 20% of the cells seen, the sample is flagged (`clumped = 1`). It is kept and
  reported, and the code prints every decision that changes when flagged samples are dropped.
- The 50-cell minimum (A1) stays.

**2. Loop runs (B4, B5): the sensor is the one measure; counts confirm it.**
- **One measure for everything:** the fluorometer reading (LED on − off counts, minus that day's
  clean-seawater blank), taken daily in every tank. It triggers treatment, switches treatment OFF,
  sets `C_ok`, and is the y-axis of every loop graph. Each tank is compared only with its own
  warm-up level or with the pilot tanks, so no µg/L calibration is needed for a decision. (This
  replaces the A1 line "It does not decide anything until the sensor is calibrated" for the loop
  runs. The calibration is still done and reported.) DO and temperature are read daily in every tank
  as supporting sensors and feed the forecast, as before.
- **The trigger is unchanged:** forecast p ≥ 0.45 from the tank's sensors, with the rule trigger and
  the handover rule (`00_CONTROL_LOOP.md`). **The OFF rule now uses the fluorometer for both methods**,
  peroxide included (it used counts before). The confirmation counts below guard against peroxide
  dimming the glow without killing cells.
- **`C_ok`** = 50% of the mean pilot peak **fluorometer reading** (each pilot tank's highest daily
  reading, averaged). It is fixed from the pilots before nutrients-in.
- **Warm-up mean** = each tank's mean daily fluorometer reading from day 14 to day 21.
- **Count schedule (live cells):**

| Tanks | Counted |
|---|---|
| All tanks | day 0, day 21 (before nutrients-in), day 40 (end of the bloom phase) |
| Treated tanks (B, C, D) | the day each ON episode starts, **before** treatment; the day each episode ends, **after** treatment (OFF or `MAX_ON`) |
| Untreated tanks (A) | on the day arm B's first tank switches ON, and on the day arm B's last tank ends its first episode (matched control days) |
| Pilot tanks | every 2 days through their bloom, to make the fluorometer-to-live-cell line that gives the graphs a second axis in cells/mL (reported, not tested) |

- **New primary endpoints (same marks and A3 rule):**
  - **H1-delay (aeration):** days from day 21 to day 40 with the tank's fluorometer reading below
    `C_ok`, from daily readings (no interpolation needed). A tank missing more than 2 daily readings
    gets no value. Mark **2 days**.
  - **H1a (peroxide):** per tank, `r = ln(highest fluorometer reading from day 21 to day 45 ÷ warm-up
    mean)`, cut `1 − exp(mean r_B − mean r_A)`. Mark **50%**.
- **Confirmation by regrowth (revised 2026-12-02; decided now, applied to each loop's primary):**
  - At the end of each B tank's first episode, that tank and the matched A tank (same day) each get
    a regrowth assay (section 5). Confirmation cut = the **regrowth cut**, B vs A.
  - **Peroxide: CONFIRMED** if the regrowth cut's point estimate is **≥ 25%** (half the mark).
    **Aeration: CONFIRMED** if it is **> 0** (B's sample regrows to less than A's).
  - **Headline:** a primary that PASSES on the sensor and is CONFIRMED is reported as **PASS**. A
    sensor PASS that is **not** confirmed is reported as **INCONCLUSIVE** ("sensor effect not
    confirmed by regrowth"), with both numbers shown. A FAIL or INCONCLUSIVE on the sensor stays
    as it is; regrowth cannot rescue it.
  - The Evans blue version (`r_c = ln(live count at the end of the first episode ÷ live count on
    day 21)`, B vs A) is still computed and reported as a secondary, so the two viability measures
    can be compared. It no longer decides anything.
- **Secondary endpoints that used counts** (H1b, B vs C, H3, H4, H5 in the tank) are now computed on
  the fluorometer. Their count versions are reported only where the schedule above gives the counts
  (for example, the day-21 vs day-40 change). H4 also keeps its daytime-DO part, unchanged.
- **Peroxide by cell size:** the small vs large live-cell counts (*Nannochloropsis* vs
  *Thalassiosira*) are taken at the scheduled counts. The 5 µm size-fractionated fluorometer reading
  (`03_PEROXIDE_BAG.md`) is taken on the same days.
- **Exclusion "crash before treatment" (A7)** now uses the day-21 count against the day-0 count.

**3. Screens (B1, B2): already count before and after; now live cells.**
- **Aeration screen:** live counts at **0 h (before), 48 h (end of bubbling) and 96 h (end of
  regrowth)**. The 24 h and 72 h counts are dropped. S1 (48 h) is unchanged. Regrowth after OFF is
  now from the daily fluorometer readings (the day each bubbled arm's reading reaches the still
  arm's 48 h reading), with the 96 h count as the check.
- **Peroxide screen:** live counts at 0, 24 and 72 h, unchanged, because S3 (72 h), secondary (a)
  and H5 (24 h) need them. Because the counts are now live counts, a cell that peroxide bleached but
  did not kill is no longer counted as a cut.

**4. Not changed:** the hypotheses, the marks, the arms, n = 4 tanks per arm, the safety rules
(A9), *Artemia* (H2), blinding, randomisation, and Amendment 1.

**5. Regrowth assay: the final viability test (added 2026-12-02, before any inoculation).**
Reason: the Adult Sponsor pointed out that Evans blue enters any cell with a damaged membrane, so it
cannot show on its own whether a cell is dead. The test that matters for a bloom is whether the cells
can still divide. So a sample is moved into fresh medium and watched to see how much it regrows.
- **Method:** mix the vessel (10 gentle inversions), take **1.0 mL**, and add it to **49 mL** of
  fresh f/2 medium in artificial seawater (a 1:50 dilution) in a clean, labelled vessel. All
  regrowth vessels are the same type, sit together under the culture light and temperature, and are
  placed in random order. Vessels are coded so the reader is blind to the arm (A6).
- **Readout:** fluorometer reading (LED on − off counts) in each regrowth vessel on **days 0, 2, 4
  and 7**, minus the reading of a vessel of fresh medium only (the blank) taken the same day.
- **Number used:** `F7` = the blank-subtracted day-7 reading. A reading at or below the detection
  limit (blank mean + 3 SD of the blank, from its 4 readings) is set to the detection limit and
  counted as **"no regrowth"**.
- **Regrowth cut** (treated vs its control, same form as the other cuts):
  `1 − exp(mean ln F7,treated − mean ln F7,control)`. Because every sample gets the same 1:50
  transfer and the same 7 days, a lower `F7` means fewer cells were still able to divide. The day 0,
  2 and 4 readings are reported as regrowth curves and are not tested.
- **Where it is used:**
  - **Peroxide screen (B2):** every flask in the S3 comparison (3-pulse and control,
    *Nannochloropsis*) gets a regrowth assay from its **72 h** sample. **S3 also needs** a regrowth
    cut of **≥ 25%** (point estimate). If the Evans blue cut PASSES but the regrowth cut is below
    25%, S3 is INCONCLUSIVE ("cells bleached or damaged, not killed"). The other peroxide flasks get a
    regrowth assay too, reported and not tested.
  - **Aeration screen (B1):** no extra assay. Its 48 h to 96 h regrowth after bubbling stops already
    measures recovery.
  - **Loop runs (B4, B5):** the confirmation rule in section 2.
- **Checks on the assay itself:** each batch of regrowth vessels includes one **heat-killed** sample
  (must show no regrowth) and one sample from an **untreated** culture (must reach at least 4 times
  its day-0 reading by day 7). If either check fails, every regrowth result from that batch is
  INCONCLUSIVE and is not used to decide anything.
- **Leftover peroxide:** the 1:50 transfer cuts any peroxide left in a sample at least 50-fold (for
  example 0.8 mg/L becomes 0.016 mg/L), and by 72 h most of the dose has broken down. The H₂O₂ strip
  reading at the time of sampling is recorded so a carry-over effect can be checked.
- **Extra work:** about 30 vessels in the peroxide screen and about 16 per loop run (4 B tanks + 4
  matched A tanks per method, plus the checks), each read 4 times. These are fluorometer readings,
  not counts, so the count total below does not change.

**Rough count total:** screens about 81 (aeration) + 117 (peroxide) ≈ 200. Loop runs about 90 per
experiment plus about 20 per pair of pilot tanks ≈ 220. **About 400 live counts in total.**

**To do before the first screen:** add the Evans blue protocol and the regrowth assay (section 5)
to `PROCEDURES.md`, and add the regrowth vessels and extra f/2 medium to the materials list. Update
`src/lab/bench_analysis.py` (live/dead columns, the `clumped` flag, fluorometer-based loop
endpoints, the regrowth cut and its assay checks, the regrowth-based confirmation rule) and re-run
its tests. Bring
`00_CONTROL_LOOP.md` (peroxide OFF rule) in line with this amendment. Open question 5 is settled
by this amendment for the loop runs: the sensor decides, and counts confirm.

### Amendment 3 (2026-12-05, Vihaan; DRAFT until Meghana Fernandez reviews the wording): the brine shrimp (*Artemia*) safety test is removed

**Written before any experimental flask or tank has been inoculated and before any screen data
exist.** (A *Nannochloropsis* stock culture was started at home on 2026-12-05; it is stock
maintenance, not an experimental vessel, and nothing is measured on it for a hypothesis. See
`notes/LOGBOOK.md` L-010, L-020.) Reason: the Adult Sponsor (Meghana Fernandez) said to remove the
brine shrimp safety test (reported by Vihaan, 2026-12-05; logbook L-028).

**1. Removed everywhere.** No *Artemia* are hatched and no survival assay is run in any screen or
tank run. This removes: the *Artemia* row of B2; the survival-point effect size (A2) and the safety
non-inferiority check (A3) as far as they apply to *Artemia*; the *Artemia* emergency-OFF line and
the "Go rule" in A9; H2-B in B4 and B5; open question 11.

**2. S3 (peroxide screen, primary) now has two parts,** both needed for a PASS: three daily
0.8 mg/L pulses cut live *Nannochloropsis* by ≥ 50% at 72 h (A3 rule), **and** the regrowth cut is
≥ 25% (Amendment 2). The *Artemia* gates at 24 h and 96 h are no longer part of S3.

**3. Loop dose rule (B2 "What it decides").** 3 × 0.8 mg/L if S3 PASSES. Otherwise the lowest
single dose ≤ 2.8 mg/L that cuts *Nannochloropsis* ≥ 50% at 72 h, which can only be the single
1.6 mg/L dose. If none qualifies, the loop runs
at 0.8 mg/L anyway and is reported. No screen result now stops a loop run.

**4. H2 (safety of a false alarm) is not tested.** It was defined only by *Artemia* survival, so
with the assay gone there is no H2 result in either loop run. The project makes **no claim that the
treatments are safe for animals or other non-target life**. Arm D (false alarm) stays in both
runs, n = 4, unchanged: it still gives hours ON, the floor check, and pH, DO and algae readings
under a treatment that was not needed, which are reported as descriptive results.

**5. Not changed:** S1, H1-delay, H1a, H1b, H3, H4, H5, the marks, the arms, n = 4 per arm, the
other stopping rules in A9 (DO, pH, peroxide residual, temperature, evaporation, floor OFF),
blinding, randomisation, and Amendments 1 and 2.

**6. To do before the first screen:** take the *Artemia* endpoints out of
`src/lab/bench_analysis.py` and its tests; update `PROCEDURES.md`, `EXECUTION_PLAN.md`,
`MATERIALS_LIST.md` and `00_CONTROL_LOOP.md`, which still describe the assay.

### Amendment 4 (2026-12-06, Vihaan and Meghana Fernandez; DRAFT, NOT IN FORCE: open items in section 8 must be filled and the wording reviewed first): one 14-tank run on harvested algae replaces the two 18-tank loop runs

**Written before any experimental flask or tank has been inoculated and before any screen data
exist.** Source: design reported by Vihaan in chat on 2026-12-06 as worked out with Meghana
Fernandez (logbook L-033 to L-041). Not in force until (a) the science fair SRC has answered, in
writing, whether algae collected from a waterway may be cultured under this plan (Vihaan said they
will email Mrs. Brown; nothing is collected before her answer), and (b) section 8 is filled in.

**1. Species.** *Akashiwo sanguinea* is dropped (L-030). The main tank culture is algae harvested
from a real waterway, strained through mesh to remove grazers, with every tank filled from one mixed
batch. If harvested algae cannot be obtained, the fallback is a big-celled culture from "David"
(species not recorded). *Nannochloropsis* and *Thalassiosira* are kept for two side tanks each.

**2. Tanks (14).** Replaces the arms A-D, n = 4, and the pilots of B4 and B5.

| Tanks | Culture | Treatment start | Treatment |
|---|---|---|---|
| 1 | Harvested | never | untreated |
| 1 | *Nannochloropsis* | never | untreated |
| 1 | *Thalassiosira* | never | untreated |
| 3 | Harvested | at-forecast arm (was "7-day") | air + peroxide; air; peroxide |
| 3 | Harvested | 3-days-later arm (was "3-day") | air + peroxide; air; peroxide |
| 3 | Harvested | at-bloom arm (was "0-day") | air + peroxide; air; peroxide |
| 1 | *Nannochloropsis* | the day the forecast fires (Vihaan, L-048) | peroxide |
| 1 | *Thalassiosira* | the day the forecast fires (Vihaan, L-048) | air |

Any extra tanks become extra untreated controls, added three at a time (one per culture). No pilot
tanks. The old arm D (false alarm, no nutrients) is removed.

**3. Trigger.** The device's forecast firing is the start signal for all three arms. 7-day arm:
treatment starts the day the forecast fires. 3-day arm: 3 days after it fires, or the day the
tank crosses 10 µg/L if that comes first (Vihaan, 2026-12-06: "a couple days after it fires (like
three days afte)"; logbook L-044). 0-day arm: the day the tank's chlorophyll first exceeds 10 µg/L, the threshold the forecast
model was trained on. The backup rule of `00_CONTROL_LOOP.md` carries over unchanged
(Vihaan, 2026-12-06, L-048: "Keep the backup"). The arms are renamed "at forecast", "3 days later"
and "at bloom" (L-048); "7-day", "3-day" and "0-day" below mean the same arms. The forecast's realised lead time (days from firing to the tank
crossing 10 µg/L) is reported for every tank.

**4. After the start, every treated tank follows the same ON/OFF rules** (MAX_ON, re-trigger, floor
OFF, A9 stops). Hours ON and peroxide doses per tank are reported, because earlier arms can use more
treatment.

**5. Calibration is now required, not optional.** The 10 µg/L threshold needs the acetone
extraction and spectrophotometer calibration finished before day 0, done on the harvested culture
as well as on *Nannochloropsis*.

**6. Analysis: descriptive only.** With one tank per cell there is no interval and no PASS / FAIL.
H1-delay, H1a and H1b are reported as the ordering of untreated, 0-day, 3-day and 7-day tanks within
each treatment, and of the three treatments within each arm. The two side tanks are each compared
with the untreated tank of the same culture; each culture gets one treatment only, so no claim is
made about which treatment suits which alga (the screens address that). The write-up says "in this
one run". H2 stays untested (Amendment 3); H3 and H4 are reported per tank.

**7. Predictions to write here before day 0:** what the harvested culture contains (microscope, day
of collection), and, if it is mostly diatoms, that air alone is expected to make little or no
difference.

**8. Open, to fill before this amendment is in force:** Meghana's agreement to everything dated
2026-12-06 in sections 3 and 9 (the 3-day wait, the side-tank start, the backup rule, 24 h air
rounds, the combined cycle, and above all dropping the live-cell counts she asked for in
Amendment 2); the combined treatment's exact numbers; the fluorometer's lower limit (not measured);
the chromatography solvent (must go on Form 3), centrifuge, sample volume and acetone volume;
whether the bloom pulse is scaled so untreated tanks clearly pass 10 µg/L, and the day-0 starting
amount; collection site and date; the SRC answer. The device firmware tracks one tank and has no
arm offsets, and `bench_analysis.py` still expects cell counts and the old tank plan; both must be
updated before the run.

**9. Measurement and treatment-cycle changes (Vihaan, 2026-12-06, logbook L-045 to L-048; DRAFT,
needs Meghana).** These replace the parts of Amendment 2 that rest on live-cell counts.

- **No routine cell counts.** The hemocytometer, Sedgewick-Rafter slide and Evans blue are dropped
  (L-047). The fluorometer reading, converted to µg/L, is the primary measure in the screens and
  the tanks. The microscope is used only to look (what is in the harvested mix, grazers, whether
  cells look whole).
- **Screens.** The percent cut of A2 is computed on fluorometer readings (end / start, treated
  against control). S3 is: three daily 0.8 mg/L doses cut the *Nannochloropsis* reading by >= 50%
  at 72 h, AND the regrowth cut is >= 25%. A sensor cut without the regrowth cut is INCONCLUSIVE
  and reported as "bleached or damaged, not killed". Vessels are started equal by adding the same
  measured volume from one mixed culture.
- **Crash rule (tanks).** Day-21 reading under 10% of the day-0 reading, or unreadable.
- **Regrowth test.** A treated sample and an untreated sample taken the same day go into fresh
  f/2; the statistic is the growth ratio (day-7 reading / day-0 reading), treated against
  untreated. Day 7 decides; a day-14 reading is added and reported as slow recovery if growth
  appears only then. Tubes at room temperature. Heat-killed and blank tubes as before. If the
  fluorometer cannot read a 1 mL in 49 mL tube, every tube uses 5 mL in 45 mL, fixed before the
  first screen. A negative is worded "no regrowth within 7 days".
- **Calibration day additions.** Dilution steps down to 3, 1, 0.3 and 0.1%; 10 blank reads; lower
  limit = blank mean + 3 x blank spread, converted to µg/L. Optional cross-check (not confirmed by
  Vihaan): hemocytometer counts and OD750 on the same series. The spectrophotometer has no other
  role.
- **Paper chromatography, all 14 tanks, as a poster visual only** (L-046, L-048). Two samples per
  tank (before the first episode and when it ends; untreated tanks on the days of the first and
  last treated tank of the same alga). Not a measurement and never used for any rule. Each sample
  is replaced with the same volume of nutrient-free seawater, and planned samples do not count
  toward the A7 "lost more than 10% of its water" exclusion (Claude's wording; Vihaan has not been
  asked about the replacement rule in so many words). Sample volume not set; 250 to 500 mL is
  Claude's rough estimate.
- **Air in 24 h rounds** (was 48 h), eight rounds = MAX_ON 192 h (proposal; Vihaan objected to 48 h,
  L-046).
- **Combined treatment (proposal).** 24 h air; if still above 10 µg/L or rising, air off and one
  peroxide dose (0.5 mg/L residual check first); air back on after 24 h; up to 3 rounds; air back
  on at once if DO < 5 mg/L. The dose stays 0.8 mg/L each time.

**10. Main culture and later changes (Vihaan, 2026-12-06, logbook L-050 to L-055; DRAFT, written
before any experimental vessel is inoculated).** Where this section differs from sections 1 to 9,
this section is the current draft.

- **Main culture.** The main tank culture is a store-bought mix, Carolina Marine Dinoflagellate
  Mixture (item 151372; the listing names *Amphidinium*, *Gymnodinium* and *Prorocentrum*; $19.95
  seen 2026-12-06), replacing "harvested" in sections 1, 2, 5 and 7. Plan: three bottles. Not
  ordered. The exact species, whether any makes toxins, and the volume per bottle have been asked
  of Carolina and are not answered; the species go on the fair forms before the order. Sound
  water (only with Mrs. Brown's written answer) and David's culture are fallbacks, to be compared
  with the mix if he can get them. The culture is called the "dinoflagellate mix".
- **Temperature.** The whole run is at room temperature.
- **Combined treatment.** Air stays on for the whole episode; peroxide is dosed at 0, 24 and 48 h
  (three doses at most), each dose given only if the leftover peroxide is 0.5 mg/L or less. This
  replaces the air-off cycle proposed in section 9.
- **Upper pH limit.** The same-alga untreated tank's highest pH + 0.2, held between 8.6 and 9.0
  (decided; was a proposal).
- **Calibration day.** No lower-limit test and no hemocytometer cross-check (both removed from
  section 9).
- **Regrowth tubes.** 5 mL of sample into 45 mL of fresh f/2.
- **Chromatography.** Each sample is vacuum-filtered through GF/F and the filtrate is poured back
  into its tank, which replaces the nutrient-free seawater top-up of section 9. Acetone is used for
  the extract and as the paper solvent. About 250 mL per sample is an estimate, not set.
- **Open.** Carolina's answers (species, toxins, bottle volume, shipping address); the light
  level; how fast the mix grows; the size of the school's Buchner funnel (the school has one: Ms. Dodita, 2026-12-07, L-066); the SRC answer;
  Ms. Fernandez's check of the diluted f/2 warm-up dose (section 12).

**11. No blinding (Vihaan, 2026-12-07, logbook L-060; DRAFT, written before any vessel is
inoculated).** Section A6 and every later mention of blinding (the regrowth assay, the tank run) are
removed. Vessels are labelled with their code, alga and treatment, and no key is held by a second
person. Reason given: a blinded design is more than a high-school experiment needs. What limits the
bias that blinding guarded against: the primary readings are sensor numbers, not judgements.
Unchanged: random bench positions from the dated seed (A5), the pre-set exclusion rules, and the
rule that every reading is recorded. Exclusions are no longer decided "before the arms are
revealed"; each exclusion and its reason is written down the day it is made. This is a stated
limitation in the write-up.

**12. Warm-up nitrate from diluted f/2 (Vihaan, 2026-12-07, logbook L-085; DRAFT, written before any vessel is
inoculated; pending Ms. Fernandez's check).** The seller's f/2 is one bottle with nitrate, phosphate, trace
metals and vitamins, and the seller said it does not sell the metals and vitamins separately (L-082 to L-084), so
adding "the f/2 trace metals and vitamins at the normal f/2 dose" is not possible: at 1 mL/L the bottle would add
about 880 µM nitrate, roughly 100 times the 7.1 µM bloom pulse. New rule: a diluted f/2 stock (1 mL f/2 in 99 mL
distilled water) is added at 0.1 mL per litre of experiment seawater (2.0 mL per 20 L batch; 0.6 mL per 6 L tank),
f/2 at one thousandth strength. It replaces the warm-up nitrate dose (0.20 mL nitrate stock per 20 L; 0.06 mL per
6 L tank) and gives about 0.9 µM N against the 0.7 µM target. Warm-up phosphate and silicate and the whole bloom
pulse are unchanged; the nitrate stock is still used for the pulse. Stock cultures still grow in normal f/2 (f/20
for the last transfer). Stated limitation: vitamins and trace metals are at one thousandth of the f/2 dose (sea
salt supplies metals but no vitamins; dinoflagellates often need B12). If cultures grow poorly in the screens, the
dose is raised and the added nitrate counted. This assumes the seller's f/2 follows Guillard's standard formula.

**13. Open items added 2026-12-07, evening (logbook L-094 to L-096; nothing here is decided; added to the open
lists of sections 8 and 10, existing text not changed).**

- **Proposals still open, pending Ms. Fernandez / Meghana.** (1) All three algae combined in every tank (one
  dinoflagellate, not yet chosen, plus *Nannochloropsis* and *Thalassiosira*); Ms. Fernandez's reply was that it
  "would basically simulate the natural conditions", with batch cultures staggered so there are replacements;
  Vihaan has not said it is final. (2) Claude's suggested layout, not chosen: 4 untreated; air at the forecast 2;
  air at the bloom 2; peroxide at the forecast 2; peroxide at the bloom 2; 2 flexible, which drops the
  3-days-later arm and the combined treatment (the alternative is the 3 x 3 grid with one tank per cell). (3) Two
  extra freshwater tanks (Ms. Fernandez, as Vihaan reported it), with the alga, treatment, medium, calibration,
  fair forms and the salinity-free forecast question all open.
- **If any of (1) to (3) is adopted,** it changes section 2 (the tank table) and the main culture of section 10,
  and with it the ordering in section 6, the written prediction of the order, and the tank tables and diagrams.
  Claude checked on 2026-12-07 that no PASS / FAIL rule depends on the 3-days-later arm, because this amendment
  makes the tank run descriptive and is still a draft.
- **Bloom pulse size (FINDING, rough).** Claude's arithmetic from a rule of thumb of about 1-2 µg chlorophyll per
  µmol nitrogen is that the 7.1 µM N pulse supports roughly 7-14 µg/L, so it may only just reach 10 µg/L. A
  literature check the same day also put *Nannochloropsis* growth at about 0.2-0.4 per day in these conditions
  (see `LAB_SETUP_NOTES.md`). Both bear on whether the pulse is scaled (section 8); the planned trial jar decides it.

### Amendment 5 (2026-12-08, Vihaan; before any tank or regrowth data exist): a smallest value for the regrowth detection limit

**What changes.** Amendment 2 sets the regrowth detection limit at the blank tube's mean + 3 x the blank's
spread. If the blank tube reads the same on every day, its spread is zero, the limit sits on the blank itself,
and a tube that did not regrow has no defined growth ratio. Such tubes then dropped out of the S3 regrowth
comparison, which removed exactly the tubes where the peroxide worked best. From now on, "3 x the blank's
spread" is never taken as less than **1/3 count** (`MIN_DETECT_COUNTS` in `src/lab/bench_analysis.py`).

**Why 1/3 count.** A logged reading is the mean of 3 whole-count readings, so 1/3 count is the smallest step a
logged reading can take.

**When it matters.** Only when the blank's spread is under 1/9 count. In every other case the limit is the
Amendment 2 rule, unchanged.

**How it was found.** A code review on 2026-12-08 (logbook L-118 and L-120). No tank or regrowth data existed
on that date, so the choice could not have been made to favour a result. If the smallest value ever takes
effect, the report must say so and name the batch it applied to (the analysis script does not print
this yet; to add before the first regrowth batch).

**What does not change.** The 25% regrowth cut, the day-7 decision, the day-14 slow-recovery check, the
heat-killed and blank tubes, and every other rule in Amendments 1 to 4.

### Amendment 6 (2026-12-09, Vihaan; DRAFT until Meghana Fernandez reviews it and Mrs. Brown answers; before any tank data exist): 4 L tanks, a likely move home, and sampled water replaced with seawater

**Written before any experimental flask or tank has been inoculated and before any screen or tank data exist.**
Source: Vihaan in chat on 2026-12-09 (logbook L-128, L-129). **Not in force** until (a) Meghana Fernandez has
reviewed it, and (b) Mrs. Brown, the fair contact, has answered in writing on the change of location and on a
hazardous chemical (acetone) at home. The standing rule stays: nothing is collected before her written answer.

**What changes.**

1. **Tank volume: 4 L, not 6 L.** Every tank of the 14-tank run holds 4 L of Sound-matched water. This
   supersedes `LOOP_PREREG.md` section 1 (6 L, fixed 2026-11-29), which is left as written. 4 L is inside the
   4-10 L range of B4.
2. **Location: most likely at home.** Vihaan, 2026-12-09: there is "a really good chance" the school lab will not
   be available, and school is still being tried. Who said so, and why: not recorded. One procedure
   (`PROCEDURES.md`, updated the same day) is written to work in either place.
3. **Sampled water is replaced.** Water taken out of a tank for a sample and not poured back is replaced the same
   day with the same volume of fresh seawater at salinity 27.5. The rule is the same in every tank, untreated
   tanks included, and every top-up is logged (tank, mL, date). Evaporation is still topped up with distilled
   water (A9). Vihaan's idea, 2026-12-09. The chromatography filtrate is still poured back into its tank
   (Amendment 4, section 10), so this covers the other samples: regrowth samples, peroxide kit tests and
   microscope drops. Not decided: whether the top-up water carries the warm-up nutrients, as the seawater
   batches do, or is plain salt water.

**What follows from 4 L (arithmetic only; no rule changes).**

| Setting | 6 L tank | 4 L tank |
|---|---|---|
| Air, 0.6 L/min per litre | 3.6 L/min | 0.6 × 4 = **2.4 L/min** per aerated tank (7 tanks: about 17 L/min) |
| Peroxide dose, 0.8 mg/L | 4.8 mg = 4.8 mL of 0.1% | 0.8 × 4 = 3.2 mg = **3.2 mL of 0.1%**; seconds per dose = 3.2 mL ÷ the measured pump rate |
| Diluted f/2 (warm-up nitrate), 0.1 mL per litre | 0.6 mL | 0.1 × 4 = 0.4 mL |
| Warm-up phosphate stock, 1.08 mL per 10 L | 0.65 mL | 1.08 × 0.4 = 0.43 mL |
| Warm-up silicate stock, 0.32 mL per 10 L | 0.19 mL | 0.32 × 0.4 = 0.13 mL |
| Pulse nitrate stock, 1.02 mL per 10 L | 0.61 mL | 1.02 × 0.4 = 0.41 mL |
| Pulse phosphate stock, 1.01 mL per 10 L | 0.61 mL | 1.01 × 0.4 = 0.40 mL |
| Pulse silicate stock, 4.98 mL per 10 L | 2.99 mL | 4.98 × 0.4 = 1.99 mL |
| Seawater for the 14 tanks | 84 L | 14 × 4 = 56 L, plus spare |
| `volume_L` in the tank log | 6 | 4 |

The per-10 L values are from `WATER_RECIPE.md`. The warm-up nutrients go into the seawater batch, so the warm-up
rows are what a 4 L fill carries. If the bloom pulse is multiplied by the trial-jar factor (Amendment 4,
section 8), the 4 L values are multiplied by the same factor.

**Why.** The school lab is probably not available, and 14 tanks of 4 L are easier to keep at home: 56 L and about
125 lb of water in place of 84 L and about 185 lb (the procedure's figures). Every setting is per litre, so the
tank size was always a practical choice. `LOOP_PREREG.md` section 1 said the same when it chose 6 L over 10 L.

**Checked: does any PASS / FAIL rule depend on the absolute volume? None found** (Claude, 2026-12-09, by reading
this file, `LOOP_PREREG.md` and `PROCEDURES.md`).
- The tank run has no PASS / FAIL under Amendment 4 (section 6; still a draft). Under the original B4 and B5 the
  tank endpoints are days below `C_ok` and peak ÷ warm-up mean, which are counts of days and ratios, and B4
  allows 4-10 L.
- The screens (S1, S3, H5, half-life) are the only experiments that keep PASS / FAIL. They use 500 mL and 200 mL
  flasks, which do not change.
- Every dose, trigger and stop is a concentration, a rate per litre or a ratio: 0.6 L/min per litre, 0.8 mg/L,
  the 0.5 mg/L re-dose check, the 2.8 mg/L stop, the 10 µg/L bloom line, p ≥ 0.45, DO 4 mg/L, the pH limits,
  80% of the warm-up mean.
- The two rules written as a percent of the volume scale with it: A7 "more than 10% of the volume lost" is now
  400 mL (was 600 mL), and A9 "evaporation over 5% of the volume" is now 200 mL (was 300 mL).
- The regrowth test (5 mL into 45 mL) and its limits (Amendments 2 and 5) do not use the tank volume.
- The reported mg of H₂O₂ is dose × `volume_L`, read from the tank log by `bench_analysis.py`, so it follows the
  logged 4.
- The dosing pump test (`PROCEDURES.md` section 10; not a rule of this file) passes on concentrations: 0.8 ± 0.2
  mg/L at the far corner by 15 minutes, and under 5 mg/L where the dose went in at 5 minutes. The marks are
  unchanged. The test is run in a 4 L tank with the 3.2 mL dose.

**Limits that come with a smaller tank, stated now.**
- Sampling takes a larger share of the water: about 15% over 45 days against about 10% at 6 L (the procedure's
  estimate, first made for the older sampling plan). Rule 3 restores the volume, but the top-up water has no
  algae, so each top-up dilutes the tank by the fraction replaced (10 mL in 4 L is 0.25%). A tank that gives
  more samples is diluted slightly more than one that gives fewer. The total replaced in each tank is reported.
- A chromatography sample (volume not set; about 250 mL is the estimate) is about 6% of a 4 L tank, against
  about 4% of 6 L. The filtrate goes back but the algae on the filter do not. Every tank gives the same two
  samples.
- 3.2 mL is a smaller dose for the pump to deliver. Whether the pump delivers it accurately is what the pump
  test checks. That test has not been run.
- The water is shallower. Whether the sensing head and the air stone sit fully under water at 4 L depends on the
  box, which is not bought.
- The Layer 2 simulation assumed 10 L tanks (already stated in `LOOP_PREREG.md` section 1).

**What does not change.** Every per-litre dose and rate, every trigger, stop, threshold and mark, the 14 tanks
and their arms, the 45-day schedule, the screens, the regrowth test, the exclusions, and Amendments 1 to 5.

**Open, to settle before this amendment is in force.** Meghana Fernandez's review. Mrs. Brown's written answer on
the change of location and on acetone at home (neither has been given). The calibration, which Amendment 4
section 5 requires before day 0: the school colorimeter stops at 635 nm (L-128), so a spectrophotometer covering
630-750 nm has to be borrowed (not found), and where the acetone steps are done (at home if cleared, otherwise a
lab) is not settled. Whether the top-up water carries the warm-up nutrients. The research plan on file, which
names Westhill as the location.

**To do before day 0.** Log `volume_L` = 4. The tank log has no column for replaced water: use `notes` or add a
column. Measure the pump rate and set the seconds per dose for 3.2 mL. Bring the files that still state the 6 L
numbers in line: `WATER_RECIPE.md` (update note), `LAB_SETUP_NOTES.md`, `EXECUTION_PLAN.md`, `00_CONTROL_LOOP.md`,
`MATERIALS_LIST.md`, `notes/SCIENTIFIC_METHOD.md`, the tank diagram (`src/viz/generate_procedure_diagrams.py`),
the treatment-housing dry run (`hardware/treatment_housings/simulate.py`, `LITRES = 6.0`), and the made-up logs
in the tests. `bench_analysis.py` and `tank_decisions.py` need no change for the volume.
