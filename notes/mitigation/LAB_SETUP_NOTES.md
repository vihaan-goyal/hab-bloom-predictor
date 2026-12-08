# Westhill lab setup: working notes (internal)

Started 2026-11-29/30. One place for every lab-setup decision, number and open item. The rules
themselves live in `BENCH_PREREG.md` (amendment 1) and `LOOP_PREREG.md`; this file explains them.

## Links
- Setup plan (Google Doc, for the lab person/Rinaldi): "Westhill Algae Lab - Setup Plan"
  (Drive id `1gzJnOtmVBrbj4p7BQDRHUud0iIbr03N4fNHcP112nPs`). Older copies are renamed "OLD n - ...".
- Supply list (Google Sheet, live totals, color-coded status): "Westhill Algae Lab - Supply List"
  (id `1tb2EYjCVKs7Y4btQuE4JYmLMr_37Sv5ddqhl0Lv93mI`).
- Borrow and rent sources (Sheet): id `1AR-WvmOHvn8a41hJgr0_RieEjyoxdhdHY8X_7vv88dE`.
- Teacher summary (Google Doc): "Westhill Algae Lab - Project Summary for Teachers" (Nov 30; pre-amendment 2).
- **For Ms. Grant** (science head, helping set up the lab; Google Doc, 2026-12-03, includes amendments 1-2 and the regrowth tubes): "Westhill Algae Lab - For Ms. Grant" (id `1iMQmtZd6n0jn_3CW9rP73FV5VTYJ8QenhkbSk7JyCwc`).
- **Full procedure for Ms. Grant** (Google Doc, 2026-12-04; every step, number and definition, school vs home scale (6 L vs 4 L), open items; Georgia font; includes *Akashiwo*): now titled "Westhill HAB Lab - Full Procedure" (renamed by Vihaan; id `1E93S9Rj8HcD5Swm4rmJXzDVbFdUiSZiQd4Q_oFhkAgY`). Split into 10 document tabs on 2026-12-04: 1. Big picture; 2. Glossary; 3-4. Variables, controls; 5-6. Safety, supplies; 7. Shared procedures; 8. Aeration screen; 9-10. Peroxide screen, pump; 11. Tank runs; 12-14. People, home, timeline; 15. Not decided yet.
- **Diagrams for that doc (2026-12-05):** `python src/viz/generate_procedure_diagrams.py` writes 7 PNGs to `figures/lab/procedure/` (tanks and groups, tank-run timeline, how the device decides, aeration and peroxide screen layouts, experiment order, regrowth test). They are drawings of the design with no data, and are pasted into tabs 1, 7, 8, 9-10 and 11. If the design changes, edit the script, re-run it and replace the picture in the doc. Source HTML is not in the repo; edit the doc directly.

## Decisions (all made before any flask or tank was inoculated)
| Date | Decision | Why |
|---|---|---|
| 11-29 | **Both treatments stay** (aeration and peroxide), tank runs at the same time | Feb 15 deadline: two 45-day runs back to back don't fit |
| 11-29 | **Tanks 6 L** (pre-registered range 4-10 L), clear storage boxes ≥ 8 qt, lid set on loosely | ~10% sampling loss, dose still measurable, ~40% less salt/water/air; fixed in `LOOP_PREREG.md` (commit f4f1565) |
| 11-29 | **36 tanks**: per run 4 arms (A untreated, B forecast, C reactive, D false alarm) × 4 + 2 pilots; +2 spares | 4 per arm kept: peroxide sim clears the 50% mark 92% vs 80% with 3 |
| 11-29 | **Lab benches, no shelving** | Westhill benches available (user) |
| 11-29 | **Tank length stays 45 days** (21 warm-up, 19 bloom, 5 cool-down) | Fallback if the start slips past ~Dec 24: 14-day warm-up (needs a dated amendment before the first flask) |
| 11-29 | **Cost cuts**: storage boxes (not Cambro), one big air pump reused for screens, plastic gang valves, flow timed with an upside-down graduated cylinder (no flow meter), strips for non-deciding peroxide readings, no 5 µm filters (cells counted by size), plastic wrap not needed (boxes have lids) | Still-to-spend fell from ~$3,171 to ~$1,880 |
| 11-29 | **Washing soda: buy it** (~$5-9); baking soda can't substitute | Carbonate control for the percarbonate arm (now an add-on) |
| 11-29 | **Form 6A not needed** | Brine shrimp are invertebrates, algae are BSL-1 protists |
| 11-30 | **Flasks collected from school labs**; mason jars only if short | All flasks in one screen the same size and shape |
| 11-30 | **Smaller core screens** (`BENCH_PREREG.md` amendment 1): aeration 27 flasks (still/gentle/high); peroxide 39 (0, 0.8, 1.6, 3.2 mg/L + 3-pulse); half-life 3 | Bench space and workload; S1, S3 and loop decisions unchanged |
| 12-05 | **Brine shrimp safety test removed** (`BENCH_PREREG.md` amendment 3, DRAFT) | Meghana said to remove it (Vihaan, 12-05; logbook L-028). S3 = 50% cut + regrowth cut; H2 not tested; no safety claim for animals |
| 12-06 | **One 14-tank run replaces the 36 tanks** (`BENCH_PREREG.md` amendment 4, DRAFT): 3 untreated, 9 dinoflagellate-mix tanks (at forecast / 3 days later / at bloom × air + peroxide / air / peroxide), 1 *Nannochloropsis* + peroxide, 1 *Thalassiosira* + air; +2 spare boxes | Vihaan with Meghana (logbook L-033 to L-044); tank results become descriptive |
| 12-06 | **No cell counts**: sensor reading in µg/L is the measure, regrowth test (5 mL into 45 mL) shows killing; hemocytometer, Sedgewick-Rafter and Evans blue dropped; no lower-limit test, no hemocytometer cross-check | Vihaan (L-045 to L-052); reverses the counts Meghana asked for in amendment 2, so a draft until she agrees |
| 12-06 | **Main culture: Carolina Marine Dinoflagellate Mixture (151372), 3 bottles, not ordered**; Sound water and David's culture are fallbacks | Vihaan (L-054, L-055); *Akashiwo* dropped 12-05 (L-030) |
| 12-06 | **Room temperature for the whole run**; **combined treatment** = air on throughout, peroxide at 0, 24, 48 h if leftover <= 0.5 mg/L; **air in 24 h rounds**; **upper pH limit** = untreated tank's highest pH + 0.2 (8.6 to 9.0) | Vihaan (L-046 to L-055) |
| 12-06 | **Paper chromatography of all 14 tanks, poster visual only**; samples vacuum-filtered through GF/F, filtrate poured back; acetone as extract and paper solvent | Vihaan (L-046, L-048, L-050 to L-053) |
| 12-07 | **No blinding**: labels show the code, the algae and the treatment; no key held by someone else; random bench positions stay | Vihaan (L-060); procedure doc tabs 2, 7 and 16 and `BENCH_PREREG.md` Amendment 4 section 11 |
| 12-07 | **School has a vacuum filter**: Ms. Dodita (chemistry) has a Buchner funnel and vacuum setup in her room ("isn't perfect but it works") | Her email reply to Vihaan, 12-07 (logbook entry L-066). Still to ask: funnel diameter (the sheet lists 25 mm GF/F filters, not bought), and when he can use it |
| 12-07 | **Warm-up nitrate comes from diluted f/2**: 1 mL f/2 in 99 mL distilled water, 0.1 mL per litre of experiment water (0.6 mL per 6 L tank, 2.0 mL per 20 L batch), replacing the warm-up nitrate dose (0.06 mL per 6 L tank); about 0.9 µM N vs the 0.7 µM target. Phosphate, silicate and the pulse are unchanged. DRAFT, pending Ms. Fernandez | Vihaan (L-085), after the seller said the f/2 is one bottle and trace metals and vitamins are not sold separately (L-082 to L-084); `WATER_RECIPE.md` update, `PROCEDURES.md`, `BENCH_PREREG.md` Amendment 4 section 12. Stated limitation: vitamins and metals at 1/1000 of the f/2 dose |

## Optional add-ons (only if time, space and materials allow)
Decide **before** the core screen starts; run alongside it or not at all; analyse as originally
pre-registered and report as secondary.
- Aeration low arm (25 mL/min): 9 × 1 L flasks.
- H₂O₂ 6.4 mg/L: 9 × 250 mL (gives the 4-dose H5).
- Sodium percarbonate at 0.8 mg/L H₂O₂: 9 + 3 half-life flasks (needs percarbonate, ~$29).
- Sodium carbonate control: 3 (only with the percarbonate arm; needs washing soda).

## Key numbers
- Air: 0.6 L/min per L → 3.6 L/min per 6 L tank; 12 aeration tanks ≈ 43 L/min (one 45 L/min pump is borderline; buy one, measure, add a second only if short).
- Peroxide pulse: 0.8 mg/L × 6 L = **4.8 mL of 0.1% H₂O₂** (0.16 mL of 3%).
- Nutrients per 6 L tank = 0.6 × the per-10 L values (warm-up N 0.06, P 0.65, Si 0.19 mL; day-21 pulse N 0.61, P 0.61, Si 2.99 mL).
- Seawater: ~260 L at salinity 27.5 → 2 × 50-gal bags of Instant Ocean, ~75 gal distilled/DI water.
- Space: screens ~6-7 sq ft each (one after the other), tanks ~30 sq ft; ~550 lb of water.
- Oxygen: 36 tanks × 45 days ≈ 1,600 readings → needs a meter, not drop kits.
- Peroxide readings: one K-5510 kit ≈ 30 tests; use it for deciding readings (3-pulse arm, half-life, before each tank pulse), strips for the rest.

## Timeline
- Nov 30: SEAP due 11:59 pm CT. Olivia emails CT DEEP 8 AM asking to borrow a **multiparameter meter** (DO, pH, temp, salinity; ideally chlorophyll), the teacher's suggestion.
- Dec 1: CSEF registration due (**submitted 11-29**, EZ Path).
- Dec 1-7: Rinaldi meeting (room, benches, break access, supervisor, Wi-Fi, chemical storage); order supplies and grant cultures; start *Nannochloropsis* after SRC approval.
- Dec 3-10: sensor calibration (acetone + spectrophotometer, or a DEEP sonde side-by-side).
- Dec 14-18: aeration screen, then peroxide screen (back to back); fill `LOOP_PREREG.md` items 2-3.
- Dec 19-20: fill tanks. **Dec 21: tank day 0** (latest ~Dec 28). Jan 11: day 21 nutrients. Feb 4: done.
- Feb 15: CSEF project deadline.

## Money
- **2026-12-04: the CSEF mini-grant is not running this year** (email from CSEF, per Vihaan). The $496.74 of grant items (*Akashiwo* $282 with shipping, Reef Legends order $75, peroxide kit, GF/F, acetone, cuvettes) need another source: borrow acetone/cuvettes from school, ask Meghana for GF/F, ask Ms. Grant about the school placing the *Akashiwo* order. *Akashiwo* stays in the plan (Vihaan, 2026-12-04).
- Mini-grant requested $496.74; actual prices of the grant items ≈ $611 (peroxide kit ~$109 vs $55, GF/F ~$122 vs $55). Tell the grant teacher.
- Live totals by Device vs Experiments are at the top of the supply sheet.

## Open items
- [ ] **After the 12-06 changes:** Carolina's reply (exact species, toxins, mL per bottle, ship to home or school; email drafted, call 800-334-5551); put the species on the fair forms before ordering; light level; how fast the mix grows at room temperature; the size of Ms. Dodita's Buchner funnel (school has one, 12-07; buy filters to fit); Mrs. Brown's written answer on collected water (nothing collected before it); Meghana's agreement to the measurement changes; supply sheet row for the mix; `bench_analysis.py`, firmware and diagrams still on the old plan. Items below that mention 36 tanks, Evans blue or *Artemia* predate these changes.
- [ ] **Diluted f/2 warm-up dose (12-07, L-085; DRAFT):** Ms. Fernandez's check; make the 1 mL in 99 mL stock; if cultures grow poorly in the screens, raise the dose and count the added nitrate (vitamins and metals are at 1/1000 of the f/2 dose, a stated limitation). The "warm-up N 0.06 mL" in Key numbers is now the diluted f/2 dose (0.6 mL per 6 L tank).
- [ ] **Starter culture age (checked 2026-12-05).** CSEF referred the project to its SRC on Nov 30; no approval email yet, so no culturing. The kit starter is 1 mL of dense culture in a 1.5 mL tube. The seller (algaeresearchsupply.com, "How to Culture Algae") says start within 24-48 h, and that a culture opened and lit "will hold for about a week"; "if it is green, it is alive". The kit arrived Nov 17, so it is past that. Check the tube colour and confirm the label says *Nannochloropsis* (the link Vihaan sent on 12-05 was the spirulina kit page). **Decision (Vihaan, 2026-12-05):** the tubes are still green, so he is starting the stock culture now from this kit instead of buying another; this is keeping the starter alive, not an experimental flask or tank, and no treatment or measurement for a hypothesis is done on it. Logged in `notes/LOGBOOK.md` (L-009, L-010); tell Meghana. Scale-up from 1 mL is slow (lag 1-10 days, then about 10% more volume a day, never dilute more than 1:4), so the stock culture, not the tanks, sets the earliest day 0.
- [ ] From the Ms. Grant meeting (2026-12-04): meeting with Ms. Grant + mom (mom may supervise at school or home); ask Mrs. Brown whether a parent can be Designated Supervisor and whether a location change (Westhill/home) needs new forms; home-scale fallback = 4 L tanks (needs a LOOP_PREREG amendment before inoculation).
- [ ] Still unset before the first screen: starting cells/mL, Evans blue protocol, heat-kill temperature/time, how the submerged head reads 36 tanks a day.
- [ ] Amendment 2 says "about 30" regrowth vessels for the peroxide screen; all 39 flasks + 3 checks is 42. Fix the estimate when the amendment is finalised.
- [ ] Meet Ms. Grant with the doc: room/benches, Designated Supervisor, break access, ~60 × 50 mL tubes, hot plate/water bath, Evans blue SDS for Form 3.
- [ ] CT DEEP reply (multiparameter meter, sonde side-by-side, chlorophyll lab samples); follow up Dec 3. Backups: school, Save the Sound, rent (ProDSS ~$552/week).
- [ ] Rinaldi questions (Setup Plan section 2).
- [ ] Mrs. Brown: how Forms 1/1A/1B are submitted (email drafted 11-29).
- [ ] Collect flasks: 27 × 1 L and 42 × 250 mL (+ spares; more if add-ons are run).
- [ ] Update `src/lab/bench_analysis.py` for amendment 1 (layouts, 3-dose H5, add-on arms) and re-run tests before the first screen.
- [ ] Setup Plan doc still says "mason jars" and the full screens; refresh it on the next pass.
- [ ] School has (Vihaan, 12-05; logbook L-027, L-029): acetone, nitrile gloves, bleach, pipettes, cups, H2O2 test kits and strips. Check the kit and strip ranges and how many tests are left. Supply sheet updated.
- [ ] Amendment 3 follow-up: take *Artemia* out of `src/lab/bench_analysis.py` + tests, `PROCEDURES.md`, `EXECUTION_PLAN.md`, `MATERIALS_LIST.md`, `00_CONTROL_LOOP.md`; Meghana to review the amendment wording.
- [ ] **Proposals to decide with Meghana (2026-12-05, nothing decided; written into the Full Procedure doc, tab 15, "Changes to talk through"):** (a) natural Sound water as the algae source or as one extra arm (ask Mrs. Brown whether open tanks of environmental water count as BSL-2; winter water is mostly diatoms, so aeration is expected to show little effect); (b) one combined device: air first, peroxide if the reading is still high after 48 h, air back on if DO drops after a dose; (c) fewer tanks: 14 (A, combined forecast, combined late), 18 (A, air, peroxide, combined) or 10 (A, combined), all n = 4 + 2 pilots; (d) one sensing head dipped in every tank daily, firmware needs per-tank loop state (it holds one tank today); (e) *Akashiwo*: pay, find a free dinoflagellate (ask NOAA Milford), or run aeration without one. Burlington State Fish Hatchery is freshwater trout, no algae. Each needs a pre-registration amendment before inoculation.
- [ ] **Partly manual switching (proposal, Vihaan, 2026-12-07 evening; pending Ms. Fernandez / Meghana; logbook entry L-092):** the device decides every treatment but switches automatically only one aerated tank's air and the peroxide dosing pump; the other aerated tanks get a manual air valve that Vihaan opens or closes on the device's instruction, and one dosing pump is moved by hand between peroxide tanks. Manual actions are logged with time and tank. Would save the seven 12 V air valves (about $128, none ordered) and most relay wiring. Limitation: cannot claim the device ran all tanks by itself. Not decided: which tanks are automatic, whether the 8-channel relay board is still bought, how instructions are shown. Hold the valve and relay-board order until settled (see `hardware/DEVICE_BRIEF.md` section 9).
- [ ] Order supplies; check guessed prices (boxes, jars, gang valves) and add links.
- [ ] **2026-12-07 evening, three PROPOSALS (none decided; pending Ms. Fernandez / Meghana; logbook L-094, L-095):**
  - (1) *Main culture, all three algae combined in every tank:* one dinoflagellate (which one not decided; Vihaan plans to phone Carolina Biological on 12-08 about species, toxins and volume; candidates discussed: *Amphidinium* sp. 153240 and *Gymnodinium* sp. 153260, $10.55 each) plus *Nannochloropsis* and *Thalassiosira*. Ms. Fernandez's reply: it "would basically simulate the natural conditions", do batch cultures, stagger them so there are replacements. Vihaan has not said it is final. If adopted it replaces "Carolina dinoflagellate mix in 10 tanks + 4 side tanks". Background: Carolina's own 2012 culturing booklet advises against culturing its mixtures because one or two species take over.
  - (2) *Tank layout (Claude's suggestion, not chosen):* fewer groups with repeats: 4 untreated; air at the forecast 2; air at the bloom 2; peroxide at the forecast 2; peroxide at the bloom 2; 2 flexible. Drops the 3-days-later arm and the combined treatment. Alternative: keep the 3 x 3 grid with one tank per cell. Claude checked the same day that no PASS/FAIL rule depends on the 3-days-later arm (Amendment 4 is descriptive and still a draft). What would change: the second sentence of the research question ("does starting earlier help": four tanks in order become three), the written prediction of the order, and the tank tables and diagrams.
  - (3) *Two extra freshwater tanks (from Ms. Fernandez, as Vihaan reported it):* "so we can see if our thing works in freshwater as well". Open: which tanks, which freshwater alga, which treatment, a freshwater medium, its own calibration, the fair forms, and whether the forecast model can run without salinity (`00_CONTROL_LOOP.md` lists salinity as an optional input).
- [ ] **Next steps as of the evening of 2026-12-07 (not decisions; day 0 is Claude's estimate):** meet Ms. Dodita the morning of 12-08 (funnel plate size, vacuum type, glass fiber filters, supervision; a Google Doc question list exists); phone Carolina on 12-08; order device parts from the Google Doc "Device Parts List (order 2026-12-08)" ($132.15 before shipping and tax; 8-channel relay board on hold); Ms. Grant can give the materials but the lab space is not settled (L-091); a trial jar of the three-algae mix once the dinoflagellate arrives; day 0 on Dec 21 is unlikely and early January is more realistic.

## Growth-rate literature check (2026-12-07)

**Status: FINDING, medium to low confidence.** A research agent searched the literature on 2026-12-07. No study matched the bench conditions: about 30-55 µmol photons m-2 s-1, 12:12 light, 20-23 C, air only, low nutrients.

- *Result.* *Nannochloropsis* growth is probably about 0.2-0.4 per day with gentle bubbling and lower in still water, not the 0.8-1.4 per day that `src/sim/method_params.csv` assumes for `mu_small` (that value came from *Micromonas*-type data). Going from 2.5 to 10 µg/L chlorophyll would then take about 3.5-7 days plus a 1-3 day lag, roughly 5-10 days, not 1-2.
- *Sources actually read.*
  - Lima et al. 2022, Appl. Sci. 12:5776 (*N. gaditana*, air sparged, 25 C): 0.28 per day at 20 µmol, 0.44 at 50, fitted mu_max 0.61.
  - Tamburic et al. 2014, PLoS ONE (*N. oculata*, 12:12, 20 C, ambient air, very bright light): 0.60 per day.
  - Rafay et al. 2020, Front. Mar. Sci. 7:77 (*N. gaditana*, 12:12, air only): 0.23 per day; growth continued after nitrate ran out.
  - Van Wagenen et al. 2012, Energies 5:731 (*N. salina*, CO2-fed): maximum 1.3 per day, K_I 37.
  - Hoffmann et al. 2010, Mar. Drugs (*N. salina*, 200 µmol continuous): 0.32 / 0.41 / 0.53 per day at 17 / 21 / 26 C.
  - Unverified (search snippet only): Spolaore et al. 2006 reported 0.86 per day near 52 µmol and 21 C.
- *Comparison (mostly unverified snippets).* *Thalassiosira weissflogii* about 0.6-0.8 per day at 35-65 µmol and 20 C; dinoflagellates about 0.25-0.6 per day. At this light the three may grow at similar speeds.
- *Not found.* No published experiment growing *Nannochloropsis* together with a diatom or a dinoflagellate. No nitrate or phosphate half-saturation constant for *Nannochloropsis*.
- *Consequence.* Claude had told Vihaan earlier that day that a *Nannochloropsis*-dominated tank would bloom in a day or two. That was based on the simulation value and is probably wrong. The simulation parameter was NOT changed (see the note in `LAYER2_SIM_RESULTS.md`).
- *Bloom pulse size (rough check, not a measurement).* Claude's arithmetic from a general rule of thumb of about 1-2 µg chlorophyll per µmol nitrogen: the bloom pulse of about 7.1 µM N supports roughly 7-14 µg/L chlorophyll, so it may only just reach the 10 µg/L bloom line. The trial jar (already planned; it decides whether the pulse is multiplied) settles this.
