# Project brief: an autonomous, forecast-triggered algal bloom system

Prepared 2026-11-14 for an assistant helping Vihaan Goyal fill out an application. Every fact and
number comes from the project's own notes, result files and forms. Nothing here is estimated.

---

## 0. Read this first: how to use the brief

**What you are helping with.** Vihaan will give you an application's prompts and word limits. Use
this brief for the facts. Ask Vihaan for anything in section 16 (personal details the brief does
not hold).

**Use only the numbers in section 9.** The project re-audited itself several times, so older drafts,
slides and emails contain numbers that are now withdrawn. Section 9 lists the current values and
the withdrawn ones.

**Wording rules.** These come from the project's mentors and its own audits. Please keep to them in
every answer.

1. Never say the project prevents blooms in open water or in Long Island Sound. Treatment is only
   for enclosed or semi-enclosed water: aquaculture pens, hatchery tanks, gated basins, coastal ponds.
2. Never say the device is field-ready or deployed. It is a bench prototype that has not been in
   open water.
3. The model forecasts **elevated chlorophyll** (a daily mean above 10 µg/L). It does not identify
   species or toxins. Say "algal bloom", not "harmful algal bloom detected".
4. **No treatment experiment has been run yet.** Treatment is designed, simulated and pre-registered.
   Do not describe treatment results.
5. The device is **not yet calibrated to µg/L** and has not issued a real forecast from its own
   sensor.
6. Lead with the Narragansett Bay model. Long Island Sound is the motivating chapter, and its honest
   result is that boat data no longer beats a calendar.
7. Do not call the model "better" than NOAA or other operational forecasts. The accurate framing is
   "a different question, with a stricter evaluation".
8. Negative results are part of the project and are reported as they came out. Include them where
   a prompt asks about challenges, rigor or what was learned.
9. Before the 2026 Long Island Sound result goes into anything public, Vihaan should check the
   agreement with Dr. O'Donnell (section 12), who asked that his student publish 2026 observations
   first.

**Documents Vihaan writes personally.** The CSEF/ISEF research plan, abstract and poster are
Vihaan's own writing. For those, supply facts and feedback only.

**AI use is disclosed** on the science-fair forms (section 13). Keep any answer about tools or
independent work consistent with that disclosure.

---

## 1. Summary

**Registered title (CSEF):** An Autonomous Forecast-Triggered System for Early Algal Bloom Disruption.

**One sentence.** A low-cost sensor buoy that forecasts algal blooms about a week ahead from its own
daily measurements, sends a warning, and can switch on a mild treatment early, for enclosed coastal
water.

**One paragraph.** Coastal managers find algal blooms by sampling on a fixed schedule, so they
usually act after a bloom is visible. This project asks whether a bloom can be forecast early
enough to act on, and what it takes to do that autonomously. It has three parts. (1) A forecast
model: trained on Narragansett Bay's public 15-minute sensor record, it predicts whether chlorophyll
will exceed 10 µg/L within 7 days, beats a calendar forecast in all 9 test years, and works without
retraining at 74 other public sensor sites. (2) A device: an ESP32 microcontroller that runs the
same model on the chip, with a 3D-printed underwater chlorophyll sensor built for this project.
(3) A treatment loop: rules that switch aeration or low-dose hydrogen peroxide on and off from the
forecast, simulated and pre-registered, with tank tests still to come. An earlier model on Long
Island Sound boat data showed why daily sensors are needed: with visits every two to three weeks,
the forecast no longer beats a calendar.

**Where it stands (2026-11-14).** The forecasting work is finished and audited. The device runs the
model and its sensing head responds linearly to chlorophyll on the bench, but is not yet calibrated
to µg/L. The first algae culture arrives about Nov 19. No treatment experiment has started.

---

## 2. People and setting

| Who | Role |
|---|---|
| **Vihaan Goyal** | Student researcher. Junior (2026-27) at Westhill High School, Stamford, Connecticut. Began the project in May 2026 (first commit 2026-05-19) |
| Olivia Breiner | Project partner; copied on outreach emails. **Confirm with Vihaan how to describe her role on each application** (the CSEF research plan is written in the first person singular) |
| Meghana Fernandez (M.S. Microbiology) | Adult sponsor and Direct Supervisor. Bench work is at Bi-Cultural Hebrew Academy, Stamford |
| Westhill High School | CSEF entry is through the school. Science head: Ms. Carly Grant. A Westhill teacher with a GIS background registered the project spot and submitted the mini-grant (confirm the name with Vihaan) |
| School counselor | Rejected the clay design on environmental grounds (Sept 24), and agreed the aeration-and-peroxide plan (Oct 1). (Correction 2026-11-28, from Vihaan: the suggestion to add a tangible device came from Meghana Fernandez, not the counselor) |
| Outside experts | CT DEEP, UConn, the Interstate Environmental Commission, EPA (section 12) |

All data are public monitoring records or Vihaan's own bench measurements.

---

## 3. The problem

- Algal blooms in coastal water cause low oxygen, fish kills and shellfish closures.
- Monitoring programs sample on a fixed schedule. In Long Island Sound, Connecticut's boat visits
  each station roughly every 2-3 weeks.
- In Narragansett Bay's 15-minute record, the median bloom lasts 4 days and builds in about 3. A
  boat on a 3-week rotation mostly misses the start.
- So the questions are: can blooms be forecast early enough to act, what data does that need, and
  can a cheap autonomous device do the sensing, the forecasting and the first response?

---

## 4. How the project developed (the logic in order)

1. **Long Island Sound model (May to Aug 2026).** A logistic regression on CT DEEP's boat
   data. It ranked risk better than chance, but alerts were rarely right and it was not clearly
   better than climatology. Thirteen pre-registered attempts to improve it were rejected.
2. **Why is there a ceiling? (Aug 31 to Sept 1, 2026).** Pre-registered hypothesis: sparse sampling
   causes it. Test: rebuild the same recipe on Narragansett Bay's 15-minute sensors, then thin that
   record to 21-day visits. Result: **rejected as the main cause**. Thinning cost some precision, but
   the larger factor was how rare blooms are in the Sound's record.
3. **Rarity (Sept 2026).** When Narragansett's bloom definition was made as rare as the Sound's,
   precision fell to the Sound's level. Supported.
4. **Is the Sound's rarity real? (Sept 5 to 23).** The Sound's record showed bloom days falling from
   42-59% (2009-13) to 3-11% from 2014. Vihaan tested this against MODIS satellite chlorophyll (no
   step) and against a second agency's lab at the same stations (no step), then asked CT DEEP. DEEP
   confirmed that its lab methods had not changed but its in-water fluorometer had. The label had
   been built from that sensor, which read 2-5 times the lab value in some periods. **The label was
   rebuilt on DEEP's lab-corrected chlorophyll under a pre-registration, and every Long Island Sound
   headline number changed.** An early attribution of the drop to nitrogen clean-up was withdrawn.
5. **Full audit (Sept 28).** Four independent audits of both code repositories found look-ahead
   leaks in some features and a threshold that had been picked on test data. All were fixed and
   the affected numbers withdrawn (including a "5× lift" headline).
6. **Calendar test (Sept 28 onward, pre-registered).** Narragansett's daily-sensor model beats a
   calendar forecast in 9 of 9 years. The Sound's boat-data model beats it over 2016-2025 but only
   ties it in 2023-25, and loses on the first unseen data (2026).
7. **Conclusion that drives the device.** A useful forecast needs a continuous sensor at the site.
   So the project builds one that carries the model itself.
8. **What should act on a forecast? (Sept 13 to Oct 8).** A clay-flocculation device was designed
   through seven reviewed versions and then dropped (it changes the environment and cannot be
   retrieved in open water). Five lower-impact methods were reviewed and simulated. A rule was set:
   a treatment stays only if an autonomous device can switch it, it needs no living stock, and it
   runs for weeks unattended. Aeration and peroxide passed. Seaweed, shellfish and curcumin did not.
9. **Scale (Oct 8).** No treatment can reach a whole tidal harbor, because flushing removes it. The
   claim was split: **the warning scales to harbors and bays; treatment is only for enclosed water.**
10. **Hardware (Sept 26 to now).** Arduino Uno alerter, then an ESP32 that runs the whole model and
    loop, then a submerged optical sensing head, tested on the bench.

---

## 5. Part 1: the forecast

### 5.1 Narragansett Bay model (the headline)

- **Data.** Rhode Island DEM's Narragansett Bay Fixed-Site Monitoring Network: 18 stations,
  2005-2023, 4.52 million 15-minute sonde readings (chlorophyll fluorescence, temperature, salinity,
  dissolved oxygen, pH), summarised to 42,315 station-days. The record ends 2023-12-31; RIDEM has
  not published 2024-25.
- **What is predicted.** Whether the daily-mean chlorophyll will exceed 10 µg/L at that station
  within the next 7 days.
- **The honest task is "onset" days:** days when the water is not yet above 10. On days already in
  bloom, "it will still be blooming" is trivially right, so those days are excluded from the
  headline.
- **Model.** Gradient-boosted trees (scikit-learn HistGradientBoosting, 300 trees) on 23 daily
  inputs: chlorophyll today, its last 4 days, rolling means, trend, anomaly and a prior-years
  climatology, plus temperature, salinity, oxygen and month. Alert threshold 0.45, chosen without
  using test data.
- **Evaluation.** Walk-forward: train on earlier years, test on a later year, 9 test years
  (2015-2023), about 14,700 onset station-days. Every interval is a station-year clustered
  bootstrap (2,000 resamples).
- **Results.** Section 9, table A.
- **What the label means.** On 734 same-day lab samples, a sonde reading above 10 was lab-confirmed
  above 10 on 51% of days (above 5 on 89%), and the sonde caught 86% of lab-confirmed blooms. Sonde
  fluorescence reads about 1.3× lab chlorophyll.
- **By station.** Bloom days range from 63% (Greenwich Bay, enclosed and poorly flushed) to 5% (GSO
  Dock, near the bay mouth). Per-station AUC 0.76-0.94. Exploratory only: bloom frequency falls with
  distance through the water from the two upper-bay sewage plants (Spearman −0.64, 11 stations).
  A GIS package of station points was built for the teacher.

### 5.2 Does it work elsewhere?

- **74 other sites, no retraining.** Vihaan crawled 48 public ERDDAP data servers, found 172
  eligible fixed chlorophyll sensors, and ran the frozen Narragansett model on the longest records
  (Gulf of Mexico, Florida, the Carolinas, California, the Great Lakes, Alaska, British Columbia,
  New Hampshire, Hawaii and Pacific islands). Each site's chlorophyll is rescaled to its own
  history first. Result: median lift 1.51, 65 of 74 sites with a confidence interval above 1.
- **Earlier seven-network test:** Chesapeake Bay, six NERRS reserves, UK shelf buoys, Australian
  moorings, western Lake Erie, San Francisco Bay/Delta. The exported model matched a locally
  trained one at most, and was clearly weaker in tidal-fresh water.
- **Local retraining** helps modestly (+0.05 lift at 10 of the 16 sites tested).
- **A tool anyone can use:** `predict_anywhere.py` plus a 122 kB frozen model scores any site that
  has sub-daily chlorophyll.

### 5.3 Things tested that did not work (pre-registered, reported)

| Idea | Result |
|---|---|
| Drive the model from satellite chlorophyll (4 products, 89 stations) | NO-GO at every resolution. Satellites agree weakly with in-water sensors inside estuaries and see the water only 20-40% of days |
| Neural networks (a CNN on the raw 15-minute record; a pooled multi-site network) | NO-GO. The CNN was reliably slightly worse than the simple daily model (AUC difference −0.017 [−0.027, −0.002]) |
| Separate models per water type (fresh / estuarine / marine) | Rejected |
| 13 feature and model changes on the Long Island Sound model | Rejected |
| "Calendar + conditions" hybrid for the Sound | Not adopted |
| Gradient boosting instead of logistic regression for the Sound | Not adopted (it did worse on the sparse boat data) |

Finding across all of these: ranking skill does not move with model class, input resolution finer
than daily, or more training data. Sampling frequency and bloom rarity set the limits.

### 5.4 Long Island Sound model (the motivating chapter)

- **Data.** CT DEEP Long Island Sound Water Quality Monitoring Program: 50 stations, 1993-2025,
  11,447 station-days from boat visits.
- **Model.** Logistic regression (C = 0.05, balanced classes), 35 inputs: chlorophyll history,
  salinity lags, oxygen saturation, tidal anomalies, wind gusts, season and station. Predicts
  chlorophyll above 10 µg/L within 21 or 28 days.
- **Label.** Rebuilt in Sept-Oct 2026 on DEEP's lab-corrected chlorophyll (section 4, step 4). DEEP
  supplied corrected data for 2022 to July 2026 on request.
- **Results.** Section 9, table B. In short: real ranking skill over the decade, level with a
  calendar in 2023-25, and below the calendar on the pre-registered 2026 test.
- **Disclosed limits.** The 35 inputs were chosen partly using 2023-25 results, so those years are
  optimistic. Event counts are small (15 events in the 28-day test, 9 of them in 2024).
- **Second agency.** The frozen model was applied, with no retraining, to the Interstate
  Environmental Commission's own boat-and-lab record of the western Sound. It ranked risk better
  than that record's calendar (table B).

### 5.5 What a forecast is worth, and the warning test

- **Decision value.** With a budget of 8 station-visits a month in Narragansett, visiting where the
  model alerts confirms one bloom per 1.4 visits, against 3.6 on a fixed calendar rotation. In the
  Sound, no gain over calendar sampling is demonstrated.
- **Harbor early-warning test (pre-registered, 419 bloom onsets, 2015-2023).** The model warned of
  85% of onsets 1-7 days ahead with a median of 1 false alarm per site per season. **It failed the
  pre-registered comparison:** a simple "chlorophyll above about 7" rule warned of 95%, at 3 false
  alarms per season. Exploratory only: at matched false-alarm rates the model warns of more onsets
  and earlier. The result is reported as a fail.
- **Replay of the on/off loop on history.** With Narragansett's daily sensors the loop was ON at
  79-81% of bloom starts (a median 3 days early). With the Sound's boat visits it was no better than
  random. This is the evidence that the loop needs a continuous sensor at the site.

### 5.6 Prospective tests

- **Long Island Sound 2026 (pre-registered, run Oct 14, 2026):** table B. The model did not beat
  the calendar. A full-season rerun waits for DEEP's August-October data.
- **IEC 2026 (planned, early January 2027):** score the frozen model once on IEC's 2026 data after it
  is posted, in two tests: all of IEC's Sound stations (the main test), and A4 with B3M. Rules:
  `notes/IEC_2026_PREREG.md`. IEC staff asked to see the result.
- **A weekly live forecast ledger** for 20 live sensor stations was built and its protocol frozen
  in Sept 2026. It has not been started. Narragansett has no live public feed.

---

## 6. Part 2: the device

### 6.1 What it is

An ESP32 microcontroller board that needs no computer. It:

- samples its sensors every 15 minutes and averages each day (a day needs at least 48 chlorophyll
  readings, the same rule as training);
- builds the model's 23 inputs from its own stored history, using the same rules as the training
  code;
- runs the Narragansett model on the chip (300 trees exported as C tables, about 38 KB);
- raises an alert at probability ≥ 0.45, switches a relay, and runs the treatment on/off rules;
- sends plain-language phone bulletins over Wi-Fi ("Bloom WARNING" with suggested actions, "All
  clear", "Bloom detected", "Buoy check needed"), serves its own web page, and shows status on a
  small LCD;
- keeps 30 days of history and all calibration in flash memory, and runs a self-test at every boot.

**Sensors wired and reading:** DS18B20 temperature probe, TSL2591 light sensor with a blue LED
(the fluorometer), an analog pH probe, a relay module. Salinity and oxygen sensors are optional:
with chlorophyll and temperature only, the model keeps AUC 0.804 against 0.829 with everything.

**Earlier stage:** an Arduino Uno "alerter" ran the on/off rules for one tank and matched the Python
controller with 0 mismatches over 3,287 replayed days. The model is too large for the Uno, so the
ESP32 replaced it.

### 6.2 The chlorophyll sensing head (designed and built for this project)

- **Principle.** A blue LED excites chlorophyll, which glows red. A red long-pass filter blocks the
  blue, and the light sensor measures the glow. Each reading is LED-on minus LED-off, which removes
  ambient light.
- **Design decision (Oct 11, 2026).** The head reads the water directly while submerged. A cuvette
  needs a person, and the device must run unattended.
- **Build.** 3D-printed in black PETG by a friend (62 × 62 × 45 mm). The LED and sensor sit behind
  one glass window, tilted 25° toward each other, with a 650 nm long-pass glass filter over the
  sensor, a black shroud that fixes a 12 mm water gap, and a sealed cable gland. The shape is
  generated by a parametric Python script. Parts cost about $74. A straight-optics version was
  printed for comparison.
- **Auto-gain firmware.** The sensor's gain is chosen from the LED-off reading before each sample,
  so daylight does not saturate it and dark water keeps maximum sensitivity.

### 6.3 Bench results so far (Vihaan's own measurements)

| Test | Result |
|---|---|
| Cardboard prototype with theatre-gel filter (Oct 2026) | Clean-water zero about 312 counts: blue light leaked through the gel. Spinach dilution series proportional from 1/16 downward |
| Printed head with the glass filter | Clean-water zero **3.6 counts** (sd 1.3). The glass filter removed almost all the leak |
| Chlorophyll response (blended spinach, 1 to 5 teaspoons in 300 mL) | **+210 counts per teaspoon, R² 0.998**, against noise of about ±1 count |
| Very dense water | The signal rolls over (inner-filter effect), so one reading is ambiguous above the peak. A deployed head needs a second reading to flag that side |
| Green food dye (colour without chlorophyll; cardboard prototype) | +8 counts, inside that prototype's ±15 detection floor. Colour alone barely registers |
| Cloudiness control (milk water, cloudier than the spinach water by eye) | Read at the clean-water zero (9.2 against a zero of 13.9), while 1 tsp of spinach read +167. Cloudiness alone gives no signal. Qualitative: the milk amount was not measured |
| Bright light (phone flashlight, auto-gain on) | 0 of 20 readings saturated; the spinach signal was preserved within 2% after averaging |
| Stability | Zero 19.3 counts over 8 minutes, sd 1.7, drift −1.3 |
| pH probe | Two-point calibration (buffers 6.86 and 9.18); about ±0.1 pH |
| Exported C model against Python | Same alert decision on 5,000 of 5,000 station-days. The device's feature rules reproduce the training table on all 42,315 station-days, and the chip re-checks itself against stored real days at every boot |
| On-chip loop rules against Python | 0 mismatches over 2,000 random scenarios and a 150-day season replay on the real board |

### 6.4 Not done yet

- Calibration to µg/L: grow a culture, extract chlorophyll in 90% acetone, measure it on the school
  spectrophotometer (Jeffrey & Humphrey 1975 equations), then read a dilution series with the head.
  Planned for about Dec 3-10, 2026.
- Solder the 6-conductor cable, seal the lid, soak-test. The head is not submersible yet.
- A 14-day unattended run; the two-pump peroxide dosing module; any in-water deployment.

**Engineering targets in the research plan:** on-board forecast identical to the computer model
(met in tests); chlorophyll within ±20% of a reference (pending); 14 days unattended (pending);
about $400 in parts (target).

### 6.5 The engineering design process

**Design goal.** One device that senses chlorophyll, forecasts a bloom and starts the first
response, with no person and no computer in the loop.

**Requirements and constraints.**

| Requirement | Why |
|---|---|
| Runs with no computer attached | A buoy has none; the model must fit on the chip |
| Forecast identical to the computer model | Otherwise the published skill numbers do not describe the device |
| Reads chlorophyll in the water itself | A sample cuvette needs a person every 15 minutes |
| Works in daylight and in the dark | The sensor sits near the surface |
| Unattended for about 2 weeks between service visits | Sets what treatments are allowed: switchable by a relay or pump, no living stock |
| About $400 in parts | So sites without a professional instrument could afford it |
| Safe for a school lab | Non-toxic cultures, 3% peroxide, nothing released |

**Iterations (each one fixed a problem found by testing the one before).**

| Version | What it was | What testing showed | Change made |
|---|---|---|---|
| 1. Arduino Uno alerter (Sept 26) | On/off rules for one tank; LEDs, buzzer and a relay driven through a transistor with a flyback diode; the forecast came from a laptop over USB | Matched the Python controller on 3,287 replayed days. But the model needs about 38 KB of tables and the Uno has 32 KB, and it depended on a laptop | Move to an ESP32 (4 MB flash, Wi-Fi) |
| 2. Model exported to C (Oct 1) | 300 trees, 4,236 nodes, written as C arrays | Same alert as Python on 5,000 of 5,000 days; largest probability difference 0.0009 | Kept |
| 3. ESP32 buoy (Oct 5-10) | Model, feature-building code, sensors, storage, loop rules, phone alerts, web page | Self-test passes; ran alone on a USB power bank; loop rules matched Python on the real board | Kept; sensors added one at a time behind build flags |
| 4. Cardboard "glass-bottom" fluorometer (Oct 11) | LED and light sensor on a taped cardboard disc, looking down through a jar | Re-seating the disc moved the reading about 10%: the optics must be rigid | Design a 3D-printed housing |
| 5. Same, with red theatre gel (Oct 14-19) | Two layers of gel as the red filter | Chlorophyll gave a proportional signal, but clean water read about 312 counts because blue light leaked through the gel, and milky water added 11-15 | Buy a 650 nm long-pass glass filter |
| 6. Printed head with glass filter (Oct 29 to Nov 9) | Section 6.2 | Zero fell from 312 to 3.6 counts; linear response (R² 0.998); cloudiness no longer registers | Current design |
| 7. Auto-gain firmware (Nov 9) | Gain picked before each sample | No saturation under a flashlight; signal preserved | Current firmware |

**Design decisions and the trade-offs behind them.**

- **Submerged head instead of a cuvette or flow cell.** Chosen for autonomy. Cost: the window can
  foul, so a wiper, a daily reference target and a drift alarm are planned.
- **Tilted optics (25°) against straight optics.** Both were printed so they can be compared on the
  same samples; the angled head is the one tested so far.
- **Glass filter against gel.** Glass cost about $37 against almost nothing for gel, and cut the
  background roughly 85-fold.
- **LED-on minus LED-off for every reading.** Cancels ambient light without a sealed dark chamber.
- **Auto-gain reports in maximum-gain counts.** One calibration then holds at every gain.
- **Fewer sensors.** Dropping salinity and oxygen costs about 0.025 AUC (0.804 against 0.829) and
  removes the most expensive parts, so they are optional.
- **Black PETG at 100% infill.** Black blocks stray light through the walls; solid infill and PETG
  keep water out.
- **The loop rules are plain C++ with no Arduino calls.** The same file compiles on a PC, so it
  can be tested against the Python controller thousands of times without a board.
- **Calibrate to the scale the model was trained on.** The model learned from sonde readings,
  which run about 1.28× lab chlorophyll, so the device is calibrated to that scale.
- **Peroxide dosing module (designed, not built).** 7% peroxide diluted about 1:150 inline by a
  circulation pump and mixing hose, so no concentrated hot spot enters the water; the firmware
  primes, doses, flushes, aborts on no flow and raises a refill alert. Sizing: 0.0112 L of 7% per
  cubic metre per pulse.
- **Simulation used as a design tool.** The tank simulation lowered the peroxide dose from 1.6 to
  0.8 mg/L (modelled non-target harm 36% to 0%) before any tank was filled.

**How each part is verified.**

- **Boot self-test on the chip:** 8 real station-days (2 clear alerts, 2 near the threshold, 2 clear
  no-alerts, 2 with missing inputs) must match Python within 0.002 and give the same decision; the
  feature code must reproduce the training table; the salinity formula must reproduce the two
  official UNESCO check values. The onboard LED blinks pass or fail.
- **Replay tests:** a real station's season is streamed to the board and compared with Python day
  by day.
- **Demo mode:** the board replays a real 150-day season through its normal code path (14
  bulletins, 11 treatment starts), with every message marked DEMO.
- **Bench controls for the sensor:** section 6.3.

**Problems found and fixed along the way.**

- A dashboard bug let sensor requests pile up, so a delayed command saved a wrong pH calibration;
  fixed by sending one request at a time, then recalibrating.
- Water reached the breadboard at the tray edge and put the board in a reset loop; the electronics
  now stay away from the tray.
- One printed head may weep slightly in the soak test and needs resealing.
- The pH board's output can reach 5 V and the ESP32 pin takes 3.3 V, so it reads through a
  resistor divider.

---

## 7. Part 3: the treatment loop

### 7.1 The idea

The forecast turns treatment on before the bloom builds. The device re-measures after each period
and turns treatment off when the forecast drops and chlorophyll is low and not rising. The aim is
to **trim** a bloom, not remove algae: normal algae make oxygen and feed the food web.

### 7.2 How the methods were chosen

- Literature review: 245 entries, a 3,352-paper citation snowball, and a scoreboard of 256 papers
  across 15 methods, 197 of them read in full.
- A tank simulation (2,000 Monte-Carlo runs per method, parameters taken from cited papers).
- The autonomy rule (section 4, step 8).

| Method | Outcome |
|---|---|
| **Aeration** (relay switches an air pump) | Kept. Expected mainly to delay a bloom, so it is judged on days held below the bloom level |
| **Hydrogen peroxide**, 0.8 mg/L pulses, at most 3 (peristaltic pump) | Kept, as a short acute response. The dose sits just below the most sensitive published harm level for non-target animals and mostly affects small cells |
| Clay flocculation with magnetic retrieval | Dropped: changes the environment, cannot be retrieved in open water |
| Seaweed (kelp) | Dropped: live stock, dies back in summer heat |
| Shellfish | Dropped: cannot be switched off, live animals, permits |
| Curcumin | Dropped: its colour blinds the fluorometer; dose overlaps a fish-larva harm level |

### 7.3 Simulation results (predictions, not measurements)

- Median peak cut: peroxide pulses 74%, aeration 25% (aeration mostly delays).
- Starting on the forecast beat starting reactively (at half the expected peak) in 99-100% of
  simulated runs. Treatment started after the peak cut it 0-4%.

### 7.4 The planned experiments (pre-registered Oct 24, 2026, before any tank data)

- **Screens** in flasks: aeration at four air flows and peroxide at five doses, on three cultures.
- **Loop runs** in 10 L tanks, four arms: A untreated; B forecast-triggered loop; C reactive
  treatment; D false alarm (treatment with no bloom, the safety arm). Four tanks per arm.
- **Water** matched to western Long Island Sound from DEEP's data (salinity 27.5, realistic
  nutrient pulse).
- **Hypotheses.**
  - H1-delay (aeration): forecast-triggered tanks stay below the bloom level for more days than
    untreated tanks.
  - H1a (peroxide): the bloom peak is at least 50% lower than untreated.
  - H1b: forecast-triggered beats reactive treatment.
  - H2: a false alarm does no harm to non-target animals (brine shrimp survival).
  - H3: how fast the algae regrow after treatment stops.
  - H4: the loop never pushes algae below 80% of the normal level.
  - H5: peroxide sensitivity falls with cell size.
- **Rules fixed in advance:** one primary endpoint per experiment (cell counts, on advice from Dr.
  Vlahos), PASS / FAIL / INCONCLUSIVE definitions, randomised tank positions, blinded counting,
  exclusion rules. The analysis code was written and tested on made-up data first.
- **Automatic safety stops:** peroxide above 2.8 mg/L, pH outside 7.6-8.6, oxygen below 4 mg/L, or
  chlorophyll below 80% of normal.
- **Cultures (all non-toxic, BSL-1):** *Nannochloropsis* sp. (bought; arriving about Nov 19),
  the diatom *Thalassiosira weissflogii* and the dinoflagellate *Akashiwo sanguinea* (waiting on the
  mini-grant). Treated water is bleached before disposal; nothing is released.

**Status: none of these experiments has started.** The original autumn schedule slipped while
funding and cultures were arranged. Results are due before the Feb 15, 2027 project deadline.

---

## 8. Scientific practices worth naming

- **Pre-registration.** Hypotheses, pass rules and expected ranges are written and dated before each
  test runs, for the forecast tests and for the bench.
- **Honest baselines.** Every result is shown next to a trivial competitor: always-alert, a
  calendar, a simple chlorophyll rule.
- **Uncertainty.** Station-year clustered bootstrap intervals on every claim; base rate and lift
  reported next to every precision.
- **Self-audit.** The Sept 28, 2026 audit found and fixed the project's own leaks and withdrew its
  own best-looking number.
- **Going to the source.** The label error was found by cross-checking a satellite and a second
  agency, then confirmed by emailing the agency that collects the data.
- **Reproducibility.** Every number maps to a script; a fresh environment was built from scratch to
  confirm a stranger could rerun it. The Narragansett code is public on GitHub.
- **Controls on the bench.** Dye (colour), milk (cloudiness), clean-water zero and drift, and
  dark versus bright light.

---

## 9. Current numbers (use these only)

**Terms.** AUC: ranking skill, 0.5 is chance and 1.0 is perfect. Precision: share of alerts that
were right. Recall: share of blooms that were alerted. Lift: precision divided by how often blooms
happen anyway (1.0 = no better than alerting at random). Square brackets are 95% intervals.

### A. Narragansett Bay (headline; leak-free rebuild of 2026-09-28)

| Measure | Value |
|---|---|
| Walk-forward, 9 test years 2015-2023, onset days | AUC **0.877**; precision 0.666 [0.628, 0.702]; lift 2.47 [2.18, 2.79] |
| Single split (train ≤ 2020, validate 2021-22, test 2023) | AUC 0.829; precision 0.682 [0.584, 0.783] at recall 0.572; lift 1.94 [1.53, 2.51] |
| Against a calendar forecast (pre-registered) | Ahead in **9 of 9 years**; pooled +0.060 AUC [+0.047, +0.074], p < 0.0001 |
| Harbor warning (pre-registered, 419 onsets) | Warned of 85% [81, 89] 1-7 days ahead; median 1 false alarm per site per season. **Failed** against a simple rule (95%, 3 false alarms) |
| 74 other sites, no retraining | Median lift 1.51; 65 of 74 with interval above 1; median AUC 0.74 |
| Chlorophyll + temperature only | AUC 0.804 (0.829 with all inputs) |
| Visits per confirmed bloom, 8 visits a month | 1.4 alert-directed against 3.6 calendar |

### B. Long Island Sound (boat data, lab-corrected label; updated 2026-10-14)

| Measure | Value |
|---|---|
| 28-day test 2023-25 (683 rows, 15 events) | AUC 0.818 [0.672, 0.937]. By year: 2023 0.818 (2 events), 2024 0.962 (9), 2025 0.493 (4) |
| Same test at the validation-chosen threshold 0.40 | Precision 0.131, recall 0.533 (8 of 15) |
| 21-day walk-forward 2016-2025 (1,971 rows, 77 events) | Model 0.659 against calendar 0.525: +0.134 [+0.083, +0.189], p < 0.001 |
| 2023-25 only | 0.743 against 0.744: level with the calendar |
| **2026 prospective test, pre-registered** (66 rows, 6 events, data to July 17, 2026) | Model 0.814 against calendar 0.883: **does not beat the calendar** |
| Second agency (IEC), no retraining, 2020-25 (404 onset rows, 126 events) | AUC 0.667 [0.606, 0.725] against that record's calendar 0.566 |

### C. Withdrawn numbers: do not use

For Long Island Sound: lift 5 (or 5.03), "7×", precision 0.50 or 0.316, AUC 0.875, 0.815, 0.804,
0.789, 0.767, 0.759, 0.693 or 0.590, and IEC lift 1.84. For Narragansett: the pre-audit 0.839,
0.878, precision 0.696, and "67 of 74 sites, median lift 1.58". (0.804 is current only as the
Narragansett chlorophyll-plus-temperature figure in table A.)

---

## 10. Limits, stated plainly

- The model forecasts elevated chlorophyll, about half of which are full lab-scale blooms. It says
  nothing about species or toxins.
- Narragansett data ends in 2023, and the bay has no live public feed, so the headline model has
  not been tested prospectively.
- The simple chlorophyll rule warned of more bloom starts than the model in the pre-registered
  harbor test.
- Long Island Sound boat data gives no recent skill beyond a calendar, with few events and wide
  intervals.
- The device is uncalibrated, not yet waterproofed, and has never been in open water.
- Treatment evidence is simulation and literature only. Any real effect would apply to enclosed
  water, and UConn and CT DEEP experts cautioned about side effects on living resources.
- All findings are correlational.

---

## 11. Why it matters (impact, in accurate terms)

- **Who could use it:** shellfish growers, hatcheries, aquaculture pens, harbor and pond managers,
  and monitoring programs deciding where to send a boat.
- **Warning is the scalable product:** more buoys give more coverage, and the same model already
  works at 74 public sensor sites without retraining.
- **Cost:** the target is about $400 in parts, so sensing could reach sites that have no
  continuous instrument.
- **A finding for monitoring programs:** two-to-three-week boat sampling did not support a bloom
  forecast that beats a calendar; daily sensing did.
- **A correction of the record:** the apparent 2014 collapse of blooms in the Sound's sensor record
  is mostly a sensor scale change, confirmed by the agency.

---

## 12. Outreach and expert input (Vihaan wrote and sent every email)

| Person | What happened |
|---|---|
| Katie O'Brien-Clayton and Matthew Lyman, CT DEEP | Answered the 2014 question ("use the lab data"), confirmed how the chlorophyll correction works, and sent corrected chlorophyll for 2022 to July 2026 |
| Dr. James O'Donnell, UConn Marine Sciences | Replied Sept 17, 2026 that he is interested and offered a slot to present to his group; a 15-slide talk is prepared; not yet scheduled as far as the notes show. He asked that his student publish 2026 observations first, and Vihaan agreed |
| Dr. Penny Vlahos, UConn Marine Sciences | Call on Oct 15, 2026. Advice: chlorophyll cannot identify harmful species; prefer aeration, with peroxide only as an acute response; measure peroxide's half-life; judge treatments by percent change with cell counts; the Sound is nitrogen-limited |
| Kate Knight, CT DEEP (hypoxia) | Replied Oct 7, 2026; cautioned that aeration and peroxide could backfire for living resources; referred Dr. Jim Hagy |
| Samantha Wilder, Interstate Environmental Commission | Checked the lab method with IEC's chemist; on Nov 13, 2026 said she would like to see the 2026 results |
| Dr. Jim Hagy, EPA | Contacted for advice on biological impacts; no reply yet |

---

## 13. How the work was done, and AI disclosure

- **Vihaan's own hands-on work:** wiring and testing the circuits; assembling, sealing and
  soak-testing the sensing head; every bench reading (dilution series, dye, milk and light
  controls, pH calibration); uploading and running the firmware; all outreach; and the decisions
  about what to test, what to drop and what to report.
- **AI use, as disclosed on the CSEF Form 2A attachment (dated 2026-10-04):** Claude (Anthropic),
  through Claude Code and the chat app, from May 2026. Claude wrote certain pieces of the Python
  pipeline from Vihaan's instructions; Vihaan wrote the rest, ran it, checked outputs and asked for
  changes. Claude ran analyses on request and summarised them, wrote plotting code, and searched,
  summarised and scored research papers against criteria Vihaan set. Vihaan read the key papers.
  Conclusions and the choice of what to report are Vihaan's. **No data was generated by AI.**
- AI assistance also covered the device firmware, the sensing-head design script and the tank
  simulation; the attachment is due to be updated to say so.
- **Skills shown:** Python data analysis and machine learning; statistics (bootstrap intervals,
  permutation tests, pre-registration); embedded C++ on a microcontroller; electronics; optical
  sensor design; experimental design with controls; scientific correspondence.

---

## 14. Setbacks and what came of them (useful for essay prompts)

1. **The label was on the wrong scale.** Four months of Long Island Sound results rested on a
   sensor that over-read. Vihaan found it, got it confirmed, rebuilt the label and accepted lower
   numbers.
2. **The audit withdrew the best headline.** The "5× lift" came from a threshold tuned on test
   years.
3. **A pre-registered test was lost.** On unseen 2026 data the Sound model fell below a calendar.
   It was reported as it came out, and it sharpened the case for daily sensors.
4. **The first explanation was wrong.** Sampling frequency alone did not explain the ceiling; the
   project's own test rejected it.
5. **Satellites and neural networks did not help.** Both were tested properly and closed.
6. **Seven design versions of a clay device were set aside** when the counselor pointed out it
   changes the environment.
7. **Treatment cannot scale to a harbor.** The project's claim was narrowed to warning at harbor
   scale and treatment only in enclosed water.
8. **The model lost to a simple rule** on the pre-registered warning test.
9. **Hardware lessons.** A cheap gel filter leaked blue light (zero 312 counts); a glass filter
   fixed it (3.6). Dense water makes the signal roll over. A dashboard bug spoiled the first pH
   calibration. Water on the breadboard caused a reset loop.
10. **Money.** The two-part growth medium cost $74, so buying paused; the first culture kit
    ($29.95) was bought out of pocket and the rest waits on a $500 school mini-grant.

---

## 15. Competitions, funding and timeline

| Item | Detail |
|---|---|
| Connecticut Science & Engineering Fair (CSEF), ISEF-affiliated | First entry. Project spot registered through Westhill (confirmed Oct 24, 2026). Student registration due **Dec 1, 2026**; project due **Feb 15, 2027**; fair mid-March 2027. Goal: ISEF 2027 |
| Stockholm Junior Water Prize | State paper about mid-April 2027 |
| CSEF Urban School Challenge mini-grant | $496.74 requested of a $500 cap, submitted by the teacher, pending. Covers two algae cultures, growth medium and silicate, a low-range peroxide test kit, filters, acetone and glass cuvettes |
| Spending so far | Sensing-head parts about $74; first culture kit $29.95, bought by the family |

**Next steps.** Start the *Nannochloropsis* culture (about Nov 19). Calibrate the sensor to µg/L
(about Dec 3-10). Solder, seal and soak-test the head. Order the other two cultures when the grant
arrives. Run the screens, then the tank loop runs. Score the IEC 2026 data (early January 2027).
Rerun the Sound's 2026 season when DEEP sends the rest of the year. Longer term: a side-by-side
check against a professional sonde and trials in enclosed water.

**Timeline of the project.** May 2026 start; Long Island Sound model to Aug 2026; Narragansett
model, transfer tests, satellite and neural-network tests in Sept 2026; label rebuild Sept 23;
audit Sept 28; treatment plan narrowed Oct 1; first prospective test Oct 14; expert call Oct 15;
bench pre-registration Oct 24; printed sensing head tested Oct 29 to Nov 9, 2026.

**Code.** Two repositories: the Long Island Sound project (also holds the device firmware, bench
plans and notes) and a Narragansett fork, public at
github.com/vihaan-goyal/hab-bloom-predictor-narragansett.

---

## 16. Ask Vihaan for these (the brief does not hold them)

- The application's name, prompts, word limits and deadline.
- Contact details, grade and graduation year as the form wants them, GPA, courses, awards, other
  activities.
- Hours per week and total weeks on the project.
- How to list Olivia Breiner, the teacher's name, and which mentor to name as a reference.
- Whether the UConn presentation has happened, and whether the 2026 Long Island Sound result may be
  mentioned (section 0, rule 9).
- Personal motivation: why algal blooms, and why Long Island Sound. The notes do not record it.
- Note for Vihaan: the registration research plan on file still lists an older species panel and 3
  tanks per arm; the current plan is the three cultures and 4 tanks per arm in section 7.4.

---

## 17. Glossary

- **Chlorophyll-a:** the pigment used as a measure of how much algae is in the water (µg/L).
- **Sonde:** a multi-sensor instrument left in the water that logs every 15 minutes.
- **Fluorometer:** measures chlorophyll by the red glow it gives off under blue light.
- **Onset day:** a day not yet in bloom; the forecast is scored on these.
- **Walk-forward test:** train on past years, test on a later year, repeat.
- **Calendar (climatology) forecast:** predicts from the time of year and place alone.
- **Pre-registration:** writing the hypothesis and pass rule down before running the test.
- **Zero-shot / no retraining:** applying a finished model to a new place unchanged.
- **CT DEEP:** Connecticut Department of Energy and Environmental Protection.
- **RIDEM:** Rhode Island Department of Environmental Management.
- **IEC:** Interstate Environmental Commission (New York, New Jersey, Connecticut).
- **NCMA:** National Center for Marine Algae and Microbiota (culture supplier).
- **ESP32:** a low-cost Wi-Fi microcontroller board.
