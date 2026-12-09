# Treatment housings: print sheet

Printed housings for the three bench treatments (air only, peroxide only, air + peroxide) and the
holder that keeps the tubes in the same spot in every tank. All sizes in **mm** (the STL files are in mm).
Pictures: `preview.png` (the parts) and `layout.png` (the bought parts drawn inside, to scale).
Ready-to-print beds for each printer are in `plates/` (see "Printing a full bed at a time").

**Plan changed on 2026-12-08 (logbook L-113, L-115 to L-117). Read this before printing anything else.**
On the bench the peroxide dose now goes straight into the tank from the dosing pump's thin tube: no
circulation pump, no water hoses, no flow switch. One tank is automatic (an air valve and its own
dosing pump); the other tanks are treated by hand. For the bench run that means:

- `case_air` + `lid_air`: **still right** (the automatic tank's valve). Sent to print 2026-12-07.
- `case_peroxide`, `lid_peroxide`, `case_combo`: **do not print.** They are built around a
  circulation pump the bench no longer uses, and the pump picked for the later demonstration
  (L-112) is a different, submersible type.
- `holder_peroxide`, `holder_combo`, `intake_screen`: **do not print.** Their clips are for the
  water hoses.
- `holder_air`: waits for the tank box (not bought; the rim is a guess).
- `plates/`: out of date for the same reasons.

Not drawn yet: a stand for one dosing pump and its bottle, and a tank holder with an airline clip
and a clip for the thin dosing tube. Both wait for two sizes: the tank box rim and the peroxide
bottle. The rest of this sheet describes the 2026-12-07 design.

**Status (2026-12-07): designed and dry-run on the computer only. Nothing is printed, and none of
the bought parts has arrived or been measured.** Every size of a bought part comes from a seller's
page (each one was checked against its page a second time on 2026-12-07). Print one of each and test
the fit before printing the rest.

**Sent to print, 2026-12-07:** one `case_air` + `lid_air`, emailed to the friend with the printers.
They are the only parts needed under every plan, and they depend on no part that is still to be
chosen (only on the valve model). Nothing has come back yet.

| File | What it is | Size | Filament | Print time |
|---|---|---|---|---|
| `case_air.stl` | Air only: pod for one 12 V air valve | 148.8 × 54.8 × 79 | 120 g | 4.4 h |
| `lid_air.stl` | Lid for the pod, with vent slots | 120.8 × 54.8 × 6.4 | 19 g | 0.7 h |
| `case_peroxide.stl` | Peroxide only: bottle cup + tray for the two pumps | 196.2 × 116.8 × 79 | 237 g | 7.9 h |
| `lid_peroxide.stl` | Lid for the tray | 130.8 × 116.8 × 6.4 | 43 g | 1.4 h |
| `case_combo.stl` | Air + peroxide: the two above in one body (takes both lids) | 196.2 × 172 × 79 | 331 g | 11.3 h |
| `holder_air.stl` | Tank holder with a clip for the airline | 161 × 39 × 30 | 35 g | 1.1 h |
| `holder_peroxide.stl` | Tank holder with clips for the outlet and intake hoses | 186 × 39 × 30 | 37 g | 1.2 h |
| `holder_combo.stl` | Tank holder with all three clips (fits any tank) | 186 × 39 × 30 | 37 g | 1.2 h |
| `intake_screen.stl` | Slotted cap for the end of the intake hose | 16 × 16 × 32 | 4 g | 0.3 h |

Filament and time are from a real slicer (PrusaSlicer 2.9.7: 0.2 mm layers, 4 walls, 20% infill,
PETG, walls at 120 to 150 mm/s with the plastic limited to 10 mm³/s). At old-style 60 mm/s settings
the same files take about 2.7 times as long. Your friend's own slicer profile gives the time for his
printer. The largest part is 196 mm, so everything fits a 220 mm bed (Ender-3 V3) and a 256 mm bed
(Bambu A1).

## What the 14-tank run needs

The plan has one dosing set that is carried from tank to tank, and seven air lines.

| Print | Count | Why |
|---|---|---|
| `case_air` + `lid_air` | 7 | one valve per air line (3 air only, 3 air + peroxide, 1 *Thalassiosira*) |
| `case_peroxide` + `lid_peroxide` | 1 | the one dosing set |
| `holder_air` | 4 | air-only tanks |
| `holder_combo` | 3 | air + peroxide tanks |
| `holder_peroxide` | 4 | peroxide-only tanks |
| any holder | 3, optional | untreated tanks, so every tank's lid is propped the same 5 mm |
| `intake_screen` | 1 | stays on the intake hose |

That is about **1.7 kg of filament and 58 hours of printing** at the slicer settings above.
`case_combo` is for a tank that gets its own dosing set (a demo or a field unit); the run above does
not need it.

**On hold (2026-12-07, evening).** The table above is the plan with a 12 V valve on all seven air
lines. Only one valve is approved to buy so far. Under the partly manual proposal (device brief,
section 9, items 4 and 5; not settled) the run needs **one** `case_air` + `lid_air`, not seven: about
0.8 kg and 28 hours in all. The tank layout is also being discussed, which could change how many of
each holder are needed (`holder_combo` fits any tank). Until both are settled, print only the fit
test (steps 1 and 2 below, or `plate_1`).

**Print in this order:**

1. One `case_air` + `lid_air` (139 g, about 5 hours), once one valve and its two barb fittings are in hand.
2. One `holder_combo` and the `intake_screen` (42 g), once a tank box and the water hose are in hand.
3. `case_peroxide` + lid, once the circulation pump, the dosing pump and the bottle are in hand.
4. The rest, after each first print fits.

## Printing a full bed at a time

`plates/` has the parts already laid out on the bed, so each print pass carries as much as the bed
holds. There is one folder per printer and each folder is a complete set (do not mix files from the
two). `plates/ender3v3.png` and `plates/a1.png` show what is on each bed.

**Ender-3 V3 (220 mm bed): 6 passes, and 1 more if you want the optional holders.**

| File | On the bed | Filament | Time |
|---|---|---|---|
| `plate_1.stl` | **the fit test:** 1 pod, 1 pod lid, 1 holder (all clips), the screen | 181 g | 6.6 h |
| `plate_2.stl` | 3 pods, 1 pod lid, 1 holder (all clips) | 417 g | 15.1 h |
| `plate_3.stl` | 4 pod lids, 1 holder (peroxide) | 114 g | 4.0 h |
| `plate_4.stl` | 1 pod lid, 4 holders (air), 1 holder (peroxide) | 195 g | 6.2 h |
| `plate_5.stl` | 2 pods, the tray lid, 1 holder (peroxide) | 321 g | 11.6 h |
| `plate_6.stl` | the dosing tray, 1 pod, 1 holder (all clips), 1 holder (peroxide) | 432 g | 14.8 h |
| `plate_7.stl` | optional: 3 holders (air) for the untreated tanks | 104 g | 3.2 h |

**Bambu A1 (256 mm bed): 5 passes.**

| File | On the bed | Filament | Time |
|---|---|---|---|
| `plate_1.stl` | **the fit test:** 1 pod, 1 pod lid, 1 holder (all clips), the screen | 181 g | 6.6 h |
| `plate_2.stl` | 5 pods, 1 holder (all clips) | 639 g | 23.2 h |
| `plate_3.stl` | 1 pod, 4 pod lids, 1 holder (air), 1 holder (peroxide) | 269 g | 9.4 h |
| `plate_4.stl` | 1 pod lid, 3 holders (air), 1 holder (peroxide), 1 holder (all clips), and the 3 optional holders (air) | 302 g | 9.5 h |
| `plate_5.stl` | the dosing tray, the tray lid, 1 pod lid, 2 holders (peroxide) | 373 g | 12.3 h |

- **These layouts assume seven air pods.** Six of the seven valves are on hold (see the note under
  "What the 14-tank run needs"). `plate_1` is needed under either plan. Do not print the other
  plates until the plan is settled; they will be laid out again if the list changes.
- Load **one** plate file per print. It comes in as a single object: do not split it, turn it or
  auto-arrange it. The slicer may centre it on the bed, which is fine.
- **`plate_1` is the fit test** (steps 1 and 2 of the order above in one pass). Print it first and
  try the valve, the barb fittings, the tank rim and the hoses in it before printing the others.
- The plates with the dosing tray or its lid are last. Print them after the two pumps and the
  bottle are measured.
- Parts sit about 5 mm apart (4.5 at the closest) and 5 mm in from the edge of the bed. If the
  slicer says a plate does not fit, turn the skirt off.
- Packing does not change the total: still about 58 hours and 1.7 kg (61 hours and 1.8 kg with the
  optional holders). It cuts the prints someone has to start from 28 to 6 or 5.
- The longest pass is 23 hours on the A1 and 15 hours on the Ender. If one part comes loose, the
  whole bed can be lost, so watch the first layer. The run needs two 1 kg spools; start a long pass
  on a spool with enough left.
- Checked 2026-12-07 in PrusaSlicer: all 12 plate files slice with supports off and no warning, the
  grams match the single parts, and every move stays on the bed.
- These counts are the best a search found, not a proof. One bed fewer would need every bed about
  as full as the fullest one here (three quarters covered), which the tray and the long holders do
  not allow, so they are very likely the fewest.
- After changing a size: run `make_housings.py`, then `make_plates.py` (about 10 minutes for both
  printers), which writes the plates again.

## Settings

- **Filament: PETG**, any colour. PLA is fine for a first fit check.
- 0.2 mm layers, **4 or more walls**, 20% infill.
- **Orientation:** each file is already in its print position. Do not rotate.
  - cases: open top up. Lids: flat plate down, lip up. Holders: lying on their side. Screen: closed end down.
- **Supports: none.** The big round pump hole has a pointed top so it prints without them.
- Holes print slightly small. Open a tight one with a drill; do not force a part in.
- Look at the slicer's layer preview before printing: it should ask for no supports, and its grams
  should be near the table above.

## Dry run on the computer

```
python hardware/treatment_housings/simulate.py      (1 to 4 minutes; run make_housings.py first)
```

It works on the exact files that would be printed and writes `simulation.png`. Four checks:

1. **Print.** Each file is cut into 0.2 mm layers. Every bit of plastic has to rest on the layer
   below, or be a bridge held at both ends (10 mm at most), or a ledge of 2 mm at most. It also looks
   for plastic in mid-air and walls thinner than 0.8 mm, and estimates filament and time.
2. **Assembly.** Each bought part is moved into its seat in a straight line and checked every 2 mm.
   A case that must fail (lid on before the valve) is tried too, to show the check notices.
3. **Tolerance.** Each seller size is grown until the part stops fitting with 0.3 mm of room.
4. **Water.** The depth of 6 L for three guesses of how far the box walls lean out.

**Last run, 2026-12-07, on the final files: all four passed.**

- Print: nothing in mid-air, no thin walls. Longest bridge 6.4 mm (the zip-tie grooves); longest
  ledge 1.2 mm.
- Assembly: the valve drops in with its tubes on; the circulation pump and the bottle drop in; the
  dosing pump goes in through the front wall; the lids drop on.
- Tolerance: see the "still fits up to" column in the next table. The tightest is the dosing pump
  motor: 0.6 mm of room all round in its hole.
- Water: 6 L is 67 to 74 mm deep, so the holder arm sits 13 to 20 mm above it.

**Slicer check, same day (PrusaSlicer 2.9.7).** All nine final files slice with supports off and the
slicer raises no warning. Its first pass did warn that `holder_air` and `holder_combo` had a small
piece that could come loose from the bed (the tip of the arm past the airline clip). The clips were
then moved so every slot opens on the edge that is on top when printing, which makes the first layer
one piece, and the warning went away. With automatic supports switched on the slicer would add
nothing to the pod or the lids, 3 g to the tray, 0.1 g to a holder and 1.5 g to the screen, so leave
supports off.

The dry run uses plain blocks at seller sizes. It cannot tell you the real shape of a part, where a
hose bends, where the wires go, or how hot the valve gets.

## Before printing: measure these and rerun the script

Change the number at the top of `make_housings.py` and run it again. It stops with a message if a
part no longer fits.

| Measure | Number in the script | Assumed | Still fits up to | From |
|---|---|---|---|---|
| Air valve: length port to port | `VALVE_L` | 38.9 | 47.1 | Atlantic Valves RSC spec sheet (± 5%) |
| Air valve: width | `VALVE_W` | 31.5 | 49.3 | same |
| Air valve: height | `VALVE_H` | 67.1 | 75.6 | same |
| Air valve: port centre above its foot | `PORT_Z` | 18.5 | 8.4 to 60 | 18.6 in the seller's CAD file; not a published number |
| Barb fitting: how far it sticks out of the valve | `ADAPT_OUT` | 34.1 | 38.2 | US Plastic 61153, 41.1 long |
| Airline: outside diameter | `AIR_OD` | 6.35 | 7.5 | 3/16 in ID airline |
| Tank rim: width of the rim, plus 2 | `RIM_SLOT` | 14 | not checked | **a guess** (Sterilite does not publish it) |
| Tank rim: height of its outer lip | `RIM_LIP` | 10 | not checked | **a guess**; the clamp screw presses on its middle |
| Dosing pump: motor diameter | `MOTOR_D` | 27.8 | 28.4 | Adafruit says 27 |
| Dosing pump: motor length behind the wall | `MOTOR_LEN` | 50 | 62.9 | not published; 43 to 48.5 from photos |
| Dosing pump: distance between its two screw holes | `PUMP_HOLES` | 50 | must match | Adafruit |
| Circulation pump: length | `CIRC` | 90 | 112 or more | R385-type listings; **the pump is not chosen** |
| Circulation pump: width as it lies (on its side) | `CIRC` | 35 | 44.4 | same |
| Circulation pump: height as it lies | `CIRC` | 43 | 51.1 | same |
| Circulation pump: gap between its two barbs | `BARB_GAP` | 20 | 11.1 to 26.1 | scaled off a seller's photo |
| Peroxide bottle: diameter | `BOTTLE_D` | 61 | 62.2 | Nalgene 250 mL amber HDPE; not chosen yet |
| Water hose: outside diameter | `HOSE_OD` | 11.1 | 14.2 in the tray slots | 5/16 in ID × 7/16 in OD; depends on the pump |

The holder clips and the intake screen are made for the exact hose, so set `HOSE_OD` and rerun
before printing them.

## Putting them together (Vihaan)

**Air pod.** Wrap thread tape on two barb fittings and screw one into each valve port. Push the
airline onto both barbs. Lower the valve into the middle of the pod: the two tubes drop into the open
notches in the end walls. The valve stands on a small foot (about 28 × 20 mm) and is top-heavy, so
zip-tie it down through the floor slots, one tie over each fitting. The two valve wires leave through
a PG7 gland in the round hole in the back wall. Lid on with four M3 × 10 screws; its slots let the
coil's heat out, so keep drips off it. The ears take two screws into a board.

**Dosing tray.** The dosing pump goes in from the front: motor through the round hole, two M2.5 × 10
screws through its ears, tubes pointing up. Push both water hoses onto the circulation pump first,
feed their free ends out through the tall slot behind the bottle cup, then lay the pump on its side in
the back half of the tray, motor end to the right, and zip-tie it down. (If your pump's barbs face the
other way, use the matching slot in the right wall.) The bottle stands in the cup. One cable leaves
through the PG7 gland in the right wall.

**Outside the tray, on the outlet hose:** the flow switch, then the tee where the dosing tube joins,
with the check valve on the dosing tube. The flow switch is not in the tray because the pump's two
hoses leave the same end, which leaves no room to turn a hose back inside, and because its listing
says magnets nearby (the two motors) upset it.

**Holder.** Hang it on the long side of the tank and tighten the M3 × 16 screw against the rim's
outer lip. The arm sits about 13 to 20 mm above the water. The clips are 60 mm in from the rim
(intake hose), 130 mm (airline, the middle of the tank) and 155 mm (outlet hose), and all open on the
same side. Snap the tubes in from that side. Mark each tube with tape so it hangs to the same depth
in every tank.

## Things to check on the bench

1. **Valve heat.** The valve draws 5.5 W all the time it is open, for up to 192 hours. Run one in its
   closed pod for 24 hours and feel it. If the pod is too hot to hold or goes soft, leave the lid off.
   A rough estimate made before the lid vents were added put the air inside about 30 °C above the
   room; PETG softens near 75 °C. Nobody has measured it.
2. **Water in the airline.** When a valve closes, tank water can creep back up the airline. Put the
   airline check valve between the pod and the tank, or keep the pods above the water level.
3. **Flow switch.** The one plastic inline switch found (MJ-0808L type) needs about 0.8 to 1.3 L/min
   before it closes. An R385-type pump gives about 1.5 to 2 L/min at best, and less through a metre of
   hose. If the switch never closes, no dose is given. Test the pump and the switch together first.
   A flow meter (YF-S401) sends pulses, which the dosing code does not read yet.
4. **Float switch.** On a 250 mL bottle a float hanging from the cap only reads the top 3 cm, so it
   would show REFILL while the bottle is nearly full. Choose the bottle and the float together.
5. **The printed plastic and the algae.** The holders stay out of the water. The intake screen sits
   in it and has not been tested with the cultures; soak it in clean seawater for a day first, or
   use a bought strainer.
6. **Cable glands.** A PG7 gland has 8 mm of thread; the wall takes 2.4 and the nut 5, so there is
   no room for the rubber washer. Leave the washer off.
7. **Air through the valve.** The valve's page lists air; its spec sheet does not. It opens with no
   pressure behind it, which is what an aquarium air pump needs, but nobody here has tried it.

Still to get: 14 barb fittings (US Plastic 61153) and thread tape, 5/16 in ID water hose,
32 × M3 × 10 screws (28 for the pod lids, 4 for the tray lid), 2 × M2.5 × 10,
11 to 14 × M3 × 16 (one per holder), small zip ties. PG7 glands are owned.

The design is generated by `make_housings.py` (change a number there and rerun; never edit the STLs).
