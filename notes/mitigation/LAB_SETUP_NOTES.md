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
- [ ] Order supplies; check guessed prices (boxes, jars, gang valves) and add links.
