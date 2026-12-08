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
| ESP32 firmware | Runs the forecast model, the sensors, the ON/OFF rules for **one** tank, a web page, a dashboard link, a demo replay. Boot self-test compares the chip with Python. | `hardware/buoy_esp32/` (`buoy_esp32.ino`, `loop_control.h`, `features.h`, `bloom_model.h`, `README.md`) |
| Treatment rules in C++ | Ported from the old Uno and checked against the Python controller (`check_loop_port.py`, 0 mismatches when last run on 2026-10-10) | `hardware/buoy_esp32/loop_control.h`, `src/sim/loop_controller.py` |
| pH channel | Calibrated once on 2026-10-14 (6.86 buffer 2.103 V, 9.18 buffer 1.955 V). Logged only; not a model input | `hardware/ph_offset_tune/` |
| Calibration calculator | Turns spectrophotometer absorbances and head readings into `blank` and `chlk` | `src/lab/chl_calibration.py`, `tests/test_chl_calibration.py` |
| Old Uno alerter | Retired. Its two-pump dosing code (`USE_DOSER`) was **not** ported to the ESP32 | `hardware/alerter_uno/` |
| Treatment housings (CAD only) | **Designed 2026-12-07; nothing printed.** A pod for one 12 V air valve, a tray with a bottle cup for the dosing pump and the circulation pump, the two in one body, tank-rim holders for the tubes, an intake screen. A dry run on the computer (`simulate.py`: each file printed layer by layer, each part moved into place, how far off each seller size can be) passes on the final files (2026-12-07), a real slicer (PrusaSlicer) slices all nine files with supports off and no warning, and every seller size was checked against its page again. The parts are also laid out a full bed at a time for the two printers on offer (`make_plates.py`, files in `plates/`): 6 print passes on a 220 mm bed (Ender-3 V3; 1 more for the three optional holders) or 5 on a 256 mm bed (Bambu A1), the first pass being a one-tank fit test (pod, lid, holder, screen); all 12 bed files slice with no warning. **No bought part has been measured**, the tank rim width is a guess, and the circulation pump and flow switch are not chosen. The flow switch, tee and check valve go on the outlet hose outside the tray. The water hose is assumed to be 5/16 in ID (R385-type pumps have 8 to 8.5 mm barbs). | `hardware/treatment_housings/` (`make_housings.py`, `simulate.py`, `make_plates.py`, STLs, bed files in `plates/`, print sheet in `README.md`) |

Pins (from `buoy_esp32.ino`): onboard LED 2, relay 26, DS18B20 temperature 4 (4.7 kOhm pull-up to
3.3 V), fluorometer LED 25 (through a transistor), pH 34 (through a 2 x 10 kOhm divider), I2C SDA 21
and SCL 22 (TSL2591). Build flags at the top of the sketch: `USE_TSL2591 1` and `AUTO_GAIN 1` are
on; `USE_DS18B20`, `USE_EZO_EC`, `USE_PH`, `USE_WIFI` and `USE_LCD` are 0 in the committed file.
The serial commands (`blank`, `chlk <k>`, `pulse <s>`, and the rest) are listed in the comment at
the top of the sketch and in the README.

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
and `notes/mitigation/BENCH_PREREG.md` (Amendment 4, sections 1 to 10; a **draft, not in force**).
Read those before changing any rule. In short:

- **14 tanks, 6 L each.** 3 untreated. 9 dinoflagellate-mix tanks: three start times (at forecast,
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

If this summary and those two files disagree, the files win; fix this summary.

## 6. Gaps between the firmware and that plan

Found by reading the code on 2026-12-07. None of these has been worked on yet.

1. **One tank only.** `LoopCfg`, `LoopState`, the history and the calibration are single copies.
   The run needs a separate record for each of 11 treated tanks (arm, treatment, warm-up mean,
   state, log), plus readings for the 3 untreated tanks.
2. **No arms.** There is no "3 days later" delay and no "at bloom" start. The existing modes are
   F (forecast), R (rule) and H (handover, which is the backup rule).
3. **Check interval and limits.** Defaults are `X = 3` days and MAX_ON = 4 X days. The plan is a
   24 hour check, 192 hours of air or 3 doses.
4. **Bloom line.** `cOk` defaults to 5.0; the plan uses 10 µg/L.
5. **Combined treatment.** One relay, either held on (air) or pulsed (`pulse <s>`). Air and
   peroxide together needs two outputs per tank.
6. **Dosing module.** Prime, dose, flush, no-flow stop and "REFILL" exist only in the Uno sketch.
   The pump test needs them on the ESP32.
7. **Outputs.** One relay pin (26). Up to 7 tanks get air at once, and several get doses.
   If the partly manual proposal (section 9, items 4 and 5, 2026-12-07, pending Ms. Fernandez) is
   adopted, the need drops to one air output and one pump output; the other tanks need only a
   printed or serial instruction and a manual-action log.
8. **One head, many tanks.** One head, carried from tank to tank (Vihaan, 2026-12-07). Not
   decided: how each reading is tied to its tank, and how the head is rinsed between tanks so it
   does not carry cells or peroxide from one tank to the next.
9. **Safety stops.** `safetyStop` exists in the state; the oxygen, pH and peroxide rules above are
   not wired to sensors. There is no oxygen meter yet: Vihaan wants to borrow a multiparameter
   meter, lender not known (2026-12-07). Oxygen may be typed in by hand.
10. **Calibration values.** `blank` and `chlk` are unset until calibration day, so the board cannot
    give a real forecast yet.
11. **`src/lab/bench_analysis.py`** was rewritten for the 14-tank, sensor-only plan on 2026-12-07 (38 tests pass with
    `pytest -p no:zarr`). It needs the calibration slopes (`--chlk`), the expected size order and the
    peroxide kit's lowest step as inputs; none is measured yet.

## 7. Calibration, in one paragraph

Filter a culture, extract in acetone, read the extract on the school spectrophotometer, make a
dilution series, read each step with the head, and fit `blank` and `chlk`
(`notes/mitigation/EXECUTION_PLAN.md` section 14; procedure P5; `src/lab/chl_calibration.py`).
It is done twice: on *Nannochloropsis* about Dec 13 and on the dinoflagellate mix later. There is
no lower-limit test and no hemocytometer cross-check (Vihaan, 2026-12-06). Use real cultures and
glass cuvettes with acetone. This step is important and must not be skipped.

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
   and test it before buying seven. Still open: his go-ahead, and whether it passes 3.6 L/min.
   The printers are a friend's: an Ender-3 V3 and a Bambu A1 (L-079).
   Note, 2026-12-07 evening (L-093): Vihaan gave the go-ahead to buy ONE of these valves, for the one
   tank whose air the device switches itself under the proposal in item 5. Not ordered, not tested;
   whether it passes 3.6 L/min is still open.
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
