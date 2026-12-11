# Hardware: a bloom-forecast device

Vihaan Goyal, Westhill High School, Stamford, Connecticut. Status as of December 2026.

This folder holds the device side of the [HAB Bloom Predictor](../README.md) project. The device is
an ESP32 microcontroller that reads chlorophyll in the water with a homemade fluorometer, runs a
bloom forecast model on the chip, and switches a treatment on and off by fixed rules. It needs no
computer and no person in the loop.

**It is a bench prototype.** It is not calibrated to µg/L yet and it has never been in open water.

![Submerged sensing head](sensing_head/preview.png)

*The sensing head, drawn by [`sensing_head/make_head.py`](sensing_head/make_head.py). Top row: the
printed parts. Bottom row: the two optical layouts that were printed for comparison, to scale. The
built head uses a 650 nm glass filter where the drawing says "red gel".*

## How it works

1. **Sense.** A blue LED shines into the water through a glass window. Chlorophyll glows red. A
   TSL2591 light sensor behind a red long-pass filter measures the glow. Each reading is LED-on
   minus LED-off, which cancels room light.
2. **Build the inputs.** The firmware keeps a daily history and builds the model's 23 inputs from
   it (chlorophyll today, its last 4 days, rolling means, trend, temperature, month and others),
   using the same rules as the training code.
3. **Forecast.** The model is 300 small decision trees, exported from Python as C arrays (about
   37 KB of flash). It gives the probability that daily chlorophyll passes 10 µg/L in the next
   7 days. The alert threshold is 0.45. The model itself is trained and evaluated in the
   [Narragansett Bay repo](https://github.com/vihaan-goyal/hab-bloom-predictor-narragansett).
4. **Act.** ON/OFF rules switch a relay (an air valve or a dosing pump), re-check the water, and
   switch off when the risk has passed or a safety limit is hit.
5. **Check itself.** At every boot the chip scores 8 real station-days and compares its answers
   with Python's. It blinks pass or fail before doing anything else.

## What is in this folder

| Folder | What it is | State |
|---|---|---|
| [`buoy_esp32/`](buoy_esp32/) | The current firmware: model, feature code, sensors, treatment rules, self-test, PC replay tools | Runs on the board. December additions are compiled only (see below) |
| [`sensing_head/`](sensing_head/) | The submerged fluorometer: parametric Python design script, STL files, print sheet, parts list | Built and tested in water. Not calibrated |
| [`treatment_housings/`](treatment_housings/) | Printed housings for the air valve and dosing parts, with a computer dry run of each print | Design only. Nothing printed yet |
| [`alerter_uno/`](alerter_uno/) | The first version on an Arduino Uno, with its build guide and breadboard drawings | Retired. Replaced by the ESP32 |
| `ph_offset_tune/`, `relay_click_test/`, `temp_probe_test/` | One-part test sketches used while bringing up each sensor | Done |
| [`DEVICE_BRIEF.md`](DEVICE_BRIEF.md) | My working status notes: what exists, what is left, pin list, parts on order | Kept current |

## How the design got here

Each version fixed a problem that testing found in the one before.

| Version | What it was | What testing showed | What changed |
|---|---|---|---|
| 1. Arduino Uno alerter (Sept 2026) | The ON/OFF rules for one tank, with LEDs, a buzzer and a relay. The forecast came from a laptop over USB | Matched the Python controller on all 3,287 replayed days, 0 mismatches. But the model does not fit on an Uno, and it needed the laptop | Moved to an ESP32 |
| 2. Model on the chip (Oct 2026) | The trees exported to C, plus C code that rebuilds the 23 inputs | Run on a PC, the device's feature code reproduces the training table for all 18 stations: 42,315 days, zero alert disagreements | Kept |
| 3. ESP32 with sensors (Oct 2026) | Temperature probe, light sensor with LED, pH board, relay | Self-test passed on the real board, every sensor read, the relay switched on a demo bloom day, and the board ran alone from a USB power bank. A 150-day season replay on the board gave 0 mismatches against Python | Kept |
| 4. Cardboard fluorometer with theatre gel (Oct 2026) | LED and sensor taped to a disc over a jar | Clean water read about 312 counts, because blue light leaked through the gel | Bought a 650 nm glass filter and designed a rigid printed housing |
| 5. Printed head with glass filter (Oct to Nov 2026) | Black PETG body, one glass window, LED and sensor tilted 25° toward each other | Clean-water zero fell to 3.6 counts (sd 1.3). Response to blended spinach was linear: +210 counts per teaspoon in 300 mL, R² 0.998, against noise of about ±1 count | Current design |
| 6. Finished head, in water (reported Dec 2026) | The same head assembled for submerged use | Counts rose linearly with added spinach water. No response to green food dye or to milk, so colour and cloudiness alone do not register. The numbers from this check were not recorded | Calibration is next |

One limit showed up in version 5. In very dense water the signal rolls over, because the water
absorbs both the blue light going in and the red light coming out. A single reading is ambiguous
above that peak, so a deployed head needs a second reading to tell which side it is on.

## What is tested and what is not

| Claim | Evidence |
|---|---|
| The chip gives the same forecast as the Python model | Boot self-test on the real board, and the 42,315-day PC comparison |
| The treatment rules in C++ match the Python controller | 2,000 random scenarios (53,793 days) on a PC and a 150-day replay on the board, 0 mismatches in both |
| The head responds linearly to chlorophyll and not to colour or cloudiness | Spinach dilution series, food dye and milk controls. Kitchen materials, not a calibration |
| The head reads true µg/L | **Not yet.** Needs chlorophyll extraction and a spectrophotometer |
| The December firmware changes work (second relay output, safety stops, tank mode, clock module) | **Compiled and tested on a PC only.** Not yet run on a board |
| The dosing pump and air valve work under the firmware | **Not yet.** The parts are on order and nothing has been tried with a real pump |
| It runs unattended for two weeks | **Not yet tried** |
| It works in open water | **Never tried.** Not claimed |

## Next steps

1. Calibrate the head to µg/L. Grow a culture, extract its chlorophyll in acetone, measure it on a
   spectrophotometer, and read a dilution series with the head. The calculator for this is
   [`../src/lab/chl_calibration.py`](../src/lab/chl_calibration.py).
2. Run the December firmware on the board with the real valve and pump.
3. Use the device in the tank experiment, where it reads the tanks and switches the treatment
   ([`../notes/mitigation/`](../notes/mitigation/)).

## Build it yourself

- Firmware upload, self-test and demo mode: [`buoy_esp32/README.md`](buoy_esp32/README.md). A bare
  ESP32 with no sensors runs the demo.
- Printing and assembling the head: [`sensing_head/README.md`](sensing_head/README.md). The head's
  bought parts cost about $74.
- The first Uno build, stage by stage: [`alerter_uno/README.md`](alerter_uno/README.md).

Things to know before quoting a forecast from the board are listed under "Limitations" in the
firmware README. The main ones are that the chlorophyll scale must be calibrated first, and that
the board has no oxygen sensor, so that input falls back to the training median.
