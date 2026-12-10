# Device brief (read this first in a device chat)

Written 2026-12-07 for a chat that works only on the device. It says what exists, what is left,
what the device must do in the tank run, and where everything lives. **Keep this file current:**
when something is built, tested or decided, update the matching line and its date.

Things marked "not recorded" are not known. Ask Vihaan; do not guess.

## 1. What the device is

An ESP32 that reads a tank's chlorophyll with a homemade submerged fluorometer, runs the bloom
forecast on the chip, and switches a treatment (air pump or peroxide dosing pump) on and off by
fixed rules. In the bench experiment it is in charge of 11 treated tanks for 45 days.

## 2. What exists today

| Part | State | Where |
|---|---|---|
| Sensing head (submerged, no cuvette: blue LED + TSL2591 behind a glass window, red filter, black shroud) | **Built** (Vihaan, reported 2026-12-07, logbook L-058). In-water check (Vihaan, reported 2026-12-07, logbook L-062): counts rose linearly as more spinach water was added; no response to green food dye or milk. Not recorded: the date, the numbers, the settings, the kind of water, any reading in seawater or in the *Nannochloropsis* stock. **Not calibrated.** | `hardware/sensing_head/` (STLs, `make_head.py`, print sheet and parts list in `README.md`) |
| ESP32 firmware | Runs the forecast model, the sensors, the ON/OFF rules for **one** tank, a web page, a dashboard link, a demo replay. Boot self-test compares the chip with Python. Safety pass 2026-12-08 (section 6a) and tank mode the same day (`tank on`, `take`; section 6b): **compiled, tested on the PC, not run on a board.** | `hardware/buoy_esp32/` (`buoy_esp32.ino`, `loop_control.h`, `features.h`, `bloom_model.h`, `README.md`) |
| Treatment rules in C++ | Ported from the old Uno and checked against the Python controller (`check_loop_port.py`, 0 mismatches when last run on 2026-12-08; file unchanged since 2026-10-10) | `hardware/buoy_esp32/loop_control.h`, `src/sim/loop_controller.py` |
| pH channel | Calibrated once on 2026-10-14 (6.86 buffer 2.103 V, 9.18 buffer 1.955 V). Logged only; not a model input | `hardware/ph_offset_tune/` |
| Calibration calculator | Turns spectrophotometer absorbances and head readings into `blank` and `chlk` | `src/lab/chl_calibration.py`, `tests/test_chl_calibration.py` |
| Old Uno alerter | Retired. Its two-pump dosing code (`USE_DOSER`) was **not** ported to the ESP32 | `hardware/alerter_uno/` |
| Treatment housings (CAD only) | **Designed 2026-12-07; nothing printed.** One pod and its lid (`case_air`, `lid_air`) were emailed to the friend to print on 2026-12-07 (Vihaan, logbook L-098); not printed yet as far as reported. **After the 2026-12-08 decisions (L-113, L-115 to L-117: the dose goes straight in from the pump tube, one automatic tank with air and peroxide) only the pod and its lid still match the bench plan.** The tray, the combined body, the hose holders, the intake screen and the bed files belong to the full dosing module (now a later demonstration, with a different pump) and should not be printed; a stand for one dosing pump and its bottle, and a holder with a clip for the thin dosing tube, are not drawn yet (they wait for the tank box rim and the bottle size). What follows describes the 2026-12-07 design. A pod for one 12 V air valve, a tray with a bottle cup for the dosing pump and the circulation pump, the two in one body, tank-rim holders for the tubes, an intake screen. A dry run on the computer (`simulate.py`: each file printed layer by layer, each part moved into place, how far off each seller size can be) passes on the final files (2026-12-07), a real slicer (PrusaSlicer) slices all nine files with supports off and no warning, and every seller size was checked against its page again. The parts are also laid out a full bed at a time for the two printers on offer (`make_plates.py`, files in `plates/`): 6 print passes on a 220 mm bed (Ender-3 V3; 1 more for the three optional holders) or 5 on a 256 mm bed (Bambu A1), the first pass being a one-tank fit test (pod, lid, holder, screen); all 12 bed files slice with no warning. The bed files assume seven air pods (L-076). Under the partly manual proposal (section 9, items 4 and 5) the run needs one pod, about 0.8 kg and 28 hours in all, and the tank layout is also under discussion, so only the fit-test bed (`plate_1`) should be printed until both are settled. **No bought part has been measured**, the tank rim width is a guess, and the circulation pump and flow switch are not chosen. The flow switch, tee and check valve go on the outlet hose outside the tray. The water hose is assumed to be 5/16 in ID (R385-type pumps have 8 to 8.5 mm barbs). | `hardware/treatment_housings/` (`make_housings.py`, `simulate.py`, `make_plates.py`, STLs, bed files in `plates/`, print sheet in `README.md`) |

Pins (from `buoy_esp32.ino`): onboard LED 2, relay 1 (air valve) 26, relay 2 (dosing pump) 27
(added 2026-12-08), DS18B20 temperature 4 (4.7 kOhm pull-up to
3.3 V), fluorometer LED 25 (through a transistor), pH 34 (through a 2 x 10 kOhm divider), I2C SDA 21
and SCL 22 (TSL2591). Build flags at the top of the sketch: `USE_TSL2591 1` and `AUTO_GAIN 1` are
on; `USE_DS18B20`, `USE_EZO_EC`, `USE_PH`, `USE_WIFI` and `USE_LCD` are 0 in the committed file.
The serial commands (`blank`, `chlk <k>`, `pulse <s>`, `out one|air|pulse|both`, and the rest) are listed in the comment at
the top of the sketch and in the README. Added 2026-12-08: `stop` / `arm`, `polarity low|high`,
`relaytest`, `dry on|off`, `minread <n>`, `reset yes` (section 6a); `tank on|off` and `take` (section 6b).

## 3. Parts not bought yet (supply sheet, 2026-12-07)

| Part | Count | Price on the sheet |
|---|---|---|
| Peristaltic dosing pump 12 V (Adafruit 1150) | 2 | $24.95 each |
| Dosing module parts (circulation pump, jug, check valve, tee, flow and float switch, 2-channel relay, tubing) | 1 set | $64.00, an estimate |
| 12 V air valve (Atlantic Valves RSC-2-12VDC), approved to buy 2026-12-07 (L-093), not ordered | 1 | $18.25 |
| 8-channel 5 V relay board | 1 | $10.99 |

**One air valve is approved to buy; the other six valves and the 8-channel relay board stay on hold**
until the partly manual switching proposal (section 9, items 4 and 5) is settled (2026-12-07; Vihaan
approved the one valve that evening, L-093). The two dosing pumps and the dosing set are not
affected: one pump is needed either way, and the second is a spare or for the pump test (Claude's
reading, not confirmed by Vihaan). With the relay board on hold, the amount to order is $132.15
before shipping and tax ($49.90 pumps + $64.00 dosing set estimate + $18.25 valve).

**Nothing in this table is ordered** (Vihaan, 2026-12-07). He plans to order on 2026-12-08 from the
Google Doc "Device Parts List (order 2026-12-08)" (id `16dlDXVo5FRkFiQj4jvxUv6eF2JBwviIPEPzi4vk7b0A`),
which splits the dosing set into nine items (estimates from `notes/mitigation/MATERIALS_LIST.md`;
only the Adafruit pump price was checked that day) and lists things to check before buying.

**Ordered 2026-12-09** (order confirmation emails read that day; this replaces "nothing is ordered"
above). The bench run doses straight into the tank, so the circulation pump, flow switch, float switch,
tee, jug and the 8-channel relay board were not bought.

| Seller | What | Parts | Paid (shipping and tax in) |
|---|---|---|---|
| Adafruit | 3 dosing pumps (1150), 1 spare pump tube (3659), 1N4001 diodes 10-pack (755) | $79.85 | $92.48 |
| Electric Solenoid Valves | 1 air valve RSC-2-12VDC (5.5 W coil on the product page, so about 0.46 A at 12 V) | $18.25 | $24.20 |
| ProtoSupplies | 1 two-channel relay RLY-2, 1 barrel jack to screw terminals (5-pack) | $5.08 | $13.03 |
| US Plastic | 1 check valve 64046 (1/8 in barbs) | $1.20 | $9.77 |
| | **Total** | **$104.38** | **$139.48** |

The air valve was marked shipped the same day. Nothing has arrived. Still to buy at a hardware store:
two 1/4 in male NPT x 3/16 in hose barbs and thread tape. Returns need unused parts (Adafruit:
unopened), so test that the valve passes 2.4 L/min of air before its leads are cut or wired.

The live list is the Google Sheet "Westhill Algae Lab - Supply List"
(id `1tb2EYjCVKs7Y4btQuE4JYmLMr_37Sv5ddqhl0Lv93mI`). Shipping time, not build time, is the slow step.

## 4. Deadlines

Dates assume tank day 0 is Dec 21. The dinoflagellate culture will probably push day 0 later (the
limit is about Dec 28); everything except the first calibration slides with it.

| By | What must work | Why |
|---|---|---|
| About Dec 13 | Head gives steady readings in water; calibration to µg/L on *Nannochloropsis* | The 10 µg/L bloom line is in real units |
| Dec 14 to 18 | Head reads flasks every day | Both screens are read with the sensor |
| Before any tank is dosed | Dosing pump test passed (procedure section 10) | Written rule |
| Tank day 0 | One reading per tank per day, stored per tank | Warm-up means come from days 14 to 21 |
| Tank day 21 (Jan 11 if day 0 is Dec 21) | Forecast, arms, switching and safety stops for 11 tanks | The device starts deciding |

The procedure doc says the pump test and the final device check happen before day 0. Doing them
during the warm-up is a change to the written plan; it has to be written down before day 0. Raise
this with Vihaan, do not decide it.

## 5. What the device must do in the tank run

The rules are in `notes/mitigation/PROCEDURES.md` (section 11, a mirror of the procedure Google Doc)
and `notes/mitigation/BENCH_PREREG.md` (Amendment 4, sections 1 to 10, and Amendment 6 on the tank
size; both **drafts, not in force**). Read those before changing any rule. In short:

- **14 tanks, 4 L each** (6 L until 2026-12-09; see the note under this list). 3 untreated. 9 dinoflagellate-mix tanks: three start times (at forecast,
  3 days later, at bloom) by three treatments (air and peroxide, air only, peroxide only). 1
  *Nannochloropsis* tank with peroxide and 1 *Thalassiosira* tank with air, both starting at forecast.
- **Daily:** read every tank (chlorophyll, oxygen, temperature, salinity; pH logged) and run the
  forecast for each treated tank.
- **Forecast fires** the first day p reaches 0.45.
- **Start:** at-forecast arm, the day it fires. 3-days-later arm, 3 days after, or the day the tank
  passes 10 µg/L if that comes first. At-bloom arm, the first day above 10 µg/L whatever the
  forecast said.
- **Backup rule:** the reading rose 2 days in a row and is more than 2 times the warm-up mean, and
  the forecast still has not fired 2 days later. Then the rule is the start signal, and the log says so.
- **Treatment:** air runs in 24 hour rounds. Peroxide is one 0.8 mg/L dose, then a check 24 hours
  later; a dose goes in only if 0.5 mg/L or less is left (read by hand). Combined: air stays on for
  the whole episode, with a dose at 0, 24 and 48 hours.
- **Off:** all three true: p under 0.36, reading under 10 µg/L, reading not rising. Also off at the
  limit (192 hours of air, or 3 doses), or when the reading is under 80% of the warm-up mean for 2
  days in a row.
- **Restart:** after off, keep watching; a new episode starts if the forecast climbs again.
- **Safety stops:** oxygen under 4 mg/L (peroxide off, air stays on or comes on); pH under 7.6 or
  over the upper limit (the same alga's untreated tank's highest pH + 0.2, held between 8.6 and
  9.0); peroxide left over 2.8 mg/L (no more doses this episode; Vihaan sends this stop by hand).
  Every stop is logged and the tank stays in its group.
- **Report per tank:** hours of air, number of doses, the day the forecast fired, the day the tank
  passed 10 µg/L.

**Note, 2026-12-09 (Vihaan, logbook L-128 and L-129; draft Amendment 6, not in force): 4 L tanks,
and the run is most likely at home.** The school lab is probably not available; school is still
being tried. Every setting is per litre, so no rule changes. What changes for the device:

- **Peroxide dose:** 0.8 mg/L x 4 L = 3.2 mg = **3.2 mL of the 0.1% solution** (was 4.8 mL). The
  `pulse` seconds are 3.2 mL divided by the measured pump rate. The pump rate is not measured yet,
  and whether the pump delivers a dose this small accurately is what the pump test checks.
- **Air:** 0.6 L/min per litre x 4 L = **2.4 L/min per aerated tank** (was 3.6 L/min); seven tanks
  need about 17 L/min.
- **Sampled water:** water taken out of a tank for a sample is replaced by hand with the same
  volume of seawater and logged. Nothing for the device to do.
- **Water depth, not checked:** 4 L is shallower than 6 L. Whether the sensing head and the air
  stone sit fully under water depends on the tank box, which is not bought. The treatment-housing
  dry run still assumes 6 L (`hardware/treatment_housings/simulate.py`, `LITRES = 6.0`, and
  `WATER_DEPTH` in `make_housings.py`; 6 L came out 67 to 74 mm deep there), so the depth and the
  holder-arm height have to be worked out again for 4 L before anything is printed for a tank.
- **At home:** the device would use home Wi-Fi or a hotspot, and plug in through a GFCI outlet or a
  portable GFCI adapter (procedure section 12).

If this summary and those two files disagree, the files win; fix this summary.

## 6. Gaps between the firmware and that plan

Found by reading the code on 2026-12-07. Only gaps 5 and 7 have been worked on (2026-12-08, see
those items). The safety pass of 2026-12-08 is in section 6a; it closes none of these gaps.

1. **One tank only.** `LoopCfg`, `LoopState`, the history and the calibration are single copies.
   The run needs a separate record for each of 11 treated tanks (arm, treatment, warm-up mean,
   state, log), plus readings for the 3 untreated tanks.
   **Decided 2026-12-08 (Vihaan): the board stays a one-tank device.** It runs the rule for the
   automatic tank only; the laptop runs the same rule for the other treated tanks from the tank
   log and he switches them by hand (section 6b). So this gap is no longer to be closed in firmware.
2. **No arms.** There is no "3 days later" delay and no "at bloom" start. The existing modes are
   F (forecast), R (rule) and H (handover, which is the backup rule).
   2026-12-08: still none in the firmware. The laptop tool has both starts for the hand tanks
   (section 6b), so the automatic tank has to be an at-forecast tank.
3. **Check interval and limits.** Defaults are `X = 3` days and MAX_ON = 4 X days. The plan is a
   24 hour check, 192 hours of air or 3 doses.
4. **Bloom line.** `cOk` defaults to 5.0; the plan uses 10 µg/L.
5. **Combined treatment.** Was: one relay, either held on (air) or pulsed (`pulse <s>`).
   **Written 2026-12-08 for one tank (the automatic tank); compiled the same day, not run on a board.** The
   sketch now has a second relay output on GPIO 27 and a saved setting, `out one|air|pulse|both`
   (default `one` = the old single relay on GPIO 26, unchanged). With `out both`, relay 1 (GPIO 26,
   air valve) is held on for the whole episode and relay 2 (GPIO 27, dosing pump) runs `pulse <s>`
   seconds at START and at each check day that continues the episode. The ON/OFF rules were not
   touched (`loop_control.h` unchanged; `check_loop_port.py` 0 mismatches on 2026-12-08). Both
   relays are switched off first thing at boot. PC check of the output lines only: 288 rows, 0
   differences. Still open: the relay polarity is now a saved setting (`polarity low|high`, section
   6a); its default is still `high`, and the RLY-2 needs `polarity low` sent once; the episode has one limit (`maxon`), not the plan's separate 192 hours of air and 3
   doses (gap 3); the oxygen stop "peroxide off, air stays on" is not automatic (by hand: `out air`);
   the pump's seconds per dose are not measured. Wiring is in `hardware/buoy_esp32/README.md`.
6. **Dosing module.** Prime, dose, flush, no-flow stop and "REFILL" exist only in the Uno sketch.
   The pump test needs them on the ESP32.
7. **Outputs.** One relay pin (26). Up to 7 tanks get air at once, and several get doses.
   If the partly manual proposal (section 9, items 4 and 5, 2026-12-07, pending Ms. Fernandez) is
   adopted, the need drops to one air output and one pump output; the other tanks need only a
   printed or serial instruction and a manual-action log.
   2026-12-08: the sketch now has those two outputs (relay 1 on GPIO 26 for the air valve, relay 2
   on GPIO 27 for the dosing pump; see gap 5). Compiled, not run on a board. It still handles
   one tank only (gap 1), and it does not yet print instructions for the hand-switched tanks.
   Later on 2026-12-08: the instructions for the hand-switched tanks come from the laptop
   (`src/lab/tank_decisions.py`, section 6b), not from the board.
8. **One head, many tanks.** One head, carried from tank to tank (Vihaan, 2026-12-07). Not
   decided: how each reading is tied to its tank, and how the head is rinsed between tanks so it
   does not carry cells or peroxide from one tank to the next.
   2026-12-08: the tie is now fixed. The automatic tank's reading is stored on the board by `take`
   (tank mode); every other tank's reading is typed into the tank log under its `tank_id`. The
   rinse between tanks is still not decided.
9. **Safety stops.** `safetyStop` exists in the state; the oxygen, pH and peroxide rules above are
   not wired to sensors. The manual `stop` now acts at once and holds until `arm` (section 6a), so
   a stop sent by hand works; it switches off air and peroxide together, which is not the oxygen
   rule ("peroxide off, air stays on": still `out air` by hand). There is no oxygen meter yet: Vihaan wants to borrow a multiparameter
   meter, lender not known (2026-12-07). Oxygen may be typed in by hand.
10. **Calibration values.** `blank` and `chlk` are unset until calibration day, so the board cannot
    give a real forecast yet.
11. **`src/lab/bench_analysis.py`** was rewritten for the 14-tank, sensor-only plan on 2026-12-07 (38 tests pass with
    `pytest -p no:zarr`). It needs the calibration slopes (`--chlk`), the expected size order and the
    peroxide kit's lowest step as inputs; none is measured yet.

## 6a. Firmware safety pass (2026-12-08)

A code review found seven problems; all seven were confirmed in the code and fixed in
`buoy_esp32.ino`, `replay_demo.py` and `dashboard.py`. **No treatment rule was changed**
(`loop_control.h` untouched; `check_loop_port.py` 2,000 scenarios, 0 mismatches). **Compiled for the
ESP32 with the file's own flags (`USE_TSL2591 1`, the rest 0): no errors. The builds with Wi-Fi, the
other sensors and the LCD, and the build with no sensors, were NOT compiled** (the computer ran low
on memory and stopped them; later the same day, with tank mode added, both compiled with 0 errors,
the full build at 91% of the program space, section 6b). **Tested on the PC only; nothing run on a board.** Details, the
command table and the relay bench check are in `hardware/buoy_esp32/README.md` ("Safety pass").

1. **One reading per day.** New saved setting `minread <n>` (default 48, the training rule; the
   bench tanks use 1; Vihaan's decision, 2026-12-08). Every stored day logs its reading count
   (`DAY` line and `readings=` on the `L` line). **This differs from training (48 or more readings
   a day) and must be said in the write-up.** Not solved: the board still samples by itself every
   15 minutes and closes a day at the first reading after midnight, so a hand-carried head needs a
   "store this reading now" command and a way to stop the automatic readings. Not written; it
   belongs with gap 1. **Written later the same day: tank mode, section 6b.**
2. **`stop`** switches both relays off at once (a running pulse is cut and logged), is saved over a
   reboot, is kept when the tank is idle, and holds until `arm`. `reset` does not clear it.
3. **Relay polarity** is a saved setting (`polarity low|high`, default `high`); the boot log says
   which pin level means ON; both relays are driven OFF before anything else at boot; `relaytest`
   clicks each relay for 1 s. **The RLY-2 needs `polarity low`.**
4. **Demo and replay are dry.** Typed `day` lines and `demo` do not switch the relays unless
   `dry off` was sent since the last boot, are never saved, and are refused on a board that holds
   sensor days. `reset` needs `reset yes` on such a board. `replay_demo.py` needs `--reset`.
5. **Typed values** are checked (`ton abc` no longer sets T_on to 0); `pulse` is 0 to 300 s; a
   timer ends the pump pulse on time even while the board is busy with Wi-Fi or a reading.
6. **Missing warm-up mean** is warned about at boot, in `loop` / `status` and on each `START`.
7. **Bad chlorophyll readings** (sensor silent on I2C, saturated, negative) are left out of the
   day and counted.

Also: `skip` is saved at once; a clock restored after a restart is flagged; the dashboard's `/cmd`
needs a token; `loop` notes when MAX_ON is not a multiple of X.

To check on the real board (none done): both relay lights dark through the whole boot with the
RLY-2 and `polarity low`; `relaytest`; a `pulse` really ends on time while a bulletin is being sent
(Wi-Fi build); `stop` survives pressing EN; the I2C check reports an unplugged TSL2591 and does not
slow or disturb normal readings; the 300 s pulse limit suits the pump once its seconds per dose
are measured.

## 6b. Tank mode and the hand-tank list (2026-12-08)

Decided by Vihaan on 2026-12-08: (a) on the bench one reading per day is the day's value, and the
log states the reading count; (b) the ESP32 runs the treatment rule for one tank, the automatic
tank (air + peroxide, `out both`); (c) for the other treated tanks the laptop runs the same rule
from the readings he logs and tells him what to do by hand.

**State: firmware compiled for the ESP32 (three builds, each with 0 errors: the file's own flags, no sensors, and Wi-Fi + all sensors + LCD); firmware and laptop tool tested on the PC
only; nothing run on a board, no real reading, no real tank.** No treatment rule was changed
(`loop_control.h` untouched; `check_loop_port.py` 2,000 scenarios, 0 mismatches on 2026-12-08).

**Firmware (`buoy_esp32.ino`; details and the daily steps in the README, "Tank mode").**

| Command | Default | Does |
|---|---|---|
| `tank on` / `tank off` | `off` (buoy, unchanged) | `on`: no automatic readings, nothing closes a day at midnight. Saved |
| `take` | (none) | Tank mode only: 5 quick reads, their mean stored as today's value, forecast scored, loop stepped at once; `L` line says `readings=1 quick=5`. Once per calendar day |

- The storing command is `take`, not `read`: `dashboard.py` sends `read` every 3 seconds, and the
  web page has a Read button, so a storing `read` would have stored whatever the head saw first.
  `read` still only shows a reading.
- A second `take` on the same day is refused and changes nothing. There is no redo: the first one
  has already stepped the loop and may have dosed the tank.
- `take` stores nothing if any quick read failed, saturated or was negative, if `blank` / `chlk`
  are unset, or if the clock is unset or was restored after a restart (send `date` first; without
  Wi-Fi this is needed after every restart, and opening the Serial Monitor usually restarts the board).
- `stop` / `arm`, dry mode, the rejection of bad reads and the rest of section 6a apply unchanged.
  A `take` is a real reading, so it is never dry.
- **What the forecast needs per day:** one chlorophyll value. Lags and rolling means come from
  the earlier stored days of the same tank. Temperature and salinity are used only if those
  sensors are built in; oxygen is always missing on the board; climatology only if `clim` was
  loaded. Missing inputs get the model's training medians inside `bloom_prob()`, as on any buoy
  day. Nothing is typed in or invented. With the committed flags the automatic tank's forecast
  runs on chlorophyll and the month only.

**Laptop tool (`src/lab/tank_decisions.py`, tests in `tests/test_tank_decisions.py`).** Reads the
tank log (the `bench_analysis.py` format), and for the chosen date prints each tank's action in
plain words and the event rows to add (`FORECAST`, `START`, `ON`, `PULSE`, `SKIP`, `OFF`,
`OFF_FLOOR`, `STOP_MAX_ON`; all accepted by `bench_analysis.py`).

- The ON/OFF rule is imported, not rewritten: `alerter_link.Reference` (the mirror that
  `check_loop_port.py` checks against `loop_control.h`), run with T_on 0.45, bloom line 10 µg/L,
  24 h checks, mode H (forecast with the backup rule), floor 0.8 x the warm-up mean (days 14 to
  21), MAX_ON 8 days of air or 3 days of peroxide. `Reference` got two optional arguments for
  this (`t_on`, and `start` for the arm starts); with neither given it behaves as before.
- The forecast is the release model (`../hab-bloom-predictor-narragansett/release/`
  `narragansett_bloom_model_v2.joblib`) scored through `replay_demo.py`'s copy of the board's
  feature rules, one tank at a time, from that tank's own logged days.
- **New logic that is in neither the firmware nor the old mirror** (each marked NEW in the file):
  the at-bloom start (first day above 10 µg/L), the 3-days-later start (3 days after the start
  signal, or above 10 µg/L first), doses only on the first 3 days of an air + peroxide episode,
  and the checks before a dose (peroxide left 0.5 mg/L or less; none for the rest of the episode
  once it was above 2.8; none while oxygen is under 4 mg/L). It also flags pH outside 7.6 to the
  upper limit and oxygen under 4 mg/L, and treats a logged `SAFETY_STOP` row as treatment off.
- **It does not guess.** No usable reading today (none, no blank, or below the blank): `NO
  DECISION` for that tank. A missing earlier day: flagged and stepped over, as the board steps
  over a day with no row. No calibration slope for an alga, an unknown arm, or rows that disagree
  on the date of day 0: it stops and decides nothing.
- **Tested (2026-12-08, PC, made-up logs):** 16 tests pass. One of them builds `loop_control.h`
  with g++ and compares an at-forecast tank with it over 40 random runs (more than 600 tank-days,
  0 differences). Separately, the laptop forecast was compared with the firmware's own model and
  feature code compiled on the PC: 263 tank-days, largest difference in p 5e-7, 0 alert
  disagreements. Not tested: a real log, the real calibration, any tank.

**Open, for Vihaan (nothing below is decided):**

1. **Forecast inputs are not the same on the two sides.** The board gives the automatic tank's
   forecast chlorophyll only (plus temperature if the DS18B20 is built in). The laptop's default
   gives the hand tanks chlorophyll, temperature and oxygen from the log (`--inputs chl,temp,do`).
   Salinity is not a column of the tank log, so neither side has it (the model then uses its
   median, 28.2; the tanks are mixed to 27.5). Choices: run the laptop with `--inputs chl` so all
   tanks match the board, or accept the difference and say so; and whether to give `--sal 27.5`.
2. **How the plan's wording was read** (PROCEDURES section 11, Amendment 4 section 3; change the
   tool if any is wrong): a 3-days-later tank that passes 10 µg/L starts that day even if no start
   signal has come; the arm's delay applies to a tank's first episode only, and a restart after
   OFF follows the forecast in every arm; an air + peroxide episode can run 192 h of air with
   doses on its first 3 days only, and a skipped dose is not given later; nothing starts before
   day 21 (a warm-up forecast is logged as a false alarm and does not start the 3-day wait) or
   after day 40.
3. **The automatic tank cannot follow all of that.** The board has no day-21 or day-40 limit, no
   dose check, and one limit for the episode: `maxon 3` ends the air at 72 h, `maxon 8` lets the
   pump run on up to 8 days unless `skip` is sent before each `take` from the fourth day on. By
   hand for now: keep `stop` latched through the warm-up and send `arm` before day 21's `take`;
   send `skip` before `take` when more than 0.5 mg/L is left. Which `maxon` to use is his call.
4. **The 2.8 mg/L stop in the log.** `bench_analysis.py` counts a `SAFETY_STOP` row as the end of
   an episode, and the tool treats one as "treatment off". The 2.8 rule only ends the doses, so
   the tool takes it from the `h2o2_mgL` value and prints `SKIP`. If that stop should be counted
   under "safety stops", `bench_analysis.py` needs a way to log a stop that does not end the
   episode (not changed).
5. **The reading count in the log.** The tank log has no column for it. The board prints
   `readings=1 quick=5`; it can go in `notes`, or in a new column (extra columns do not upset
   `bench_analysis.py`).
6. **The tool works every day out again from the readings.** It assumes each hand action it
   printed was done, and the same `--chlk`, `--inputs` and `--sal` every day. A new calibration
   slope in the middle of the run would change what it says about earlier days.
7. Is `take` with no redo acceptable, or should a redo exist, and what should it do?

## 6c. Clock module, DS3231 (2026-12-09)

Vihaan found two DS3231 clock modules in his parts box (L-133; blue board, CR2032 coin cell). The
firmware now uses one, so the date no longer has to be typed after a power cut on the bench (no Wi-Fi).

- **Flag:** `USE_DS3231`, default 1. No library (Wire only), I2C address 0x68, on the same SDA 21 /
  SCL 22 wires as the light sensor. A missing module is reported at boot and the board works as before.
- **Wiring:** VCC to the ESP32's **3V3** pin (not 5 V or VIN), GND to GND, SDA to GPIO 21, SCL to
  GPIO 22. The 32K and SQW pins stay empty. At 5 V the module's pull-ups would put 5 V on the ESP32's
  data pins, and its charging circuit would try to charge the CR2032 (Claude's note on this style of
  board; not checked on his).
- **How it works:** `date yyyy-mm-dd hh:mm` sets the board's clock and saves it to the module. Every
  boot reads the module first and sets the board's clock from it. The module's time is trusted only
  if its "oscillator stopped" flag is clear; a new module or a flat coin cell sets that flag, and the
  board then says so and falls back to the old behaviour (last saved time, with the warning) until
  `date` is sent once.
- **Commands:** `rtc` prints the module's time next to the board's. `status` has an `rtc:` line.
- **Not done:** Wi-Fi time (NTP) is not copied to the module; only `date` sets it. The module holds
  UTC, so daylight saving needs nothing.
- **State:** compiled for the ESP32 on 2026-12-09. **Not run on a board, and no module is wired.**
  First check when it is wired: boot (expect "found, but its time was never set"), send `date`, then
  `rtc`, unplug USB for a minute, plug in again and confirm the boot line "clock set from the DS3231".

## 7. Calibration, in one paragraph

Filter a culture, extract in acetone, read the extract on the school spectrophotometer, make a
dilution series, read each step with the head, and fit `blank` and `chlk`
(`notes/mitigation/EXECUTION_PLAN.md` section 14; procedure P5; `src/lab/chl_calibration.py`).
It is done twice: on *Nannochloropsis* about Dec 13 and on the dinoflagellate mix later. There is
no lower-limit test and no hemocytometer cross-check (Vihaan, 2026-12-06). Use real cultures and
glass cuvettes with acetone. This step is important and must not be skipped.

**Note, 2026-12-09 (logbook L-128, L-129):** there is no instrument for this yet. The school
colorimeter stops at 635 nm, and the method needs readings at 750, 664, 647 and 630 nm. A
spectrophotometer or spectrometer covering 630 to 750 nm has to be borrowed; none is found. The
PASCO Wireless Spectrometer PS-2600 would cover it on paper (380 to 950 nm per pasco.com); it ships
with plastic cuvettes, so glass ones are still needed, and the culture should be dense because a
faint extract reads too low. Where the acetone steps are done is not settled: at home only if Mrs.
Brown confirms the forms allow it (not cleared), otherwise an afternoon in a lab.

## 8. Rules for working on this

- **Wiring:** whenever you tell Vihaan how to wire something, also draw it with the
  `mcp__wiring__draw` tool and keep the pin list identical to the drawing.
- **Logbook:** when Vihaan reports doing something, have a background agent append an entry to
  `notes/LOGBOOK.md` following the rules at the top of that file. Never edit an old entry or guess.
- **Procedure Google Doc:** do not edit it unless he says to. Talk first.
- **Rules of the experiment:** do not change a threshold, a limit or a rule to fit the hardware.
  If the hardware cannot do what section 5 says, tell him; a change needs a dated amendment
  before any vessel is inoculated.
- **`bloom_model.h` is generated** in the Narragansett fork. Do not edit it by hand.
- **Python:** use `~/anaconda3/python.exe` (the `hab` env is broken).
- **Git:** commit only when asked. Everything is on `main`.
- **Never claim** the device is calibrated, validated on real water, or safe for animals. Say what
  was tested.
- **End of session:** update `notes/SCIENTIFIC_METHOD.md` and this file.

## 9. Open questions for Vihaan

Answered 2026-12-07: the head has been in water (section 2); one head, carried between tanks
(section 6, gap 8); nothing is ordered (section 3).

1. What does the head read in plain seawater and in the *Nannochloropsis* stock? Were the
   spinach-water numbers written down?
2. Who lends the multiparameter (oxygen) meter, and does it log or is it read by hand?
3. Pump test and final device check before day 0 as written, or during the warm-up with a written
   change? Vihaan is undecided (2026-12-07).
4. Air switching: **decided 2026-12-07 (L-076)**. One big air pump stays, and a 12 V valve on each
   of the 7 air lines is switched by the relay board. Valve the housing is drawn around, **not
   ordered and not tested**: Atlantic Valves RSC-2-12VDC ($18.25 on 2026-12-07; opens with no inlet
   pressure; rated to stay on; 5.5 W). Seven draw about 3.2 A at 12 V, more than the 2 A adapter.
   The cheaper U.S. Solid valves are rated for under 8 hours on. Suggested to Vihaan: order one
   and test it before buying seven. Still open: his go-ahead, and whether it passes 3.6 L/min
   (2.4 L/min since 2026-12-09, when the tanks became 4 L; section 5 note).
   The printers are a friend's: an Ender-3 V3 and a Bambu A1 (L-079).
   Note, 2026-12-07 evening (L-093): Vihaan gave the go-ahead to buy ONE of these valves, for the one
   tank whose air the device switches itself under the proposal in item 5. Not ordered, not tested;
   whether it passes 3.6 L/min is still open (the flow to pass is 2.4 L/min since 2026-12-09: 4 L
   tanks).
5. One dosing set for all peroxide tanks, with the line moved by hand, or one per tank?
   **Proposal, 2026-12-07 evening (Vihaan; not final, Ms. Fernandez / Meghana still has to check
   it):** the device still decides every treatment for all tanks, but switches automatically only
   one aerated tank's air and the peroxide dosing pump. For the other aerated tanks Vihaan opens
   or closes a manual valve on the air line when the device says so. The same dosing pump serves
   every peroxide tank, with the tube moved by hand, so every dose is delivered the same way. This
   would replace six of the seven 12 V air valves in item 4 with manual valves, and would answer
   item 5 as "one set, line moved by hand". Every manual action is logged with time and tank.
   Why it costs little: one reading per tank per day (he dips the head himself), air runs in 24
   hour rounds and peroxide is one dose a day, so every on/off decision happens while he is at the
   tanks. Saves: the seven valves (about $128, none ordered), most of the 8-channel relay wiring,
   and firmware for many outputs. Stated limitation: the device did not run all tanks by itself.
   Wording to use: "the device decided every treatment and carried it out automatically on N
   tanks; the rest were switched by hand on its instruction." Not decided: which tanks are the
   automatic ones, whether the 8-channel relay board is still bought, and how the device shows its
   instructions (serial log or a printed list). Logged in `notes/LOGBOOK.md` (2026-12-07).
6. Power: one 12 V 2 A adapter is owned; is that enough, and do the relay boards need their own
   5 V supply? Does the 8-channel board trigger from 3.3 V?
7. Flow switch (found 2026-12-07, from seller pages, nothing tested): the one plastic inline switch
   found (MJ-0808L type) needs about 0.8 to 1.3 L/min before it closes, and an R385-type pump gives
   about 1.5 to 2 L/min at best. Through a metre of hose it may never close, and then no dose is
   given. Its listing also says magnets nearby upset it. Test the pump and switch together before
   relying on them; this is a check of the parts, not a change to any rule.
8. Bench dosing: **decided 2026-12-08 (Vihaan, chat).** For the 14-tank run the dosing pump puts
   the dose straight into each tank through the thin tube; there is no circulation loop, flow
   switch or float switch on the bench. Reasons: the peristaltic pump meters the dose either way,
   one loop moved between tanks would carry water from tank to tank, and the pump and flow switch
   pairing cannot be confirmed from listings. The full module (prime, dose, flush, no-flow stop,
   REFILL) is to be built later as a separate single-bucket demonstration, so those steps do not
   need porting to the ESP32 before day 0. To order now: 2 Adafruit 1150 pumps, Adafruit 3659 spare
   tube, the RSC-2-12VDC air valve with two 1/4 in male NPT x 3/16 in barbs, ProtoSupplies RLY-2
   relay (energises on LOW: `RELAY_ACTIVE_LOW = true`; since the safety pass later that day this is
   the saved setting `polarity low`, section 6a), US Plastic 64046 check valve. On hold:
   circulation pump (picked: Abra MOT-RS-380), flow switch, float switch, tee, hose, screen.
   Still to do: the procedure's pump test (step 3, "primes, doses and flushes ... REFILL") needs
   rewording and a fixed stirring rule; not yet changed in the procedure doc; Meghana not yet told.
