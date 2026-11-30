# Loop-run pre-registration: the items `BENCH_PREREG.md` leaves open

**Started 2026-11-29. Status: written before any flask or tank has been inoculated.**

`BENCH_PREREG.md` fixes every endpoint, mark and decision rule for the two loop runs. This file may
only fill in the four items it leaves open, each by the rule written there:

1. the tank volume;
2. the loop culture for each run (chosen by the aeration screen S1 and the peroxide screen S3);
3. the peroxide loop dose (chosen by S3);
4. `C_ok` and the pH ceiling (set from the pilot tanks before nutrients-in on day 21).

Nothing here can change an endpoint, a mark or a decision rule in `BENCH_PREREG.md`. Each item is
dated when it is fixed. An item fixed here is changed only by a dated amendment at the bottom.

## 1. Tank volume: FIXED 2026-11-29 (Vihaan), 6 L

- **Every loop tank holds 6 L of Sound-matched water** (both runs, all arms A-D and the pilots). This
  is inside the 4-10 L range in `BENCH_PREREG.md` B4.
- **Why 6 L and not 10 L:** sampling over 45 days still takes only about 10% of the water; the
  peroxide pulse (0.8 mg/L = 4.8 mL of the 0.1% working solution per tank) is still large enough for
  the peristaltic pump to deliver accurately; and it cuts salt, water and air by about 40%, which
  makes the 36-tank setup affordable.
- **What follows from it** (arithmetic only; no rule changes):
  - Aeration: 0.6 L/min per litre = **3.6 L/min per tank**; up to 12 treated tanks = about 43 L/min.
  - Peroxide pulse: 0.8 mg/L × 6 L = 4.8 mg = **4.8 mL of 0.1% H₂O₂** (0.16 mL of 3%). Pump seconds are
    set from the P7 weight calibration.
  - Nutrients scale by 0.6 from the per-10 L values in `PROCEDURES.md` / `WATER_RECIPE.md`:
    warm-up nitrate 0.06 mL, phosphate 0.65 mL, silicate 0.19 mL; bloom pulse (day 21) nitrate
    0.61 mL, phosphate 0.61 mL, silicate 2.99 mL per tank.
  - The `volume_L` column in the tank log is 6 for every tank; `bench_analysis.py` reads it from the
    data (mg of H₂O₂ dosed = dose × volume).
- **Containers:** clear plastic storage boxes (8 qt or larger) with the lid set on loosely, on school
  lab benches.
- **Limitation, stated now:** the Layer 2 simulation assumed 10 L tanks. The treatment rates are per
  litre (air flow, mg/L dose), so the simulated effects should carry over, but sampling removes a
  larger share of a 6 L tank (about 10% vs 6%). Water removed for samples is logged.

## 2. Loop cultures: OPEN (fixed by S1 and S3; `BENCH_PREREG.md` B1 and B2 "What it decides")

## 3. Peroxide loop dose: OPEN (fixed by S3; `BENCH_PREREG.md` B2)

## 4. `C_ok` and the pH ceiling: OPEN (fixed from the pilot tanks before day 21; `BENCH_PREREG.md` B4 and open question 4)

## Amendments

None yet.
