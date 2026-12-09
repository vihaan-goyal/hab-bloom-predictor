# Full procedure (version 2, 14 tanks)

> **Mirror of the Google Doc** "Westhill algae lab: full procedure (version 2, 14 tanks)" (Drive id
> `18_j4tXnfQK87h6yIQizDZurGGT3vy0c-Om96Zie3RCc`) as it stood on 2026-12-07 after the
> dinoflagellate-mix update (logbook L-056) and the removal of blinding (L-060), with the pump test and
> stirring rule of 2026-12-08 (L-123, L-124). The Google Doc is the copy people read.
>
> **Updated 2026-12-09, in this file first (logbook L-128, L-129): the home setting.** 4 L tanks in place of
> 6 L, sampled water replaced with seawater, the calibration and acetone wording, what a home workspace
> needs, and the rewritten section 13. **The Google Doc has not been changed yet**, so for these changes
> this file is newer than the doc. For anything else, if the two differ, the doc is newer.
>
> The rules are in `BENCH_PREREG.md` (amendments 1 to 6; amendments 4 and 6 are drafts and not in
> force). The older plan this file used to hold (36 tanks, *Akashiwo*, brine shrimp, cell counts) is in
> git history before 2026-12-06.

<!-- doc tab: Start here: big picture -->

"An Autonomous Forecast-Triggered System for Early Algal Bloom Disruption."

Updated 2026-12-09. There's a really good chance the school lab won't be available, so home is now the likely place. I'm still trying for school. This version is written so it works in either place. What changed:

  - Every tank holds 4 L, not 6 L. Every setting is per liter, so each tank number is two thirds of what it was: 2.4 L/min of air per aerated tank, a 3.2 mL peroxide dose, and 56 L of seawater for the 14 tanks.
  - Water taken out of a tank for a sample is replaced with the same volume of fresh seawater at salinity 27.5, in every tank, and logged. Evaporation is still topped up with distilled water.
  - The sensor calibration needs a spectrophotometer that reads from 630 to 750 nm. The school colorimeter stops at 635 nm, and I haven't found one to borrow yet.
  - A change of location and acetone at home both need Mrs. Brown's written answer. Neither is cleared yet, and nothing is collected before she answers.
  - Section 12 lists what a home workspace needs, and section 13 shows the old and new numbers side by side.
  - The rule changes are written as draft amendment 6, which isn't in force until Ms. Fernandez reviews it and Mrs. Brown answers.

This replaces the version from Dec 4. Ms. Fernandez and I reworked the tank experiment on Dec 6, and this document describes the new plan from start to finish. Section 2 is a glossary, so if a word in a step doesn't make sense, it should be there. Section 15 is a list of things I haven't decided yet, which is probably the best place to start nitpicking.

One thing explains a lot of the wording. I write the rules down (how many flasks, when to measure, what I expect to see) before any algae go into a flask, so I can't adjust them after I see the results. Nothing has started yet, so we can still change things. Any change gets written down with the date before the first flask is set up. I call those "amendments." The Dec 6 changes are amendment 4, and it's still a draft until the open items in section 15 are filled in.

### What changed from the Dec 4 version

|  |  |
| :-: | :-: |
| Before | Now |
| 36 tanks in two runs (18 for air, 18 for peroxide), 4 tanks per group | 14 tanks in one run, 1 tank per group |
| Three store-bought algae, including a dinoflagellate that cost about $282 | The main algae are a store-bought mix of three dinoflagellates at about $20 a bottle, chosen on Dec 6. I keep two other store-bought algae for comparison. Collecting local water is now a fallback |
| Groups: untreated, forecast, late, false alarm | Groups by when the treatment starts: the day the forecast fires, 3 days later, or not until the bloom is there, plus untreated |
| Two treatments, tested in separate runs | Three treatments side by side: air, peroxide, and air with peroxide |
| Pilot tanks set the "bloom" level | No pilot tanks. A bloom is chlorophyll above 10 micrograms per liter, the same line my forecast model was trained on |
| Brine shrimp safety test | Removed on Dec 5 on Ms. Fernandez's advice |
| Pass or fail statistics on the tanks | The tank results are described and compared, with no pass or fail. The flask screens keep their pass rules |
| Live-cell counts under the microscope with a stain | Removed on Dec 6. The sensor is the main measure, and the regrowth test shows whether cells were killed. The microscope is only for looking at what's in the water |
| Air in 48 hour rounds | Air in 24 hour rounds |
| Tanks kept as cool as we could get them (12 to 15 °C) | Everything runs at normal room temperature |
| Combined treatment: air, then peroxide with the air off, then air again | Combined treatment: air on the whole time, with one peroxide dose a day |
| No pictures of the pigments | Paper chromatography of every tank before and after treatment, as a visual for my poster |

## 1. The big picture

### The question

An algal bloom is when algae in the water multiply so fast that the water turns green, brown or red. Some blooms make toxins. Even harmless ones can use up the oxygen in the water when the algae die and rot, and that kills fish. Most coastal water is only checked by boat every few weeks, so a bloom is usually found after it's already big.

I built a computer model that reads daily sensor data and forecasts when a bloom is about to start. I also built a cheap device that measures the water and runs that forecast by itself. The lab work tests the last step:

*If the device starts a gentle treatment before the bloom arrives, does the bloom stay smaller than if we wait until the bloom is there, or don't treat at all? And does starting the day the forecast fires do better than starting 3 days later?*

### The three treatments

The first is aeration, which just means bubbling air through the water. Some algae, especially the big swimming kind called dinoflagellates, stop dividing when the water around them is stirred up. Bubbles add nothing to the water except air, so this is the safer treatment.

The second is hydrogen peroxide, the same 3% peroxide sold at drugstores, diluted a lot. Small algae cells are more sensitive to it than big ones, and it breaks down into water and oxygen within a day or two.

The third is both together. The air stays on the whole time, and the device adds one dose of peroxide a day, for up to three days.

### The algae

The main algae are a mix of three dinoflagellates that I'm buying from Carolina Biological: *Amphidinium*, *Gymnodinium* and *Prorocentrum*. I chose it on Dec 6. Dinoflagellates are the kind of algae that bubbling is supposed to slow down, and neither of my other two algae is that kind. Without one, the air tanks would have nothing to show. A mix is also closer to real water than a single species, and it's still made of kinds I can name.

I also keep two other store-bought algae for comparison:

| Algae | What it is | Size | Where it's used |
| Dinoflagellate mix | Carolina's Marine Dinoflagellate Mixture (item 151372): *Amphidinium*, *Gymnodinium* and *Prorocentrum*. I'm asking Carolina for the exact species | Bigger than the other two. I'll measure them under the microscope when they arrive | Both screens and 10 of the 14 tanks |
| *Nannochloropsis* | A tiny green alga sold as food for aquarium animals. I already have a stock culture growing at home | 2 to 3 µm (micrometers). A human hair is about 70 µm wide | Both screens and 2 tanks |
| *Thalassiosira* | A diatom. Diatoms are the algae that normally bloom in Long Island Sound each spring, and they feed the food web | Medium. I'll measure it under the microscope when it arrives | Both screens and 2 tanks |

The mix isn't ordered yet. Carolina's page only gives the genus of each one, which is the family name and not the exact species. Each of these three families has harmless members and harmful ones, so I'm asking Carolina for the exact species and whether any of them make toxins. They go on the fair forms before I order. It comes as a small classroom bottle, so it needs a few weeks of growing before there's enough for the tanks. I plan to buy three bottles.

Two fallbacks stay open, and if I can get either one I'll compare it with the mix. One is algae collected from the Sound, which was Ms. Fernandez's idea. Collected algae may count as unknown organisms under the fair's rules, so that needs Mrs. Brown's written OK first, and nothing gets collected until she answers. The other is a saltwater culture from David, a contact of Ms. Fernandez.

### The dinoflagellates I looked at

Prices are what the websites showed on Dec 6, before shipping. I haven't checked stock or shipping rules for most of them.

| Option | What it is | Price | Why or why not |
| Carolina Marine Dinoflagellate Mixture (item 151372) | Three dinoflagellates in one bottle: *Amphidinium*, *Gymnodinium* and *Prorocentrum* | $19.95, in stock, ordered online | My choice. All three are the kind bubbling should slow, it's a mix like real water, and it includes *Prorocentrum*, which forms real coastal blooms. The exact species still have to be confirmed |
| Carolina *Prorocentrum* (item 153300) | One marine, free-swimming dinoflagellate. The tube label looks like *Prorocentrum micans* | $8.50, phone orders only | A good single species. I may add it for the flask screens, where one known species gives a cleaner answer than a mix. Carolina lists 22 °C and low light for it |
| Ward's live *Amphidinium* (catalog 470176-428) | Marine, small swimming cells | $9.95, in stock, ordered online | The backup if Carolina won't sell to me. The species isn't given, and it's grown in a different medium from mine |
| Carolina bioluminescent dinoflagellates (item 153305) | *Pyrocystis*, the kind that glows when stirred. About 100 mL | $10.45 | Slow growing and from warm water. It could be an extra for the poster table, not a tank culture |
| PyroFarms PyroDinos | *Pyrocystis fusiformis* in a 200 mL pouch. The seller says it's non-toxic | $29 | The same glowing kind. Too slow to bloom in my 19 day bloom phase, and it wants warm water |
| Culture collection strains (NCMA), such as *Prorocentrum cordatum* | Research cultures, grown to order | About $190 and up | Too expensive |
| Ward's mixed marine diatoms and dinoflagellates | A mixed marine culture | $15.95 | The species aren't named in the listing, and part of it is diatoms |
| Carolina marine diatom mixture (*Cyclotella* and *Thalassiosira*) | Two diatoms | $23.95 | Diatoms aren't slowed by bubbling, and I already have *Thalassiosira* |
| Niles Biological *Peridinium* | A dinoflagellate | $7.50 and up | It lives in fresh water, so it wouldn't survive in my tanks |
| Carolina field-collected mixed diatoms | Wild-collected, unidentified | $13.65 | Fresh water, and unidentified |
| Gulf of Maine plankton tow | Wild plankton from the ocean | $200 and up | The only truly wild option I found. Too expensive, and unidentified |
| Carolina marine dinoflagellate mixture through Fisher | The same mix, sold by another store | Not shown | That listing is discontinued |

### The order of the experiments

1.  Sensor calibration (one or two afternoons). I make my homemade chlorophyll sensor match up with the spectrophotometer, This is the only job the spectrophotometer has, and I still have to find one to borrow (P5). The tanks can't run without it, because the bloom line is in real units.
2.  Aeration screen (4 days). Small flasks, to see which algae bubbling slows down.
3.  Peroxide screen (3 to 4 days, right after). Small flasks, to find a dose that kills the small algae and leaves the bigger ones alone.
4.  Peroxide half-life test (1 day, run alongside the peroxide screen). How fast peroxide disappears in our seawater.
5.  Dosing pump test (one afternoon). Checks that the pump delivers the right amount and that it spreads through a tank.
6.  Tank run (45 days). 14 small tanks with the device in charge.

The screens are short tests that choose the settings for the tank run. The tank run is the main experiment.

---

<!-- doc tab: 2. Words -->

## 2. Words I use a lot

|  |  |
| :-: | :-: |
| Word | What it means here |
| Bloom | Algae multiplying until there are far more than normal. In a tank, it's when chlorophyll goes above 10 micrograms per liter. |
| Chlorophyll | The green pigment algae use to capture light. More algae means more chlorophyll, so it's a quick stand-in for "how much algae." |
| Bloom line | 10 micrograms of chlorophyll per liter (µg/L). My forecast model was trained to predict water going above this line, so the tanks use the same one. |
| Fluorometer (the sensor) | My homemade sensor. Chlorophyll glows red when blue light hits it. The sensor flashes a blue LED and measures the red glow with a light sensor, then measures again with the LED off and subtracts, so room light doesn't count. |
| Reading | One sensor number: glow with the LED on, minus glow with the LED off, minus that day's blank. The calibration (P5) turns it into µg/L. |
| Blank | A reading of clean seawater with no algae, taken the same day. Subtracting it removes the glow that comes from the water and the container. |
| Culture | A jar of algae growing in nutrient water. |
| Dinoflagellate mix | The store-bought mix of three dinoflagellates (*Amphidinium*, *Gymnodinium* and *Prorocentrum*) that fills 10 of the 14 tanks. |
| Dinoflagellate | A kind of algae that swims with two tiny whips. Many red tides are dinoflagellates, and they're the kind that stirring is supposed to slow down. |
| Grazers | Tiny animals that eat algae, like copepods and ciliates. Real water has them. I strain out as many as I can. |
| Inoculate | Add algae to a flask or tank to start it. |
| f/2 and f/20 | f/2 is the standard recipe of nutrients, metals and vitamins for growing ocean algae. f/20 is the same recipe at one tenth the strength. |
| Salinity | How salty the water is. Open ocean is about 35. The western Sound in winter is about 27.5. |
| Regrowth test | The check of whether cells were killed. I put a measured sample of treated water and of untreated water into fresh nutrients and compare how much each grows back in a week. Stressed cells grow back. Dead cells don't. |
| Paper chromatography | A way to separate the pigments in algae. A drop of pigment extract goes on a strip of paper, a solvent climbs the paper, and the pigments spread out into colored bands. I use it as a picture for my poster, not as a measurement. |
| Arm (or group) | A set of flasks or tanks that all get the same thing. In the tank run, "the at-forecast arm" means the three tanks whose treatment starts the day the forecast fires. |
| Replicate, n | A copy. "n = 3" means each group has 3 identical flasks, so one odd flask can't decide the result. The screens have n = 3. The tanks have one tank per group, which is why the tank results are described and not given a pass or fail. |
| Control | Flasks or tanks that get everything the treated ones get except the treatment. They show what would have happened anyway. Section 4 lists every one. |
| Warm-up mean | A tank's average daily reading from day 14 to day 21, before nutrients go in. It's that tank's "normal." |
| Forecast probability, p | The model's daily output: a number from 0 to 1 for how likely a bloom is to start soon. |
| The forecast fires | The first day p reaches 0.45 for a tank. That's the start signal. |
| Lead time | How many days passed between the forecast firing and the tank crossing the bloom line. I can only know it afterwards. |
| Episode | One stretch of treatment, from switching on to switching off. |
| MAX\\_ON | The longest one episode can run: 192 hours for aeration, 3 doses for peroxide. |
| Residual | How much peroxide is still in the water, measured with the test kit. |
| mg/L and µg/L | Milligrams per liter and micrograms per liter. A microgram is a thousandth of a milligram. |
| Half-life | How long it takes for half of the peroxide to break down. |
| Percent cut | How much less a treated group grew than its control. A 50% cut means the treated flasks ended with half the sensor reading of the controls, each measured against its own start. The math is in P16. |
| 95% interval | The range the true answer probably falls in, given how much the replicates disagree with each other. Only the screens have these. |
| PASS, FAIL, INCONCLUSIVE | Used in the screens only. PASS means the result reaches the mark and the low end of the interval is above zero. FAIL means even the high end of the interval is below the mark. Anything in between is INCONCLUSIVE. |
| Pre-registration | Writing down the hypothesis, method and rules before collecting data. |
| Amendment | A dated change to the pre-registration. |
| Randomize | Let the computer decide which flask or tank goes where on the bench. |
| DO | Dissolved oxygen, in mg/L. |
| BSL-1 | Biosafety level 1, the lowest level. Organisms that don't cause disease in healthy people. |
| SRC | The science fair's Scientific Review Committee, which has to approve the project. |

---

<!-- doc tab: 3. Variables -->

## 3. The variables

### Independent variables (what I change on purpose)

  - In the screens: the airflow (still, gentle, high) and the peroxide dose (0, 0.8, 1.6 and 3.2 mg/L, plus three doses of 0.8).
  - In the screens: the algae, so I can see whether the kind of algae changes the effect.
  - In the tank run: when treatment starts. Never (untreated), the day the forecast fires (at-forecast arm), 3 days after it fires (3-days-later arm), or only once the bloom is there (at-bloom arm).
  - In the tank run: which treatment. Air, peroxide, or both.

### Dependent variables (what I measure)

  - Sensor readings every day in every flask and tank, turned into µg/L of chlorophyll. This is the main measure.
  - Regrowth: how much a treated sample grows back in fresh nutrients over 7 days, compared with an untreated sample.
  - pH, temperature, dissolved oxygen, and how much peroxide is left.
  - In the tank run: the highest chlorophyll each tank reaches, how many days it spends above the bloom line, the day it first crosses the line, how many hours of air and doses of peroxide it got, and how many times a person had to step in.
- In the dinoflagellate tanks: which of the three kinds I see under the microscope, since the balance between them can change.
  - Photos of each tank (water color and anything settled on the bottom), and paper chromatography of each tank before and after treatment. These are pictures for the poster, not measurements.

### Controlled variables (what I keep the same)

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| Variable | Kept at | How | Why it matters |
| Light | 16 hours on, 8 hours off, same lights for everything | Grow lights on outlet timers. Every vessel in an experiment sits under the same bank of lights, and positions are randomized | Algae grow faster with more light. If one group sat in the brightest spot, the light could look like a treatment effect |
| Temperature | Normal room temperature, one room for everything | Thermometer in every vessel every day. Treated and untreated tanks share the same benches on the same days | Temperature changes how fast algae grow. The dinoflagellates are sold as growing best at about 22 °C, so a classroom suits them. It's warmer than the Sound in winter, and I report that as a limit |
| Salinity | 27.5 on the refractometer | All water mixed to 27.5 in big batches and checked again before filling. Water taken out for a sample is replaced with the same volume of fresh seawater at 27.5. Evaporation is topped up with distilled water so the salt doesn't concentrate | 27.5 is the middle winter value for the western Sound in CT DEEP's measurements. Water that's too salty or too fresh stresses some algae more than others |
| Nutrients | Same recipe per liter | Measured by micropipette from labeled stock bottles (P2) | Nutrients are what cause the bloom. A small difference between tanks would drown out the treatment |
| Starting algae | Same amount in every vessel that holds the same algae | One mixed batch is measured and then split into every vessel on the same day. All 10 dinoflagellate tanks are filled from one batch | A tank that starts with more algae ends with more algae. With a mix, one batch also means every tank starts with the same balance of species |
| Container | Same size and shape within an experiment | All 1 L flasks for aeration, all 250 mL flasks for peroxide, one box model for the tanks | Shape changes how much light gets in and how the bubbles mix the water |
| Water volume | 500 mL, 200 mL or 4 L depending on the experiment | Graduated cylinder for flasks. Tanks are marked at the 4 L line | The dose depends on the volume |
| Time of day | Same time every day | Readings at the same hour, in the same tank order. | Algae glow differently over the day |

---

<!-- doc tab: 4. Controls -->

## 4. The controls, exactly

|  |  |  |
| :-: | :-: | :-: |
| Experiment | Control | What it answers |
| Aeration screen | Still flasks. Same water, algae and light, with no air | Did bubbling change growth at all? |
| Aeration screen | Gentle flasks, with only a few bubbles a second | Bubbles do two things: they stir the water and they add a little carbon dioxide, which algae use as food. Gentle bubbling adds the CO2 with almost no stirring. Comparing high with gentle tells me whether the stirring is what mattered |
| Peroxide screen | 0 mg/L flasks. They get the same volume of distilled water in place of peroxide | Did peroxide change growth? |
| Regrowth test | A sample from an untreated vessel, plus one heat-killed sample and one tube of fresh medium | The untreated sample has to grow and the heat-killed one must not, or the batch doesn't count. The fresh medium tube is the blank |
| Tank run | One untreated tank of the dinoflagellate mix. It gets the nutrients, blooms, and is never treated | The main comparison for the 9 treated dinoflagellate tanks. What does a bloom do when nobody touches it? |
| Tank run | One untreated *Nannochloropsis* tank and one untreated *Thalassiosira* tank | Each is the comparison for the one treated tank of the same algae. Different algae grow at different speeds, so a treated tank can only be compared with an untreated tank of the same algae |
| Tank run | The at-bloom arm. Treated only once the bloom is there | This is how blooms get handled now: wait until you can see it. The at-forecast and 3-days-later arms against this one ask whether early beats late |
| Sensor | The daily blank of clean seawater | Takes out the glow that isn't from algae |

If we end up with spare tanks, they become extra untreated tanks, added three at a time so each kind of algae gets one more.

---

<!-- doc tab: 5 and 6. Safety, supplies -->

## 5. Safety, and what has to happen first

### Before the first flask

1.  The Connecticut Science Fair's Scientific Review Committee (SRC) has to approve the project. On Nov 30 the fair told me it had been sent to the SRC for review. Nothing experimental gets started until they approve it.
2.  The exact species in the dinoflagellate mix are on the fair forms before I order it. And if I use collected water as a fallback, Mrs. Brown has to say yes in writing first. Nothing gets collected until she does.
3.  The forms are signed, including Form 3 (the risk assessment), and they match this version of the plan.
4.  We agree on a Designated Supervisor who is there whenever peroxide, bleach or acetone is used. At home that would be a parent, if the fair allows it.
5.  The place is settled, home or school, and the benches and access are confirmed (section 12). A change of location needs Mrs. Brown's written answer first. So does a hazardous chemical at home, which here means acetone. I don't have either answer yet.

### Protective gear

Goggles and nitrile gloves for every step that touches cultures, collected water or chemicals. A lab coat or an old long-sleeve shirt when mixing bleach or handling acetone. Hair tied back around the grow lights.

### Chemicals

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| Chemical | Amount | Hazard | How I handle it |
| Hydrogen peroxide, 3% | One drugstore bottle | Irritates eyes and skin | Diluted to 0.1% before use. Stored capped and away from light on a normal chemical shelf (at home, a shelf away from food) |
| Household bleach | About 2 gallons in all, most of it at the final tank cleanup. The school has bleach | Irritates eyes, skin and lungs. Must never be mixed with acids or ammonia | Only used to kill cultures before disposal, in a ventilated room |
| Acetone, 90% | Under 500 mL total, a few mL per sample. The school has acetone | Flammable, and the fumes shouldn't be breathed | For the calibration, for the chromatography extracts, and as the solvent the chromatography paper stands in. Fume hood or ventilated area, no flames, supervisor present. At school it's kept in the flammables cabinet. At home it's only allowed if Mrs. Brown confirms the forms allow it, and she hasn't yet. If she does, it's a small capped bottle, kept away from heat, flames and food, and opened only in the ventilated spot with an adult there. Used acetone goes in the school's chemical waste and never down the drain |
| Aquarium sea salt | About 3 kg | Low. Keep the dust out of eyes | Normal handling |
| Sodium nitrate, sodium phosphate, sodium metasilicate | A few grams of each | Sodium nitrate is an oxidizer, so it stays away from anything flammable. Sodium metasilicate is strongly alkaline and can burn skin and eyes. I'll read each SDS before opening them | Gloves and goggles while making the stock solutions. Stocks are kept in labeled plastic bottles in the fridge (at home, inside a closed box marked as not food) |

### Electrical

Lights, air pumps, the dosing pump, the device and a laptop all plug into GFCI outlets, or into portable GFCI adapters where the outlets aren't GFCI. That's likely at home. Together they draw under about 400 W. Cords and air lines are run where nobody trips on them, and nothing electrical sits where a leaking tank could drip on it. At home the tanks sit in a spill tray, so a leak stays off the floor.

### Living things

All three cultures are store-bought: *Nannochloropsis*, *Thalassiosira* and the dinoflagellate mix. I'm asking Carolina for the exact species in the mix and whether any make toxins, and I don't order until I know. Some dinoflagellates do make toxins, so I treat the mix more carefully than the others: gloves every time, lids on the tanks, everything bleached before disposal, and nothing from it goes into outdoor water. The same care applies to collected algae if I use that fallback. There are no vertebrate animals and no human subjects. Nothing alive leaves the lab.

### Collecting the water (fallback only)

An adult comes with me. I collect from the shore or a dock, not from a boat, and I don't wade in. The water is cold in December, so I use a bucket on a rope or a long-handled dipper. Gloves on, and hands washed afterwards.

### If something goes wrong

  - Splash in the eyes: rinse at the eyewash for 15 minutes (at home, under the running tap) and tell the supervisor.
  - Spilled culture: wipe it up with paper towels, spray the spot with diluted bleach, and bag the towels.
  - Spilled acetone: no flames, open the windows, wipe up, and the towels go in chemical waste.
  - Broken glass: broom and dustpan into the broken glass box. No picking it up by hand.
  - A tank leaking near an outlet: unplug at the wall first, then deal with the water.

## 6. Equipment and supplies

The priced list is in my supply spreadsheet. Updated Dec 9: where this table says Borrow or School, the item is the school's. If the work is at home, each of those comes home on loan or gets replaced. No loan is arranged yet. This table is what each experiment needs and where I'm hoping to get it. As of Dec 5 the school has acetone, bleach, nitrile gloves, transfer pipettes, and peroxide test kits and strips, so I don't have to buy those.

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| Item | How many | Used for | Source |
| 1 L flasks, all the same type | 27 | Aeration screen | Borrow from school labs |
| 250 mL flasks, all the same type | 42 | Peroxide screen (39) and half-life test (3) | Borrow |
| 50 mL tubes or small containers, all the same type | About 45 if I wash and reuse them between the screen and the tank run | Regrowth tests | Borrow or buy |
| Clear plastic storage boxes, 8 qt or bigger, one model | 16 (14 plus 2 spares) | Tank run | Buy |
| Nylon mesh strainers, one about 150 to 200 µm and one about 50 to 80 µm | 1 each | Only for the fallback: straining grazers out of collected water | Buy only if needed |
| Buckets with lids, 5 gallon | 2 | Collecting water and mixing seawater | Buy |
| Microscope | 1 | Looking at what's in the dinoflagellate mix and checking the cultures. No counting | Borrow |
| Micropipettes (10 to 100 µL and 100 to 1000 µL) with tips | 1 each | Doses, nutrients, samples | Borrow |
| Graduated cylinders (10, 100 and 1000 mL) | 1 each | Volumes and the airflow check | Borrow |
| 100 mL volumetric flask | 1 | Checking salinity by weight if there's no refractometer | Borrow |
| Balance that reads to 0.01 g | 1 | Making stock solutions, and salinity by weight | Borrow |
| Refractometer | 1 | Salinity | Buy or borrow. If we can't get one, I check salinity by weight (P1) |
| Spectrophotometer or spectrometer that reads from 630 to 750 nm, and glass cuvettes. Not found yet: the school colorimeter stops at 635 nm | Two sessions | Sensor calibration, once on *Nannochloropsis* and once on the dinoflagellate mix | Borrow |
| Refrigerator space | One shelf | Stock solutions and acetone extracts. At home the stock bottles go in a closed box marked as not food. Where acetone extracts would be kept cold at home isn't decided | School |
| Grow lights and outlet timers | Enough to cover the benches evenly | Light | Buy |
| Air pump (about 45 L/min), tubing, valves, air stones | 1 pump | Aeration. The most it has to run at once is 7 tanks, about 17 L/min | Buy |
| Peristaltic dosing pump | 1 | Peroxide tanks | Buy |
| Low-range peroxide test kit and peroxide test strips | 1 kit and 1 tube of strips | Peroxide readings | School has both. I still have to check their ranges and how many tests are left |
| pH meter, thermometer | 1 each | Daily checks | Have or borrow |
| Oxygen meter or multiparameter meter | 1 | 14 tanks for 45 days is about 630 oxygen readings, which is too many for drop kits | I've asked CT DEEP to lend one. Backups are the school or renting |
| Glass fiber filters (GF/F) and a filter holder | About 50 | Calibration, and filtering the chromatography samples | Asking Ms. Fernandez, or buy |
| Hot plate or water bath | 1 | Making the heat-killed sample for the regrowth test | Borrow |
| Vacuum filter flask, funnel and pump | 1 set | Filtering the algae out of the chromatography samples | Borrow. Ms. Dodita, a chemistry teacher, has a Buchner funnel and vacuum setup in her room (Dec 7). I still have to check the funnel's size so the filters fit |
| Chromatography paper and jars with lids | Enough for about 28 runs | Paper chromatography for the poster | Borrow or buy |
| Sea salt and distilled water | About 3 kg of salt and about 30 gallons of water | All the seawater | Buy |
| Marine Dinoflagellate Mixture (Carolina item 151372) | 3 bottles | The main culture | Buy, about $20 a bottle. Not ordered until the species are on the forms |
| The device (ESP32 board, sensor, relays) and a laptop | 1 | Tank run | Have |

---

<!-- doc tab: 7. Shared procedures -->

## 7. Shared procedures

The experiments in sections 8 to 11 point back to these by number.

### P1. Make seawater that matches the western Sound

The tanks are meant to copy real western Long Island Sound water, based on CT DEEP's measurements from 2014 to 2025. Artificial sea salt has almost no nitrogen, phosphorus or silicon in it, which means the nutrients I add are the only ones there.

1.  Fill a clean bucket with distilled water and write down the volume.
2.  Stir in sea salt a little at a time. It takes roughly 29 g per liter, but I go by the salinity check and not the scale.
3.  Wait 10 minutes for it to dissolve, then check the salinity. Add salt (or distilled water if I overshoot) until it reads 27.5.
4.  Add the warm-up phosphate and silicate (P2) for the volume in the bucket.
5.  Add the diluted f/2 (P2): 0.1 mL for each liter, which is 2.0 mL for 20 L. This is the warm-up nitrate, and it brings a small amount of trace metals and vitamins with it. My f/2 is one bottle with the nitrate, metals and vitamins mixed together, so at the normal dose it would add about 100 times my whole bloom pulse. That is why I use it at one thousandth strength. [Ms. Fernandez still has to check this.] Every vessel gets the same metals and vitamins. Diatoms need them and DEEP doesn't measure them, and adding them everywhere keeps nitrogen, phosphorus and silicon as the only nutrients I control.
6.  Label the bucket with the date, the salinity and "warm-up."

The whole project needs about 100 liters, which I'll make 20 liters at a time.

Checking salinity. A refractometer is the easy way: one drop, read 27.5. If we can't get one, I check by weight:

1.  Weigh a dry 100 mL volumetric flask on the 0.01 g balance.
2.  Fill it to the line with distilled water and weigh it.
3.  Empty it, rinse it with the seawater, fill it to the line with seawater at the same temperature, and weigh it.
4.  Subtract the empty flask from both, then divide the seawater weight by the distilled water weight.

At salinity 27.5 that ratio should be about 1.021. I worked that out from standard seawater density values and I'll confirm it against a published table before I rely on it. Each salinity unit changes the weight of 100 mL by only about 0.08 g, so I do it three times and average. This is good to about 1 salinity unit, which is rougher than a refractometer.

### P2. Nutrient stocks and doses

Each stock is made once, kept in the fridge and labeled with its name, date and recipe. There is also a diluted f/2: 1 mL of f/2 in 99 mL of distilled water. It takes the place of the nitrate stock for the warm-up. The nitrate stock is still used for the bloom pulse.

|  |  |  |
| :-: | :-: | :-: |
| Stock | Recipe | Note |
| Nitrate | 0.59 g sodium nitrate in 100 mL distilled water |   |
| Phosphate | 0.138 g sodium phosphate monobasic monohydrate in 100 mL |   |
| Silicate | 2.02 g sodium metasilicate nonahydrate in 100 mL | Plastic bottle only, because silicate slowly etches glass |

Doses for one 4 L tank:

|  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: |
|   | Nitrate stock | Phosphate stock | Silicate stock | What it copies |
| Warm-up (day 0, every tank) | 0.4 mL of diluted f/2 | 0.43 mL | 0.13 mL | The low nutrient levels in the Sound right after the spring bloom |
| Bloom pulse (day 21, every tank) | 0.41 mL | 0.40 mL | 1.99 mL | What a real spring bloom uses up: the winter level minus the level after the bloom |

Where these come from: in DEEP's data, nitrate and silicate build up over the winter, and then the spring diatom bloom uses up about 90% of them by March and April. The bloom pulse is that difference, about 7.1 µM of nitrogen, 1.0 µM of phosphorus and 35 µM of silicon. I worked the recipe out per 10 L, and a 4 L tank gets 0.4 of each amount. The warm-up nitrate comes from the diluted f/2, which gives about 0.9 µM of nitrogen against a target of 0.7.

Three things to watch.

First, regular f/2 has about 100 times more nitrate than my whole bloom pulse. If I added algae straight from an f/2 culture, the leftover nutrients in that little bit of water could be bigger than the pulse. That's why the last culture before any experiment is grown in f/20 (P3).

Second, the pulse may be too small to cross the bloom line. A rough rule is that each µM of nitrogen grows about 1 to 2 µg/L of chlorophyll, which puts the peak somewhere around 7 to 14 µg/L, right at the 10 µg/L line. With no pilot tanks, I need another way to find out. My plan is a trial jar: a few days after the dinoflagellate culture is growing, I give one jar the bloom pulse and watch it for a week. If it doesn't clearly pass 10 µg/L, I multiply the whole pulse by one fixed factor (say 3, keeping the same ratios), write the factor down before day 0, and use it in every tank.

Third, a culture carries nutrients from the bottle it grew in. That's one reason every culture is grown in a jar first and added to the tanks as a small measured amount.

### P3. Grow the algae

1.  Each kind of algae grows in its own labeled jar of f/2 medium at salinity 27.5, under the grow light.
2.  Swirl each jar gently once a day so the cells don't settle. Caps stay loose so air can get in.
3.  Keep 2 backup jars of each kind going at all times, in case one gets contaminated or crashes.
4.  Once a week, look at a drop under the microscope. For the store-bought algae, a healthy culture is one kind of cell with no little swimming animals mixed in. For the dinoflagellate mix, I write down which of the three kinds I see and roughly how much of each.
5.  Move the cultures to the experiment's temperature at least one transfer before the experiment, so they're used to it.
6.  For the last transfer before any experiment, grow them in f/20.
7.  Read the culture with the sensor (P4) on the day of the experiment, so every vessel can start with the same amount of algae.
8.  The dinoflagellate mix needs gentler handling. It arrives in Carolina's own medium, so I move it into f/2 made without the silicate a little at a time, about one part culture to four parts new medium, and step it up the same way each time it gets dense. Dinoflagellates don't like being diluted hard. I swirl it very gently, because shaking is the thing they're sensitive to. If it won't grow in f/2, I use Carolina's seawater medium for it.

The *Nannochloropsis* stock has been growing at home since Dec 5. That's just keeping the stock alive. Nothing is measured on it for the experiment.

### P4. Read the sensor

1.  Read at the same time every day, and in the same tank order.
2.  Mix the vessel gently first. Flasks get 10 slow swirls. Tanks get a gentle stir with a clean rod.
3.  Algae glow differently depending on how much light they just had, so every vessel is read in the same light state. For flasks, samples sit in the dark for 15 minutes first. For tanks, the room lights are off or the tank is shaded the same way each time.
4.  For tanks, I dip the same sensing head into each tank to the same depth, wait for the number to settle, and take 3 readings. I rinse the head in clean seawater before the next tank so nothing is carried over.
5.  Average the 3 readings. Three is enough to catch one bad reading without tripling the work.
6.  Read the blank the same way.
7.  The reading is the average minus the blank. The calibration turns it into µg/L. It gets written down with the vessel code, date and time.
8.  The sensor's gain setting stays the same for a whole experiment. Changing it would mean redoing the calibration.

The sensing head doesn't stay in a tank. The forecast uses one reading per tank per day, so a dip of a couple of minutes is enough. The readings have to happen every day for all 45 days, including the warm-up, because the warm-up readings give each tank its normal level and give the model its history.

### P5. Calibrate the sensor against the spectrophotometer

The sensor gives counts, not real chlorophyll units. In the old plan that only mattered for the graphs. Now it matters for the experiment itself, because the bloom line is 10 µg/L and the device has to know when a tank crosses it. So the calibration has to be finished before day 0. Pulling the chlorophyll out with acetone and measuring it on a spectrophotometer is the standard way to get real units. Updated Dec 9: the school colorimeter only goes up to 635 nm, and step 7 needs readings from 630 to 750 nm (nm is nanometers, the unit for the color of light), so it can't do this. I need to borrow a spectrophotometer or spectrometer that covers 630 to 750 nm, and I haven't found one yet. One that would work on paper is the PASCO Wireless Spectrometer (PS-2600). PASCO's website lists it as covering 380 to 950 nm. It comes with plastic cuvettes, so I'd still need glass ones (step 6).

1.  Grow the culture until it's clearly green. A dense culture matters here, because a faint extract reads too low on the spectrophotometer to trust.
2.  Make a dilution series in seawater: 100%, 50%, 25%, 12.5%, 6% and 0% (the blank).
3.  Read each dilution 3 times with the sensor (P4).
4.  Filter a measured volume (for example 50 mL) of the 100% and 50% samples through glass fiber filters.
5.  Fold each filter into a tube with 5 mL of 90% acetone. Cap it, wrap it in foil because light breaks chlorophyll down, and leave it in the fridge for 24 hours while the acetone pulls the chlorophyll out.
6.  Let the bits of filter settle and pour the clear liquid into a glass cuvette. Acetone dissolves plastic ones.
7.  Measure absorbance at 750, 664, 647 and 630 nm, with plain 90% acetone as the blank.
8.  Subtract the 750 nm value from the other three. 750 nm only picks up cloudiness.
9.  Chlorophyll a in µg per mL of extract = 11.85 × A664 - 1.54 × A647 - 0.08 × A630. This is the Jeffrey and Humphrey (1975) equation.
10. Multiply by the extract volume (5 mL) and divide by the liters of water filtered. That gives µg/L in the original water.
11. Plot µg/L against the sensor reading and fit a straight line. The slope turns any reading into µg/L.

I do this twice: once on *Nannochloropsis* and once on the dinoflagellate mix. Different algae glow differently for the same amount of chlorophyll, so a line fitted on one can be off for the other. Each tank uses the line for its own algae. *Thalassiosira* gets its own line too if there's time, and if not I use the dinoflagellate line for it and say so.

I'm not measuring the sensor's lower limit as a separate test. The regrowth tubes use the stronger mix, 5 mL in 45 mL, so they can be read.

The acetone steps happen in a fume hood or a ventilated area, with no flames and the supervisor there. Updated Dec 9: the old plan said acetone never comes home. I have a space at home where I can control it, so the acetone steps can be done there, but only if Mrs. Brown confirms the forms allow it. She hasn't answered, so this isn't cleared. If it's cleared, the rules at home are: a ventilated space away from any flame, an adult there the whole time, only a few mL out at once, and every container capped unless I'm pouring from it. If it isn't cleared, the acetone steps move to a lab for an afternoon. Which lab isn't arranged yet.

### P6. Looking under the microscope (no counting)

Live-cell counts with a stain were in the plan until Dec 6, and I took them out. The sensor is the main measure now, and the regrowth test (P7) is what shows whether cells were really killed. The microscope is still used, but only to look.

1.  Put a drop of the culture or tank water on a plain slide with a cover slip.
2.  For the store-bought algae, check that there is one kind of cell and no little swimming animals.
3.  For the dinoflagellate mix, write down the two or three most common kinds of algae, roughly how big they are, and whether any grazers are there.
4.  Note whether the cells look whole or broken.
5.  Take a phone photo through the eyepiece.

What this costs me: a sensor can be fooled. Peroxide can bleach chlorophyll so the cells glow less without dying. That's why every treated result is paired with a regrowth test, and why a drop on the sensor that the regrowth test doesn't back up gets reported as "cells bleached or damaged, not killed." Ms. Fernandez and I worked through this change together on Dec 6.

### P7. Regrowth test

A drop in the sensor reading can't tell me whether cells are dead. Bleached or stressed cells glow less, and they can recover. What matters for a bloom is whether the cells can still multiply, so I move a sample into fresh food and watch.

1.  Mix the vessel (10 gentle inversions).
2.  Take exactly 5.0 mL and add it to 45 mL of fresh f/2 in artificial seawater, in a clean labeled 50 mL tube. That's a 1 to 10 dilution, and it's the same for every tube in the project.
3.  Every batch also gets three extra tubes. One is a heat-killed sample: healthy culture heated in a water bath until the cells are dead, then transferred the same way. One is a sample from an untreated healthy culture. One is fresh medium with nothing added, which is the blank.
4.  All tubes are the same type, sit together under the culture light in random order. Each is labeled with its code and what it is. They stay at normal room temperature, so a week is long enough to see growth.
5.  Read each tube with the sensor on days 0, 2, 4, 7 and 14, and subtract the blank tube's reading from the same day.
6.  The number that counts is how many times each tube grew: its day 7 reading divided by its day 0 reading. A treated tube is always compared with the untreated tube started the same day. If the untreated tube grew 8 times and the treated one grew 2 times, regrowth was cut by 75%. Dividing by the tube's own start matters because a treated tank has fewer cells to begin with. If a tube's day 7 reading is no higher than the blank's own noise (the blank's average plus 3 times its spread), it's recorded as "no regrowth in 7 days."
7.  The day 14 reading is extra. If a tube shows growth at day 14 that wasn't there at day 7, I report it as slow recovery.
8.  Write down the peroxide strip reading of the sample when it was taken.

|  |  |
| :-: | :-: |
| Number | Why |
| 5 mL into 45 mL | It gives the cells fresh food and leaves enough algae for the sensor to read on day 0. It also dilutes any peroxide left in the sample 10 times (0.8 mg/L becomes 0.08 mg/L). I write down the strip reading too, so leftover peroxide can be ruled out |
| 7 days | Long enough for live cells to clearly grow, and short enough to fit the schedule |
| Days 0, 2, 4, 7 and 14 | The first four show the shape of the regrowth, and day 7 decides. Day 14 catches a few survivors that needed longer |
| Untreated tube must reach 4 times its day 0 reading | 4 times is two doublings in a week, which a healthy culture should manage. If it doesn't, something was wrong with the medium or the light |

If the heat-killed tube grows, or the untreated tube doesn't, every result from that batch is marked inconclusive and decides nothing.

A week can't prove every cell is dead. A handful of survivors could take longer than that to show. So I word the result as "no regrowth within 7 days," not "all dead."

### P8. Make the peroxide doses (fresh every day)

3% peroxide holds 30 mg in every mL. One flask needs less than a milligram, which is too small to measure directly, so every dose goes through a weaker working solution.

1.  Make 0.1% peroxide: 1 mL of 3% plus 29 mL of distilled water. That's 30 mg in 30 mL, or 1 mg per mL.
2.  Label it with the date and throw it out at the end of the day, since peroxide breaks down.
3.  The dose is (mg/L wanted) × (liters of water). The answer in mg is also the mL of working solution to add.

|  |  |  |
| :-: | :-: | :-: |
| Dose | Per 200 mL flask | Per 4 L tank |
| 0.8 mg/L | 160 µL | 3.2 mL |
| 1.6 mg/L | 320 µL | not used in tanks unless the screen points to it |
| 3.2 mg/L | 640 µL | never (above the tank limit) |

Where the doses come from: a published study (Randhawa and others, 2012) found that about 0.91 mg/L cut tiny 2 µm algae in half within 24 hours, and bigger cells were hit less. So 0.8 mg/L sits just under that level, 1.6 mg/L should clearly cut the small cells, and 3.2 mg/L shows what happens higher up. Each dose is double the one before.

The ceiling for the tanks is 2.8 mg/L. That number is a limit proposed in a published study on pond treatments, but my sources also report harm to some small animals below it, including krill at about 0.86 mg/L. So I don't treat 2.8 as safe. It's only the emergency stop, and the planned dose of 0.8 stays under the krill number.

### P9. Measure peroxide

The low-range kit is accurate but a kit only has about 30 tests. I use it for the readings that decide something: the 3-pulse flasks, the half-life test, and the reading before each tank dose. Test strips cover everything else, including the check against the 2.8 mg/L stop. Each reading gets written down with its time. The school has kits and strips. Before the screens I'll check what range they read and count the tests left.

### P10. Brine shrimp safety test (removed)

This test was taken out on Dec 5, on advice from Ms. Fernandez. The number P10 stays so the other procedure numbers don't change. Without it, I make no claim about whether the treatments are safe for animals.

### P11. pH, temperature and oxygen

pH and temperature are read in every vessel every day at reading time. Oxygen is read in every tank daily. In the aeration screen, oxygen is read at dawn after 48 hours in the high and still flasks. Dawn is when oxygen is lowest, because the algae have been using it up all night with no light to make more. The pH meter is calibrated with pH 7 and pH 10 buffers before each experiment, since seawater sits between those two. Each probe is rinsed between tanks.

### P12. Measure airflow

I'm not buying a flow meter. I measure airflow by how fast the air pushes water out of an upside-down graduated cylinder.

1.  Fill a 100 mL graduated cylinder with water and turn it upside down in a tub of water so it stays full.
2.  Hold the end of the air line under its mouth.
3.  Time how long the air takes to push out a known volume. At 300 mL/min, 100 mL takes 20 seconds.
4.  Adjust the valve until it's right. Check every line once a day.

### P13. Labels and random positions

1.  The analysis program gives every flask or tank a code (like AL07) and a random spot on the bench. The random seed is the setup date, written in the log, so anyone can recreate the same layout.
2.  Each label shows the code, the algae and the treatment, in plain words.

This experiment isn't blinded, so I know which flask or tank got which treatment (decided Dec 7). The main measurements come from the sensor, which gives a number without anyone judging it. The random positions stay, so that a brighter or warmer spot on the bench can't favor one group.

### P14. Record keeping

I keep a bound lab notebook in pen, dated every day, with what was done, what I saw and anything odd. Every number also goes into the spreadsheet templates the same day. Every time a person has to step in and fix something on the device, that goes in the log too, because the whole idea is that the device runs by itself. Mistakes get written down, not quietly fixed.

### P15. Cleanup and disposal

1.  Add household bleach to every flask, tube and tank, about 1 part bleach to 10 parts water, and wait 30 minutes.
2.  Pour it down the sink with a lot of running water.
3.  Anything that held the dinoflagellate mix is always bleached first. If I use the collected-water fallback, that includes the strainers, the collecting bucket and any leftover collected water.
4.  Used acetone goes in the school's chemical waste container. If the work is at home, it waits in a capped, labeled jar until it can go there. How it gets there isn't arranged yet.
5.  Rinse everything, let it dry and put it away.

### P16. How the results get worked out

I wrote a program (bench_analysis.py) that does the math the same way every time. I tested it on made-up numbers before any real data existed. It was written for the old plan, so before the first screen it has to be updated for 14 tanks and for sensor readings in place of cell counts.

For the screens, the percent cut works like this. The program takes each flask's ending sensor reading divided by its starting reading, which is how many times it grew. It averages that across the treated flasks and across the controls. It does the averaging on a log scale, which is the fair way to average things that multiply. Then:

cut = 1 - (treated growth ÷ control growth)

Example: the control flasks go from 2 to 8 µg/L, so they grew 4 times. The treated flasks go from 2 to 2.4 µg/L, so they grew 1.2 times. The cut is 1 - (1.2 ÷ 4) = 0.70, or 70%.

Comparing each flask with its own start means a flask that happened to start a little high doesn't get an unfair edge.

The 95% interval is a Welch t-interval, a kind that doesn't assume the two groups are equally spread out. With 3 flasks per group the interval comes out wide, so I expect several inconclusive results.

For the tanks there's one tank per group, so there are no intervals and no pass or fail. Section 11 says what I report in their place.

A vessel can only be left out of the main analysis for a reason on this list, which was written in advance:

|  |  |
| :-: | :-: |
| Reason | Rule |
| Contamination (store-bought algae) | Other kinds of cells make up more than 10% of what I see, or animals that eat algae show up, in 2 microscope checks in a row |
| Grazers (dinoflagellate mix) | Animals that eat algae show up in 2 microscope checks in a row. Other kinds of algae don't count as contamination here, since it's a mix on purpose |
| Crash before treatment (tanks) | The day 21 reading is under 10% of the day 0 reading, or too low for the sensor to read |
| Dose error (peroxide screen) | The first peroxide reading after dosing is outside 50% to 150% of the planned dose |
| Airflow error (aeration screen) | Airflow more than 25% off target on 2 checks in a row |
| Equipment failure | The vessel didn't get its treatment for more than 12 hours, or got the wrong dose |
| Lost vessel | Spilled, broken, lost more than 10% of its water by accident, or got the wrong culture. Planned samples don't count, because every tank gives the same ones and the water is replaced |

A safety stop is not a reason to leave a tank out, and neither is a tank that doesn't bloom. Those are results. With one tank per group, a tank that has to be left out leaves a hole in the comparison, and I report the hole. I don't fill it.

Two checks can make a result inconclusive without leaving anything out. In a screen, if the control flasks themselves crash (they end below half of where they started), that kind of algae can't be judged. In the tank run, if an untreated tank never crosses the bloom line, there was no bloom to treat for that kind of algae.

### P17. Fallback: collect and prepare algae from the Sound

This is a fallback, and it only happens after Mrs. Brown says it's allowed. If I can do it, I grow it next to the dinoflagellate mix and compare the two. With only a small amount, that means a few flasks beside the screens, not extra tanks.

1.  Collect about 10 liters of surface water in a clean bucket with a lid. An adult comes with me. I write down the place, date, time, water temperature and what the water looks like.
2.  Back at the lab the same day, measure the salinity of the collected water and write it down.
3.  Pour the water through the coarse strainer (about 150 to 200 µm). This takes out the larger animals, like copepods.
4.  Look at a drop under the microscope. Write down which kinds of algae are there, roughly how big they are, and whether any grazers are left.
5.  If the algae I see are small enough, pour the water through the finer strainer too (about 50 to 80 µm) to take out more grazers. If the algae are big cells or long chains, skip this step, because the fine strainer would take them out as well.
6.  Add about 1 liter of the strained water to 1 liter of f/2 medium at salinity 27.5 in a clean jar, and keep 2 backup jars. Grow it under the culture light like the other cultures (P3). The rest of the collected water is bleached and poured out.
7.  Check it under the microscope every few days. The mix will probably change in the jar as some kinds outgrow others. I write down what it is when it goes into the tanks, because that's the culture I'm actually testing.
8.  Before any experiment, it gets its last transfer in f/20, and every vessel is filled from one well-mixed jar.

A coffee filter is not a substitute for the strainers. It's fine enough to take out the algae too. The smallest grazers will get through both strainers, which is why the weekly microscope check stays.

Written before I collect anything: it has been warm lately, so I'm hoping for some big cells, but winter water here is usually mostly diatoms. I'll write down what I actually find the day I collect it, and my predictions for the screens and tanks get written after that and before anything is treated.

### P18. Paper chromatography for the poster

This is a picture, not a measurement. It shows the pigments in each tank before and after treatment, side by side. The sensor is what measures whether the chlorophyll went down.

1.  Take the same volume of water from the tank every time. The volume isn't set yet (section 15). My estimate is about 250 mL, and I'll test it on the trial jar first. In a 4 L tank, 250 mL is about 6% of the water, so I want the smallest sample that still works.
2.  Filter the sample through a glass fiber filter with the vacuum pump. The algae stay on the filter. Pour the filtered water back into the same tank, so the tank stays at 4 L and nothing new is added. The flask and funnel are rinsed with distilled water between tanks, and they never touch acetone or bleach.
3.  Fold the filter in half with tweezers, algae side in, and put it in a labeled tube.
4.  In the fume hood or the cleared acetone spot (P5), with the supervisor there and no flames, add a small measured amount of acetone to the tube. Cap it, wrap it in foil and leave it in the fridge overnight.
5.  Keep the "before" extract cold and dark until the "after" extract from the same tank is ready.
6.  Put the same number of drops of each extract on a pencil line near the bottom of one strip of chromatography paper, letting each drop dry before the next.
7.  In the fume hood or the cleared acetone spot (P5), stand the paper in a covered jar with a little acetone in the bottom, below the pencil line.
8.  When the solvent has climbed most of the way up, take the paper out, mark how far the solvent got, and photograph it right away. The green fades in light within minutes.
9.  Label the photo with the tank code, the date and which spot is which.

Each tank gives two samples. A treated tank gives one when its forecast fires, before the treatment goes on, and one when its first episode ends. An untreated tank gives its two on the same days as the first and the last treated tank of the same algae. That's 28 extractions in all.

The school has what I need for this: Ms. Dodita, a chemistry teacher, has a Buchner funnel and vacuum setup in her room, and she says it isn't perfect but it works. I still need to find out the funnel's size so that I buy glass fiber filters that fit it (section 15). Whether that setup can come home on loan isn't arranged yet. If acetone isn't cleared for home, I still have to decide whether the chromatography moves to a lab or is left out. It's a picture for the poster, not a measurement.

A darker band means more pigment, but only roughly. How dark it looks depends on how much I spotted and how long it sat in the light, so I don't turn the bands into numbers.

---

<!-- doc tab: 8. Aeration screen -->

## 8. Experiment 1: aeration screen

The question is which algae strong bubbling slows down, and whether it leaves the diatom *Thalassiosira* alone.

What I expect, written in advance: after 48 hours at the high airflow, *Thalassiosira* is cut by less than 20% compared with the still flasks. For the dinoflagellate mix, I predict a cut of at least 30%, because dinoflagellates are the kind of algae bubbling is supposed to slow down. I haven't found a bubbling study on these exact species, so this is a real test and not a sure thing.

### Setup

|  |  |  |  |
| :-: | :-: | :-: | :-: |
|   | Still | Gentle | High |
| Airflow | None | A few bubbles a second | 300 mL/min |
| *Nannochloropsis* | 3 flasks | 3 flasks | 3 flasks |
| *Thalassiosira* | 3 flasks | 3 flasks | 3 flasks |
| Dinoflagellate mix | 3 flasks | 3 flasks | 3 flasks |

That's 27 flasks. Each is a 1 L flask holding 500 mL of culture.

### Why these numbers

|  |  |
| :-: | :-: |
| Number or choice | Why |
| 300 mL/min into 500 mL | That works out to 0.6 liters of air per minute for each liter of water. It's the high rate from a published study on bubbling a dinoflagellate (Sung and Gobler), and it's the same rate the tanks will use |
| 500 mL in a 1 L flask | Same as the study, and it leaves room to bubble without splashing out |
| 48 hours of bubbling | Two of the device's 24 hour air rounds, back to back. From what I've read, bubbling pauses cell division more than it kills. The 24 hour reading shows what one round does and the 48 hour reading shows what two do |
| 48 more hours with the air off | To see how fast the algae bounce back. That tells me how often the device would have to switch on again |
| 30% mark for big swimming cells | The published study saw cuts of 21% to 63% in a dinoflagellate. 30% is toward the low end of that and still big enough to matter. It applies to the dinoflagellate mix |
| Under 20% for the diatom | The treatment is supposed to leave the good algae alone. 20% is my line for "not really reduced" |
| 3 flasks per group | The smallest number that lets me calculate a spread. More would be better, but each extra replicate adds 9 flasks |
| Sensor readings every day, from 0 to 96 hours | The 24 hour reading matches one air round in the tanks. 48 hours is the end of bubbling, and 96 hours is the end of the recovery time |

### Steps

1.  Set out the flasks in the random layout (P13).
2.  Fill each with 500 mL of P1 seawater.
3.  Read each culture with the sensor (P4), then add the same measured volume to every flask of that kind from one mixed culture.
4.  Take the 0 hour sensor reading (P4) of every flask.
5.  Put an air stone at the bottom of each gentle and high flask, each on its own valve, and set the airflow (P12).
6.  Bubble for 48 hours without stopping. Check the airflow once a day.
7.  Every day: sensor reading, pH and temperature in every flask.
8.  At 48 hours: sensor reading of every flask, and a look under the microscope at one flask from each group to see whether the cells seem whole or broken (P6). Then turn the air off.
9.  At dawn after the 48 hour mark: oxygen in the high and still flasks.
10. Keep reading daily on days 3 and 4. The 96 hour reading is the final one.
11. Bleach and clean up (P15).

### What it decides

Each prediction is checked the same way. A "cut of at least 30%" passes if the cut reaches 30% with the low end of the interval above zero. A "less than 20%" prediction passes if the cut is under 20%. Anything else is inconclusive.

It also tells me what to expect from the air tanks. If bubbling doesn't cut the dinoflagellate mix in the flasks, I expect the air-only tanks to look like the untreated tank, and I say so before the tank run starts.

I also report high against gentle, what one day of air did compared with two, how fast each group grew back after the air stopped, and the pH and oxygen differences.

---

<!-- doc tab: 9. Peroxide screen -->

## 9. Experiment 2: peroxide screen, and how fast peroxide disappears

The question is whether small doses of peroxide kill the smallest algae and spare the bigger ones.

The main hypothesis (S3) has two parts, and both have to hold. Three daily doses of 0.8 mg/L cut the *Nannochloropsis* sensor reading by at least 50% by 72 hours compared with no peroxide. And the regrowth test shows at least a 25% cut, which is how I know the cells were killed and not just bleached. Until Dec 6 the first part was measured with live-cell counts.

The second hypothesis (H5) is about size. At each dose, the cut should be biggest in the smallest algae and smallest in the biggest. *Nannochloropsis* is the smallest. Where *Thalassiosira* and the dinoflagellate mix fall depends on their sizes, which I measure under the microscope first. I write the expected order down before the screen starts. One limit I'll state in the write-up: with only one culture of each size, I can't fully separate "size" from "kind of algae."

### Setup

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| Group | *Nannochloropsis* | *Thalassiosira* | Dinoflagellate mix |
| 0 mg/L (control) | 3 | 3 | 3 |
| 0.8 mg/L, once | 3 | 3 | 3 |
| 1.6 mg/L, once | 3 | 3 | 3 |
| 3.2 mg/L, once | 3 | 3 | 3 |
| 0.8 mg/L on days 0, 1 and 2 | 3 | none | none |

That's 39 flasks of 250 mL, each holding 200 mL, plus 3 half-life flasks of plain seawater. 42 in all.

### Why these numbers

|  |  |
| :-: | :-: |
| Number or choice | Why |
| Three doses of 0.8 mg/L | This is exactly what the device does in the tanks, so the screen tests the real tank dose |
| Re-dose only if 0.5 mg/L or less is left | So peroxide can never build up from one day to the next |
| 1.6 mg/L once | It repeats the published result. It should cut the small cells at least 50% in 24 hours and spare the bigger ones |
| 50% mark | It matches what the published study measured (the dose that cuts cells in half), and it's the size of cut that would make a real dent in a bloom |
| 25% regrowth mark | Half of the 50% mark. Regrowth is a different kind of measurement so I don't expect it to match exactly, but it has to show that a good share of cells were really killed |
| 200 mL in 250 mL flasks | Small enough that 42 flasks fit on a bench, big enough to take several samples |
| Sensor readings at 0, 24, 48 and 72 hours | 24 hours is when the published study measured. 72 hours covers all three daily doses plus one more day |
| Peroxide readings at 15 minutes, 1, 4 and 24 hours | Closer together early, when it drops fastest. The half-life math needs at least 3 readings |

### Steps

1.  Set out the flasks in the random layout (P13).
2.  Fill each with 200 mL of P1 seawater and add the same measured volume of one mixed culture (P3).
3.  Take the 0 hour sensor reading (P4).
4.  Make the 0.1% working solution (P8) and dose each flask. Controls get the same volume of distilled water. Swirl each flask 5 times.
5.  Read peroxide (P9) in every dosed flask 15 minutes after dosing, then at 1, 4 and 24 hours.
6.  On days 1 and 2, in the 3-pulse flasks only: read the peroxide that's left. If it's 0.5 mg/L or less, add another 0.8 mg/L. If it's more, skip that dose and write down why.
7.  At 24 and 48 hours: sensor reading of every flask.
8.  At 72 hours: sensor reading of every flask, and start a regrowth tube (P7) from every flask.
9.  Read the regrowth tubes on days 0, 2, 4, 7 and 14 after they're set up.
10. Bleach and clean up (P15).

### Half-life test (same days)

1.  Fill 3 flasks with 200 mL of plain P1 seawater with no algae.
2.  Add 0.8 mg/L of peroxide to each.
3.  Read peroxide at 15 minutes, 1, 4 and 24 hours.
4.  The program fits a line through the readings and works out the half-life. It does the same with the readings from the dosed screen flasks, which shows how much faster peroxide disappears when algae and bacteria are in the water.

This matters for a specific reason. The device only gives the next dose if 0.5 mg/L or less is left after 24 hours. Going from 0.8 down to 0.5 in 24 hours needs a half-life of 35.4 hours or shorter. If peroxide lasts longer than that in our water, the daily doses would keep getting skipped, and I need to know that before the tank run. My sources put it somewhere between about 2 and 14 hours in coastal water.

### What it decides

  - S3 passes if the 3-pulse cut reaches 50% with the low end of the interval above zero, and the regrowth cut is at least 25%.
  - If the sensor cut passes but regrowth is under 25%, it's inconclusive, and I report it as "cells bleached or damaged, not killed."
  - If S3 passes, the tank dose is three pulses of 0.8 mg/L. If it doesn't, the tank dose is the lowest single dose under 2.8 mg/L that cut *Nannochloropsis* by at least 50%, which could only be 1.6 mg/L. If nothing qualifies, the tank run still goes ahead at 0.8 mg/L, and I report that.
  - It also tells me what to expect from the peroxide tanks. If the dinoflagellate mix is barely cut at 0.8 mg/L in the flasks, I expect the peroxide-only tanks to show a small effect, and I say so before the tank run starts.

\-

---

<!-- doc tab: 10. Dosing pump test -->

## 10. Testing the dosing pump

This happens before the tank run, and the run doesn't start until it passes.

1.  Run the pump for 30 seconds into a 10 mL graduated cylinder, 3 times. The rate is the average volume divided by 30 seconds.
2.  Seconds per dose = 3.2 mL ÷ rate. Save that number in the device.
3.  Do a dry test with no water. Check that the device runs the pump for the saved number of seconds and then stops.
4.  Dose one 4 L tank of plain seawater. The pump's thin tube drips the dose straight into the tank. Right after the dose, stir the tank ten slow times with a clean rod.
5.  Read peroxide where the dose went in and at the far corner at 1, 5 and 15 minutes.
6.  It passes if the far corner reads 0.8 mg/L (give or take 0.2) by 15 minutes, and the spot where the dose went in is under 5 mg/L at 5 minutes.

The point of steps 4 to 6 is to make sure the dose spreads through the whole tank and doesn't sit as a strong patch where it went in.

The stirring rule for the tank run (decided 2026-12-08): every peroxide tank gets ten slow stirs with a clean rod right after each dose. Every other tank, including the untreated ones, gets the same ten stirs at the same time of day, so stirring can't be the reason tanks differ. Rinse the rod with distilled water between tanks.

---

<!-- doc tab: 11. Tank run -->

## 11. The tank run

This is the main experiment. If the device starts treating before the bloom arrives, does the bloom stay smaller than if it waits, or if nothing is done? Does starting earlier help more? And which treatment does the most?

### Setup

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| Tanks | Algae | When treatment starts | Treatment |
| 1 | Dinoflagellate mix | Never | Untreated |
| 3 | Dinoflagellate mix | at-forecast arm: the day the forecast fires | One tank each: air and peroxide, air only, peroxide only |
| 3 | Dinoflagellate mix | 3-days-later arm: 3 days after the forecast fires | One tank each: air and peroxide, air only, peroxide only |
| 3 | Dinoflagellate mix | at-bloom arm: the day the tank crosses the bloom line | One tank each: air and peroxide, air only, peroxide only |
| 1 | *Nannochloropsis* | Never | Untreated |
| 1 | *Nannochloropsis* | The day the forecast fires | Peroxide |
| 1 | *Thalassiosira* | Never | Untreated |
| 1 | *Thalassiosira* | The day the forecast fires | Air |
| 14 |   |   | Total |

14 tanks plus 2 spare boxes. Each tank is a clear plastic storage box holding 4 L of P1 seawater, with its lid set on loosely. Every tank gets the same nutrients on the same days.

Another way to see the 9 treated dinoflagellate tanks:

|  |  |  |  |
| :-: | :-: | :-: | :-: |
|   | Air and peroxide | Air only | Peroxide only |
| At forecast | 1 tank | 1 tank | 1 tank |
| 3 days later | 1 tank | 1 tank | 1 tank |
| At bloom | 1 tank | 1 tank | 1 tank |

Reading down a column shows what starting earlier does for one treatment. Reading across a row shows which treatment did the most at one start time. The untreated dinoflagellate tank is the comparison for all nine.

If we get more boxes and space, the extras become untreated tanks, three at a time (one dinoflagellate mix, one *Nannochloropsis*, one *Thalassiosira*).

### Why these numbers

|  |  |
| :-: | :-: |
| Number or choice | Why |
| 14 tanks, one per group | The old plan had 36 tanks, which was more than the space, money and daily time allowed. Ms. Fernandez and I cut it to what we can run well. The cost is that each group is a single tank, so I look for a pattern across tanks and don't claim a pass or fail |
| 4 L per tank | Every setting is per liter, so the tank size is a practical choice, and 4 L is small and light enough for a home. Sampling for 45 days takes out about 15% of the water, and every sample is replaced with fresh seawater (see When samples are taken). A 0.8 mg/L dose is 3.2 mL. The pump test (section 10) checks that the pump can deliver that small a dose accurately. A full tank weighs about 10 lb, which is easy to move at home |
| No pilot tanks | The bloom line is fixed at 10 µg/L, so I don't need pilots to set it. The trial jar in P2 does the pilots' other job, which is checking that the nutrients cause a bloom |
| 10 µg/L bloom line | It's the line my forecast model was trained to predict, so the tanks test the model on its own terms |
| 45 days | 21 days of warm-up, 19 days of bloom, 5 days of cool-down |
| 21 days of warm-up | It lets the algae settle into steady, low growth before the nutrients go in, so each tank has a clear normal level. It also gives the model about two weeks of daily readings to work from |
| Air at 2.4 L/min per tank | 0.6 L/min per liter × 4 L, the same rate as the screen. 7 tanks can get air, so the most the pump has to give is about 17 L/min |
| Peroxide at 0.8 mg/L | 3.2 mL of the 0.1% solution per tank. At most one dose a day and at most 3 in an episode |
| 5 days of cool-down | To catch a bloom coming back after the treatment stops |

### How the device decides when to start

Once a day, the forecast model is run on each treated tank's readings (chlorophyll, oxygen, temperature, salinity). It gives a probability, p, that a bloom is about to start. The forecast "fires" for a tank the first day its p reaches 0.45. The 0.45 came from testing the model on years of real Narragansett Bay data. It's the level that gave the best balance of caught blooms against false alarms there.

The forecast firing is the start signal for all three arms. What differs is how long each arm waits after it.

|  |  |
| :-: | :-: |
| Arm | Treatment starts |
| At forecast | The day the forecast fires for that tank |
| 3 days later | 3 days after the forecast fires. If the tank crosses the bloom line before the 3 days are up, it starts that day |
| At bloom | The first day the tank's chlorophyll reads above 10 µg/L, whatever the forecast said |

The two treated store-bought tanks (*Nannochloropsis* with peroxide and *Thalassiosira* with air) start the day their forecast fires, the same as the at-forecast arm. The model gives a probability, not a number of days, so I can't know in advance how early it will fire. Afterwards I report the real lead time for every tank: how many days passed between its forecast firing and its chlorophyll crossing 10 µg/L.

There's a backup rule, kept from the old plan. The rule fires when a tank's reading has gone up 2 days in a row and is more than 2 times its warm-up mean. If the model still hasn't fired 2 days after the rule fired, the rule counts as the start signal for that tank. The log records which one it was. I keep the backup because a tank bloom is caused by nutrients I pour in, while a real bay bloom comes from weather, rivers and tides. The model learned from the bay, so it might not recognize a tank bloom. If the backup is what starts the at-forecast and 3-days-later tanks, the bloom has usually begun by then, and I report that as "the forecast gave no lead time." That's a real result about the model.

### What happens after the start

From the moment treatment starts, every treated tank follows the same rules. The arms differ only in when they start.

Air runs for 24 hours and then the device checks again. Peroxide is one dose and then a check 24 hours later. Before every peroxide dose I read how much is left. If it's over 0.5 mg/L, that dose is skipped.

To switch off, three things all have to be true:

1.  The forecast has dropped below 0.36. That's 0.8 × 0.45. The gap between the on level and the off level keeps the device from flickering on and off.
2.  The reading is below the bloom line.
3.  The reading isn't rising.

It also switches off if the episode reaches MAX_ON (192 hours of air, which is eight 24 hour rounds, or 3 doses of peroxide). If it hasn't worked by then, more of the same probably won't help.

The last off rule is the one I think of as "trim, don't wipe out." If a treated tank's reading falls below 80% of its warm-up mean for 2 days in a row, treatment stops. Diatoms at normal levels make oxygen and feed everything else, so the goal is to knock a bloom down to normal, not to clear the water of algae.

After switching off, the device keeps watching. If the forecast climbs back up, it starts a new episode. This matters most for the at-forecast arm. A treatment that starts a week early could run out before the bloom arrives, and restarting is what stops that from making "early" look worse than it is. Because of this, the early tanks will probably get more treatment in total. I report the hours of air and the number of doses for every tank, so anyone can see what the early start cost.

### The combined treatment

In these tanks the air and the peroxide run together. This was decided on Dec 6.

1.  When the tank's start comes, the air goes on and stays on for the whole episode.
2.  At the same time the tank gets its first peroxide dose.
3.  At 24 hours and again at 48 hours, if the off rules aren't met, it gets another dose. That's at most 3 doses.
4.  Before every dose I read how much peroxide is left. The dose only goes in if it's 0.5 mg/L or less.
5.  The same off rules apply as for the other tanks.

One cost of running them together: in these tanks the log can't show whether the air or the peroxide did the work. The air-only and peroxide-only tanks are what show that.

### Safety stops (any tank, any time)

|  |  |  |
| :-: | :-: | :-: |
| If | Then | Why that number |
| Oxygen below 4 mg/L | Peroxide off in that tank. Air stays on or comes on, since air adds oxygen | Low oxygen stresses fish and other animals. CT DEEP counts water below 3 mg/L as hypoxic in the Sound, and I stop a little above that |
| pH below 7.6 or above the pH limit | Treatment off | DEEP's typical pH for the western Sound runs from about 7.7 to 8.1. The upper limit is explained below |
| Peroxide left over above 2.8 mg/L | No more doses in this episode | The emergency ceiling from P8 |
| An aerated tank more than 2 °C warmer than the untreated tanks | Check the pump and air line | Heat from the pump could be what's affecting the algae, and then I couldn't say it was the bubbles |
| More than 5% of the water has evaporated | Top up with distilled water | Bubbling speeds up evaporation, which would raise the salinity above 27.5 |

About the upper pH limit. A big bloom raises the pH by itself, because growing algae pull CO2 out of the water. A fixed limit of 8.6 could end up stopping the treatment because of the bloom and not because of the treatment. The old plan set the limit from the pilot tanks. With no pilots, I use the untreated tank of the same algae: its highest pH so far plus 0.2. The limit can't go below 8.6 and it can't go above 9.0, because above 9 the pH itself starts to hurt algae and I couldn't tell that apart from the treatment.

The device doesn't know the peroxide results, since I measure those by hand. For that one I send the stop command myself. Every stop goes in the log, and the tank stays in its group for the analysis.

### Day by day

|  |  |
| :-: | :-: |
| Days | What happens |
| The week before day 0 | Finish the sensor calibration and the dosing pump test. Run the trial jar (P2) and fix the size of the bloom pulse. Dry run the device. Write the tank cultures, the dose, the pulse size and my predictions into the pre-registration before filling anything. |
| 0 | Fill all 14 tanks with P1 seawater. Add the same amount of algae to every tank that holds the same kind, from one mixed jar. Random layout. First sensor reading in every tank. |
| 0 to 21 | Warm-up. Readings every day, no extra nutrients. |
| 21 | Daily readings first. Then the bloom pulse goes into all 14 tanks. From here the device decides for the treated tanks. |
| 21 to 40 | Bloom phase. The device runs the treated tanks. Daily readings in every tank. |
| 40 | The last day a new treatment can start. |
| 40 to 45 | Cool-down. Readings continue, and no new treatments are started. |
| After 45 | Bleach everything and clean up (P15). |

One thing I still have to settle about the forecast: the device should be able to fire before day 21 only if the readings justify it, since the nutrients that cause the bloom go in on day 21. I expect the model to stay quiet during the warm-up. If it fires during the warm-up, that's a false alarm, and I log it and report it.

### The daily routine

1.  Sensor reading in every tank (P4) at the same time each day.
2.  pH, temperature and oxygen in every tank.
3.  Check the air lines and the dosing bottle, and look at the device log for alerts.
4.  In the peroxide tanks, read the leftover peroxide before any dose.
5.  Write everything in the notebook and the spreadsheet, including any time someone had to step in and any water I put back after sampling.
6.  Once a week, look at a drop from each dinoflagellate tank under the microscope for grazers and for changes in the mix.
7.  Once a week, check the strength of the peroxide in the dosing bottle with the kit and refill it if needed. That's the one maintenance job I allow, and it gets logged.
8.  Once a week, and on the days a treatment starts or ends, photograph each tank from the side and from above, to record the water color and anything settled on the bottom.

I haven't timed this yet. My guess is about an hour a day for 14 tanks, and more on sampling days, and it includes weekends and winter break. I'll time it properly during the first week and tell you.

### When samples are taken

|  |  |  |
| :-: | :-: | :-: |
| Tanks | Sample | When |
| Treated tanks (11) | Chromatography sample (P18) | The day the tank's first episode starts, before the treatment goes on, and the day that episode ends |
| Treated tanks (11) | Regrowth tube (P7) | The day the tank's first episode ends |
| Untreated tanks (3) | Chromatography sample (P18) | The day the first treated tank of the same algae starts, and the day the last one finishes its first episode |
| Untreated tanks (3) | Regrowth tube (P7) | Every day a treated tank of the same algae gets one, so each treated tube has an untreated tube from the same day to compare with |
| Dinoflagellate tanks (10) | A look under the microscope (P6) | Once a week |

That comes to 28 chromatography samples and about 22 regrowth tubes for the tank run, plus the check tubes for each batch.

The water from each chromatography sample is filtered and poured back into its tank (P18), so no tank loses water.

Added Dec 9: any other water that comes out of a tank and isn't poured back (a regrowth sample, a peroxide kit test, a drop for the microscope) is replaced the same day with the same volume of fresh seawater at salinity 27.5. The rule is the same for every tank, including the untreated ones. Each top-up goes in the log with the tank and the mL, and I report the total for each tank. Evaporation is different and is still topped up with distilled water, because evaporation leaves the salt behind and a sample takes its salt with it. Each top-up thins the algae a tiny bit (10 mL into 4 L is a quarter of one percent), which is one reason it's logged. [Not decided: whether the top-up water carries the warm-up nutrients like the P1 batches, or is plain salt water.]

### What I report, and how I read it

With one tank per group there's no pass or fail. For every tank I report:

  - the highest chlorophyll it reached after day 21, in µg/L;
  - how many days it spent above the bloom line;
  - the day it first crossed the bloom line, if it did;
  - the lead time between its forecast firing and that crossing;
  - how many hours of air and doses of peroxide it got;
  - its regrowth result;
  - its lowest reading against its warm-up mean, and its oxygen, to check it was trimmed and not wiped out.

Then I line the tanks up.

|  |  |  |
| :-: | :-: | :-: |
| Question | What I compare | What would support my idea |
| Does starting earlier help? | For each treatment: the untreated tank, then the at-bloom, 3-days-later and at-forecast tanks | The peaks go down in that order, in all three treatments or at least two of them |
| Does treating at all help? | The 9 treated dinoflagellate tanks against the untreated one | All or nearly all of the treated tanks peak lower and spend fewer days above the line |
| Which treatment does the most? | Across each row: air and peroxide, air only, peroxide only | The same treatment comes out lowest at all three start times |
| Does the forecast give a warning? | The lead time in each treated tank | The forecast fires before the tank crosses the line, without the backup rule having to step in |
| Does peroxide cut *Nannochloropsis*? Does air leave *Thalassiosira* alone? | Each treated tank against the untreated tank of the same algae | The peroxide tank peaks lower than its untreated tank. The air tank looks about the same as its untreated tank |
| Was it trimmed, not wiped out? | Each treated tank's lowest reading against its warm-up mean, and its daytime oxygen | No treated tank drops below 80% of its warm-up mean |

What I can and can't say from this:

  - A pattern across several tanks is real evidence. If the untreated, at-bloom, 3-days-later and at-forecast tanks line up in order for all three treatments, that's nine tanks agreeing.
  - One tank by itself is not. If a single tank is out of line, I can't tell whether it was the treatment or just that tank, and I say that.
  - The two store-bought algae each get only one treatment. So I can say what peroxide did to *Nannochloropsis* and what air did to *Thalassiosira*, but not which treatment is better for each. The flask screens answer that, because every culture gets both treatments there.
  - In the write-up, tank results are worded as "in this run," not as proof.
  - Nothing here tests what happens when the device treats water that wasn't going to bloom, and nothing tests safety for animals. I make no claim about either.

If the sensor shows a drop but the regrowth test doesn't back it up, I report both numbers and call it "cells bleached or damaged, not killed."

### Predictions, written before the run

These get filled in after the screens and before day 0, and they can't change after that.

  - What the dinoflagellate mix is made of when it goes into the tanks: which of the three kinds, and roughly how much of each.
- Whether I expect air alone to change anything. The mix is dinoflagellates, so my starting guess is yes, and the aeration screen decides.
  - Whether I expect peroxide to cut the mix at 0.8 mg/L, going by the peroxide screen.
  - The order I expect: untreated highest, then at-bloom, then 3-days-later, with at-forecast lowest.

---

<!-- doc tab: 12. People and access -->

## 12. Supervision, access and who does what

Updated Dec 9: there's a really good chance the school lab won't be available, so home is the likely place, and I'm still trying for school. In either place an adult supervisor has to be there whenever peroxide, bleach or acetone is used. On the fair forms that person is called the Designated Supervisor. At home it would be a parent, if the fair allows it. At school, I'm hoping that can be you, and I'd like to talk about what that would involve.

My mom may be able to come into school to supervise on days when no teacher is in, like weekends and winter break. I still have to ask the science fair whether a parent is allowed to be the Designated Supervisor and whether she'd need to be on the forms. I'd like to set up a meeting with you, my mom and me to work this out.

I do the daily readings, and Olivia shares them when she can. Whoever isn't reading the regrowth tubes holds the code key. Ms. Fernandez, my adult sponsor, reviews the plan and any changes to it.

Things to settle about the room at school: which room and benches, whether the heat goes off at night or over break, a "live experiment, do not touch" sign or a lock, a sink nearby, GFCI outlets, and whether the device can use the school Wi-Fi or should run on a hotspot.

Added Dec 9, what a home workspace needs. It's the school list turned into home terms, plus what only a home needs.

  - An adult supervisor, a parent, who is there whenever peroxide, bleach or acetone is used.
  - A sturdy table or shelf that can hold about 125 lb of water, in a spot away from the kitchen and from anywhere food is kept or eaten.
  - A spill tray under the tanks, so a leak stays off the floor and away from the outlets.
  - GFCI outlets (the kind that cut the power if water gets in), or portable GFCI adapters on normal outlets.
  - A sink nearby.
  - The grow lights on an outlet timer, 16 hours on and 8 hours off.
  - A room that stays at a steady temperature day and night, with the temperature written down every day.
  - A do-not-touch sign, and a door that closes if there is one.
  - Home Wi-Fi for the device, or a hotspot.

Which room and which adult aren't arranged yet.

---

<!-- doc tab: 13. School or home -->

## 13. Scaling it: school or home

Updated Dec 9. There's a really good chance the school lab won't be available, so home is the likely place, and I'm still trying for school. So there's one procedure that works in either place, with 4 L tanks in place of 6 L. The tank size won't change if the school lab comes through. The table shows what changed on Dec 9. The paragraphs under it say what still has to happen first and what would be different at school.

|  |  |  |
| :-: | :-: | :-: |
|   | Before Dec 9 (6 L, at school) | Now (4 L, at home or at school) |
| Water per tank | 6 L | 4 L |
| Number of tanks | 14 plus 2 spares | The same |
| Space | About 12 sq ft of bench | About the same, or sturdy shelves if each shelf gets the same light |
| Total weight of water | About 185 lb | About 125 lb |
| Seawater to mix | About 130 L | About 100 L |
| Air per aerated tank | 3.6 L/min | 2.4 L/min (7 tanks is about 17 L/min) |
| Peroxide dose per tank, in mL of the 0.1% solution | 4.8 | 3.2 |
| Warm-up nutrients per tank, in mL (diluted f/2, phosphate, silicate stock) | 0.6, 0.65, 0.19 | 0.4, 0.43, 0.13 |
| Bloom pulse per tank, in mL (nitrate, phosphate, silicate stock) | 0.61, 0.61, 2.99 | 0.41, 0.40, 1.99 |
| Water lost to sampling over 45 days | About 10% | About 15%, and every sample is now replaced with the same volume of fresh seawater (section 11) |
| Sensor calibration | At school | Wherever I can borrow a spectrophotometer that reads 630 to 750 nm (not found yet). At home only if Mrs. Brown confirms the forms allow acetone there, which isn't cleared yet. If not, the acetone steps take an afternoon in a lab (P5) |
| Microscope checks | School microscope | The school microscope, either at school or at home on loan. The loan isn't arranged yet |
| Supervision | Designated Supervisor at school | At home, a parent there for peroxide, bleach and acetone, if the fair allows it. At school, the Designated Supervisor |
| Collected algae (fallback only) | If the fair allows it | Probably not allowed at home. If the fair treats collected algae as a higher biosafety level, they have to stay at school |

Everything in the plan is set per liter (air per liter, mg per liter, nutrients per liter), which is why it scales by simple multiplication. The 4 L numbers are the 6 L numbers times two thirds. I worked each one out again from its per-liter value, which is why the phosphate in the bloom pulse is 0.40 mL and not 0.41. No pass or fail rule depends on the size of a tank, because the doses, the bloom line and the limits are all per liter or in percent.

Two things have to happen before anything starts. The first is a dated amendment that changes the tank size to 4 L and adds the water replacement. It's written as draft amendment 6 and still needs Ms. Fernandez's review. The second is Mrs. Brown's written answer on the new location and on acetone at home. A change of location needs her answer, and so does a hazardous chemical at home. Nothing is collected before she answers, and no acetone comes home.

If the school lab comes through, the tanks stay at 4 L and every number in this document stays the same. What changes is where things happen. The acetone steps go back to the fume hood. The borrowed equipment stays in its own room. Used acetone goes straight into the school's chemical waste. The supervisor is a teacher. And I need to get in every day, including weekends and winter break (section 12).

---

<!-- doc tab: 14. Timeline -->

## 14. Timeline

These dates assume the SRC approval comes soon and the dinoflagellate mix grows fast enough. If not, everything slides, and the tank start can't go later than about Dec 28. Updated Dec 9: the calibration dates also wait on borrowing a spectrophotometer and on Mrs. Brown's answer about acetone.

|  |  |
| :-: | :-: |
| Dates | What |
| Now | Get the exact species in the dinoflagellate mix from Carolina, put them on the forms, then order 3 bottles. Confirm the place (home or school), access and supervisor. Ask Mrs. Brown in writing about the change of location and about acetone at home. Look for a spectrophotometer to borrow. Order supplies. The *Thalassiosira* culture is expected this week. |
| When the mix arrives | Start growing it up (P3). My estimate is 2 to 3 weeks before there's enough for the screens and the tanks. |
| If I can | The fallbacks, to compare with the mix: collected water if Mrs. Brown says yes (P17), or a saltwater culture from David. |
| After SRC approval | Start growing the experiment cultures. |
| By about Dec 13 | Sensor calibration on *Nannochloropsis*. Dosing pump test. |
| Dec 14 to 18 | Aeration screen, then the peroxide screen and half-life test. Sensor calibration on the dinoflagellate mix. Trial jar for the bloom pulse. |
| Dec 19 to 20 | Write the predictions, the dose and the pulse size into the pre-registration. Fill the tanks. Final device check. |
| Dec 21 | Tank day 0. |
| Jan 11 | Day 21. Nutrients go in and the device starts deciding. |
| Jan 30 to Feb 4 | Cool-down, then cleanup. |
| Feb 4 to 12 | Analysis and writing. |
| Feb 15 | CSEF project deadline. |

If the start slips past about Dec 24, my fallback is a 14 day warm-up in place of 21, written down as an amendment before the first flask.

The dinoflagellate mix is the tight spot. If it's ordered around Dec 7 or 8, it arrives around Dec 9 or 10 and then needs about 2 to 3 weeks of growing. That pushes the screens and day 0 later than the dates in the table, close to the Dec 28 limit. I'll redo the dates once the bottles are here and I can see how fast they grow.

The device also needs work before day 0. Right now its code keeps track of one tank and knows nothing about the three arms. It has to keep a separate record for each of the 11 treated tanks, with that tank's arm and treatment, and the dosing code still has to be moved onto the new board.

---

<!-- doc tab: 15. Not decided yet -->

## 15. Not decided yet

1.  The exact species in the dinoflagellate mix, and whether any of them make toxins. I'm asking Carolina by email and by phone. Nothing is ordered until I know and they're on the forms.
2.  How many mL are in a bottle, whether Carolina ships to a home or only to a school, and whether the mix grows in my f/2.
3.  Whether the dinoflagellates grow fast enough to cross the bloom line in the 19 day bloom phase. They grow slower than my other two algae. The trial jar decides.
4.  The light level. Carolina lists low light (50 to 100 foot-candles, about what ceiling lights give) for its *Prorocentrum*. All the tanks share the same lights, so if the mix needs dimmer light, the whole run gets it.
5.  The fallbacks. Whether the fair allows collected algae (waiting on Mrs. Brown, and nothing is collected before she answers), where and when to collect, and whether David has a saltwater culture.
6.  Whether to add the single *Prorocentrum* culture for the flask screens.
7.  Writing up the Dec 6 changes as a dated amendment. Ms. Fernandez and I worked through them together. The main culture is the dinoflagellate mix. The second arm waits 3 days after the forecast fires. The two treated store-bought tanks start the day the forecast fires. The backup rule stays. Air runs in 24 hour rounds. The combined tanks get air the whole time with one peroxide dose a day. The live-cell counts are replaced by the sensor plus the regrowth test. The regrowth tubes use 5 mL in 45 mL. Everything runs at room temperature. The upper pH limit is the untreated tank's highest pH plus 0.2, kept between 8.6 and 9.0. They're in the sections above, and the amendment gets its date once the rest of this list is filled in.
8.  Paper chromatography details: the size of Ms. Dodita's Buchner funnel so that the filters fit it, the sample volume (my estimate is about 250 mL, and the trial jar decides), and how much acetone per sample. 28 samples is several afternoons of work, so I want the smallest sample that still gives a band I can see.
9.  The size of the bloom pulse. The trial jar decides whether it's multiplied by a fixed factor.
10. How much algae each tank starts with. It has to be well below 10 µg/L on day 0 and through the warm-up, and still high enough for the sensor to read. I'll set it after calibration day and write it down before day 0.
11. Whether the screens need more changes now that the third culture is a mix. The main one is the size hypothesis (H5), which needs the sizes measured first. I also don't know yet how the dinoflagellates respond to my peroxide dose, and the peroxide screen is what tells me.
12. The heat-killed sample. I need to set the temperature and time for heating it, and check that it doesn't grow in the regrowth test.
13. The peroxide kit's lowest reading. The half-life math ignores readings at or below the kit's lowest step. I've used 0.1 mg/L as a placeholder until I've checked the school's kit. I also need to count how many tests it has left.
14. The salinity check. Refractometer if we can get one, by weight if not.
15. Home or school (section 13). As of Dec 9 home is the likely place, and I'm still trying for school. Still open: Mrs. Brown's written answer on the new location and on acetone at home, whether a parent can supervise, which room at home, and which of the school's equipment can come home on loan.
16. Forms. The research plan on file has to match this one: the real location (home is likely, school is still being tried), the new algae (including the three dinoflagellates by species), 14 tanks, and no brine shrimp. I'll ask the fair's registration chair how to update it.
17. Funding. The CSEF mini-grant isn't running this year, so the *Thalassiosira* culture and the supplies the school doesn't have still have to be paid for.
18. The warm-up nitrate and the trace metals. My f/2 has the nitrate, trace metals and vitamins in one bottle (the seller confirmed it on Dec 7), so I can't add the metals and vitamins at the normal dose without adding far too much nitrate. The plan for now is f/2 at one thousandth strength in place of the warm-up nitrate. That leaves the vitamins low, and dinoflagellates often need vitamin B12. If the algae grow poorly in the screens, I raise the dose and count the extra nitrate. Ms. Fernandez still has to check this.
19. How the treatments get switched on. The first plan was for the device to switch every treated tank through relays. The proposal now: the device still makes every decision, and it switches one air tank and the peroxide pump by itself. For the other air tanks I open or close a valve by hand when the device says to. I use the same pump for every peroxide tank and move its tube from tank to tank, so every dose goes in the same way. I am at the tanks for every reading anyway, so this adds no delay, and I log each action with the time and the tank. It means I can't say the device ran all the tanks alone. Ms. Fernandez still has to check this.
20. The main tank culture. Carolina's own growing guide says not to grow its mixes, because one or two kinds take over. The idea now (Dec 7) is to put all three of my algae together in every tank: one dinoflagellate culture, *Nannochloropsis* and *Thalassiosira*. Ms. Fernandez said this would be close to natural conditions. She also said to grow each algae as its own batch and to start new batches a few days apart, so there is always a healthy replacement. Still open: which dinoflagellate (I'm calling Carolina about species and toxins before ordering), how much of each algae goes in, and a trial jar of the three together to see how fast it blooms and which one takes over. This isn't final. Until it is, the sections above still describe the Carolina mix.
21. How the 14 tanks are split. If every tank holds the same culture, the 4 tanks set aside for other algae are free. One choice is to keep the grid of three start times by three treatments, with one tank each. The other is fewer groups with repeats: 4 untreated tanks, then air and peroxide each started at the forecast and at the bloom, 2 tanks each, and 2 spare. Repeats would let me tell a real difference from one odd tank, but they drop the 3-days-later arm and the combined treatment. Ms. Fernandez also suggested making two tanks freshwater, to see if the device works there too. That needs a freshwater algae, its own nutrients and its own sensor calibration. None of this is decided.
22. Whether the bloom pulse is big enough, and how long a bloom takes. A rough check on Dec 7: the pulse adds about 7 µM of nitrogen, which by a general rule supports about 7 to 14 µg/L of chlorophyll. That may only just reach the 10 µg/L bloom line. Published growth rates also suggest *Nannochloropsis* grows slowly in dim light without added CO2, so a tank may take about 5 to 10 days to bloom. Both are estimates from other people's data, not from my algae. The trial jar measures both.
23. The spectrophotometer for the calibration (added Dec 9). The school colorimeter stops at 635 nm. I need to borrow one that reads 630 to 750 nm and takes glass cuvettes. I haven't found one. Whether the school has a PASCO spectrometer isn't known.
24. Acetone at home (added Dec 9). The calibration and the chromatography both use acetone. I have a space at home where I can control it, but it isn't cleared until Mrs. Brown confirms the forms allow it. Also open: where the capped extract tubes would be kept cold at home, how used acetone gets from home to the school's chemical waste, and whether the chromatography moves to a lab or is left out if acetone isn't cleared.
25. The top-up water for samples (added Dec 9). Whether the seawater that replaces a sample carries the warm-up nutrients or is plain salt water at 27.5. Also how much water each kind of sample takes, mainly one peroxide kit test.
26. Whether 4 L is deep enough (added Dec 9). The water is shallower than it was at 6 L. I have to check that the sensing head and the air stone sit fully under water at 4 L in the boxes I buy, and pick a narrower box if they don't.
27. Amendment 6 (added Dec 9). The change to 4 L tanks, the likely move home and the water replacement are written as a draft amendment. It isn't in force until Ms. Fernandez reviews it and Mrs. Brown answers.

---

<!-- doc tab: 16. Whole procedure -->

# The whole procedure, start to finish

This tab is everything in the order I actually do it, from the first email to the last bucket of bleach. The other tabs explain why each number was chosen. This one is only what to do. If I followed nothing but this tab, the experiment should still get done.

Where something isn't decided yet, the step says so in brackets. Those are listed in the "15. Not decided yet" tab. Nothing in a bracket is final.

The stages are:

1.  Before anything is alive in the lab: approvals, room, supplies
2.  Make the stock solutions and the seawater
3.  Grow the algae
4.  The fallback: collect and prepare algae from the Sound
5.  Calibrate the sensor
6.  Test the dosing pump
7.  Aeration screen (4 days)
8.  Peroxide screen and half-life test (3 days, plus 7 days of regrowth tubes)
9.  Trial jar for the bloom pulse
10. Lock everything in before the tanks start
11. Tank day 0: set up the 14 tanks
12. Days 1 to 20: warm-up
13. Day 21: nutrients go in
14. Days 21 to 40: the bloom phase, with the device in charge
15. Days 40 to 45: cool-down
16. Cleanup
17. Working out the results

Rules that apply the whole time:

  - Goggles and nitrile gloves for anything that touches cultures, collected water or chemicals.
  - The supervisor is in the room whenever peroxide, bleach or acetone is being used.
  - Everything gets written in the bound notebook in pen the same day, and typed into the spreadsheet the same day. Mistakes get written down too.
  - Every flask, tube and tank is labeled with its code, its algae and its treatment, and sits in a random spot on the bench.
  - Nothing alive goes down the drain without 30 minutes in bleach first, and nothing from the dinoflagellate mix ever goes back outside.

## Stage 1. Before anything is alive in the lab

### Approvals

1.  Get the exact species in the dinoflagellate mix from Carolina, and whether any make toxins (800-334-5551, ask for Living Technical Support). Put them on the forms before ordering.
2.  Only for the fallback: email Mrs. Brown and ask, in writing, whether I can collect water from a local waterway and grow the algae in it under this project. Collect nothing until her written answer arrives.
3.  Wait for the Scientific Review Committee (SRC) to approve the project. Start no experiment until they do. Keeping the *Nannochloropsis* stock alive at home is allowed. Measuring anything on it for the experiment is not. Running the experiment at home is a change of location. Ask Mrs. Brown in writing about that and about using acetone at home. Start nothing at home, and bring no acetone home, until she answers.
4.  Ask the fair's registration chair how to update the research plan on file so it matches this one: the real location (home is likely, school is still being tried), the new algae, 14 tanks, no brine shrimp.
5.  Get Form 3 (risk assessment) and the other forms signed. Check that every chemical in this tab is on Form 3.
6.  Agree on a Designated Supervisor, who is there whenever peroxide, bleach or acetone is used. At home that would be a parent, if the fair allows it.
7.  Ask the fair whether my mom can supervise at home, or at school on weekends and over winter break, and whether she has to be on the forms.

### The room

1.  Confirm the place, home or school, and which room and benches. At home, pick a spot away from the kitchen and from food, on a table or shelf that can hold about 125 lb of water, and put a spill tray under the tanks. I need about 12 square feet of bench for the tanks, plus a bench for flasks and a spot for the microscope.
2.  Check there is a sink nearby and that the outlets are GFCI. If they aren't, use the portable GFCI adapters.
3.  At school, ask whether the heat goes off at night or over break. At home, pick a room that stays at a steady temperature. Everything runs at normal room temperature, and I write down what it was every day.
4.  Find out whether the device can use the school Wi-Fi. If not, plan on a phone hotspot.
5.  Get a "live experiment, do not touch" sign up, or a lock.
6.  At school, confirm I can get in every single day from the first screen to tank day 45, including weekends and winter break. If I can't, the work happens at home. Settle that, using the "13. School or home" tab before anything starts.

### Supplies

1.  Borrow from the school (if the work is at home, each item comes home on loan or is replaced, and no loan is arranged yet): 27 one-liter flasks of the same type, 42 flasks of 250 mL of the same type, about 45 tubes of 50 mL, a microscope, micropipettes (10 to 100 µL and 100 to 1000 µL) with tips, graduated cylinders (10, 100 and 1000 mL), a 100 mL volumetric flask, a balance that reads to 0.01 g, a hot plate or water bath, the Buchner funnel and vacuum setup in Ms. Dodita's room, glass cuvettes, acetone (which only comes home if Mrs. Brown's answer allows it), bleach, gloves, goggles, transfer pipettes, and the peroxide test kit and strips. The spectrophotometer isn't on this list any more. The school colorimeter stops at 635 nm, so one that reads 630 to 750 nm has to be borrowed from somewhere else, and I haven't found one yet.
2.  Check the school's peroxide kit. Write down the range it reads and count how many tests are left. Do the same for the strips.
3.  Buy what's still marked "Not bought" in the supply sheet: 16 clear storage boxes of the same model, sea salt, distilled water, grow lights and timers, the air pump with tubing, 6 gang valves, 26 air stones and check valves, the two dosing pumps, the dosing parts, 3% hydrogen peroxide, chromatography paper, sodium nitrate and sodium phosphate, 2 buckets with lids, and 3 bottles of the dinoflagellate mix once the species are on the forms. The nylon mesh strainers are only needed for the fallback. For home, add a spill tray and portable GFCI adapters.
4.  Line up an oxygen meter. Ask CT DEEP first, then the school, then a rental.
5.  Ask Ms. Fernandez for a few glass fiber filters before buying a whole box.
6.  Wash every flask, tube and box with hot water, rinse three times with tap water and once with distilled water, and let them air dry upside down. No soap residue, because soap kills algae.
7.  Mark each storage box with a line at 4 L. To find the line, pour in 4 L of water measured with the 1000 mL cylinder, mark the level with tape and a permanent marker, and empty it.

### Lights and power

1.  Hang or stand the grow lights so every tank spot gets the same light. Do the same over the flask bench.
2.  Set the outlet timers to 16 hours on and 8 hours off. Use the same on and off times for every light in the room.
3.  Run cords and air lines where nobody trips on them. Nothing electrical sits below a tank or where a leak could drip on it.

## Stage 2. Stock solutions and seawater

### Nutrient stocks (made once)

1.  Put on gloves and goggles, and a lab coat or an old long-sleeve shirt. Read the safety data sheet for each chemical before opening it.
2.  Nitrate stock: weigh 0.59 g of sodium nitrate, dissolve it in distilled water, and bring the volume to 100 mL.
3.  Phosphate stock: weigh 0.138 g of sodium phosphate monobasic monohydrate, dissolve it, and bring the volume to 100 mL.
4.  Silicate stock: weigh 2.02 g of sodium metasilicate nonahydrate, dissolve it, and bring the volume to 100 mL. This one goes in a plastic bottle, never glass.
5.  Label each bottle with the name, the date and the recipe. Keep all four in the fridge (at home, inside a closed box marked as not food). The fourth is the diluted f/2: 1 mL of f/2 in 99 mL of distilled water.

### Seawater (made 20 liters at a time, about 100 liters in all)

1.  Pour 20 L of distilled water into a clean bucket. Write down the volume.
2.  Stir in sea salt a little at a time. It takes about 29 g per liter, so about 580 g for 20 L, but the salinity check decides, not the scale.
3.  Wait 10 minutes for it to dissolve.
4.  Check the salinity. With a refractometer: one drop, read the scale. Without one: weigh the dry 100 mL volumetric flask, weigh it filled to the line with distilled water, weigh it filled to the line with the seawater at the same temperature, subtract the empty flask from both, and divide seawater by distilled water. Do it three times and average. The target ratio is about 1.021 [I still have to confirm this number against a published table].
5.  Add salt if it's low or distilled water if it's high. Wait and check again. Stop when it reads 27.5.
6.  Add the warm-up nutrients for 20 L: 2.0 mL of diluted f/2, 2.17 mL of phosphate stock and 0.63 mL of silicate stock.
7.  The diluted f/2 is the warm-up nitrate, and it also brings a small amount of trace metals and vitamins. Nothing else from the f/2 bottle goes in. [Ms. Fernandez still has to check this.]
8.  Stir, put the lid on, and label the bucket with the date, the salinity and "warm-up."
9.  Check the salinity again right before the water is used.

## Stage 3. Grow the algae

1.  Each kind of algae gets its own labeled jar of f/2 medium at salinity 27.5, under the culture light.
2.  When the *Thalassiosira* arrives, open it the same day. Look at a drop under the microscope, write down what I see. Start one main jar and two backup jars.
3.  When the dinoflagellate mix arrives, open it the same day. Look at a drop under the microscope and write down which of the three kinds I see. Move it into f/2 made without the silicate, about one part culture to four parts new medium, and step it up the same way each time it gets dense. Swirl it very gently. Keep one bottle's worth going as a backup the whole time.
3.  Keep one main jar and two backup jars of every kind going at all times.
4.  Swirl each jar gently once a day. Leave the caps loose.
5.  Once a week, look at a drop from every jar under the microscope. For the store-bought algae there should be one kind of cell and no swimming animals. Write down anything else.
6.  When a jar gets dense, move part of it into fresh medium so it keeps growing.
7.  At least one transfer before any experiment, move the cultures into the room and temperature where the experiment will run.
8.  For the last transfer before any experiment, use f/20 (f/2 at one tenth strength) so the culture doesn't carry extra nutrients into the flasks or tanks.

## Stage 4. The fallback: collect and prepare algae from the Sound

This is a fallback, and it's only done after Mrs. Brown says yes in writing. If I get it, I compare it with the dinoflagellate mix in a few flasks. A saltwater culture from David is the other fallback, and it's treated like the store-bought ones in Stage 3.

1.  Pick the place and the day [not decided yet]. Go with an adult.
2.  Bring a clean bucket with a lid, a rope or a long-handled dipper, gloves, a thermometer and the notebook.
3.  Collect about 10 L of surface water from the shore or a dock. No wading and no boat.
4.  Write down the place, date, time, water temperature, weather and what the water looks like.
5.  Bring it straight back and work on it the same day. Wash hands.
6.  Measure the salinity of the collected water and write it down.
7.  Pour the water through the coarse strainer (about 150 to 200 µm) into a second clean bucket.
8.  Look at a drop under the microscope. Write down which kinds of algae I see, roughly how big they are, and whether any animals are still in it. Take phone photos through the eyepiece.
9.  If the algae are small single cells, pour the water through the fine strainer too (about 50 to 80 µm). If they are big cells or long chains, skip this, because the fine strainer would take them out.
10. Mix 1 L of the strained water with 1 L of f/2 medium at salinity 27.5 in a clean jar. Make two backup jars the same way.
11. Put the jars under the culture light and treat them like the other cultures in Stage 3.
12. Bleach the leftover collected water, the bucket and the strainers (1 part bleach to 10 parts water, 30 minutes), then pour it out and rinse.
13. Look at the culture under the microscope every few days and write down what's in it. The mix will change. What matters is what it is when it goes into the flasks and tanks.
14. Write my predictions for the collected mix in the pre-registration now, after seeing it and before treating anything: whether I expect bubbling to slow it down, and where I expect it to fall in the peroxide size order.

## Stage 5. Calibrate the sensor

Done twice: once on *Nannochloropsis* and once on the dinoflagellate mix. Also on *Thalassiosira* if there's time. It needs a borrowed spectrophotometer that reads 630 to 750 nm (not found yet) and glass cuvettes. The acetone steps happen in a fume hood, or at home only if Mrs. Brown has confirmed the forms allow it. That isn't cleared yet. If it isn't cleared, those steps take an afternoon in a lab. It has to be finished before tank day 0, because the device needs it to know when a tank passes 10 µg/L.

1.  Grow the culture until it is clearly green. A dense culture matters here, because a faint extract reads too low on the spectrophotometer to trust.
2.  Set the sensor's gain and write it down. It stays at this setting for every experiment after this.
3.  Make six samples in clean seawater: 100% culture, 50%, 25%, 12.5%, 6%, and 0% (plain seawater, the blank).
4.  Let the samples sit in the dark for 15 minutes.
5.  Read each sample 3 times with the sensor. Write down all three readings and the average.
6.  Subtract the blank's average from each of the others.
7.  Filter exactly 50 mL of the 100% sample through a glass fiber filter. Do the same with the 50% sample. Write down the volume filtered.
8.  Move to the fume hood or the cleared acetone spot (P5), with the supervisor there and no flames. Fold each filter into a tube with 5 mL of 90% acetone. Cap it and wrap it in foil.
9.  Leave the tubes in the fridge for 24 hours.
11. The next day, let the filter bits settle and pour the clear liquid into a glass cuvette. Never a plastic one.
12. Blank the spectrophotometer with plain 90% acetone.
13. Read the absorbance at 750, 664, 647 and 630 nm. Write down all four.
14. Subtract the 750 number from each of the other three.
15. Work out chlorophyll in the extract: 11.85 × A664 - 1.54 × A647 - 0.08 × A630. That's micrograms per mL of extract.
16. Multiply by 5 (the mL of acetone) and divide by 0.05 (the liters filtered). That's micrograms of chlorophyll per liter of the sample.
17. Each weaker sample is the 100% value times its dilution (0.25 for the 25% sample, and so on).
18. Plot chlorophyll (µg/L) against the sensor reading for all the samples and fit a straight line. Write down the slope. That slope is what turns a reading into µg/L for this kind of algae.
19. Put the used acetone in the school's chemical waste container. If the work is at home, it waits in a capped, labeled jar until it can go there. How it gets there isn't arranged yet.
20. Enter the slope for each kind of algae into the device.

## Stage 6. Test the dosing pump

The tank run doesn't start until this passes.

1.  Make fresh 0.1% peroxide: 1 mL of 3% peroxide plus 29 mL of distilled water. Label it with the date.
2.  Run the pump for exactly 30 seconds into a 10 mL graduated cylinder. Write down the volume. Do it 3 times.
3.  Average the three volumes and divide by 30. That's the rate in mL per second.
4.  Divide 3.2 by the rate. That's how many seconds the pump runs for one dose. Save it in the device.
5.  Do a dry test with no water in the lines. Check that the device runs the pump for the saved number of seconds and then stops.
6.  Fill one box to the 4 L line with plain seawater.
7.  Have the device give it one dose. The pump's thin tube drips the dose straight into the box.
8.  Right after the dose, stir the box ten slow times with a clean rod.
9.  Read the peroxide where the dose went in and at the far corner of the box at 1, 5 and 15 minutes.
10. It passes if the far corner reads between 0.6 and 1.0 mg/L by 15 minutes and the spot where the dose went in reads under 5 mg/L at 5 minutes. If it fails, change the stirring and repeat.
11. Empty and rinse the box.

## Stage 7. Aeration screen (4 days, 27 flasks)

### The day before

1.  Have the analysis program make the flask codes and the random bench layout. The seed is the setup date. Write the seed in the notebook.
2.  Label 27 one-liter flasks with the code, the algae and the treatment.
3.  Set up the air pump, gang valves and 18 air lines, each with its own valve, check valve and air stone.
4.  Calibrate the pH meter with the pH 7 and pH 10 buffers.

### Hour 0

1.  Set the flasks out in the random layout.
2.  Pour 500 mL of seawater into each flask.
3.  Read each of the three cultures with the sensor.
4.  Work out how much culture each flask needs so every flask of the same algae starts with the same amount of algae. Add it from one well-mixed jar. Nine flasks get *Nannochloropsis*, nine get *Thalassiosira*, nine get the dinoflagellate mix.
5.  Take a sensor reading from every flask: 10 slow swirls, a sample in the dark for 15 minutes, 3 readings, average, subtract the blank.
6.  Read pH and temperature in every flask.
7.  Put an air stone at the bottom of each "gentle" and "high" flask. The 9 "still" flasks get nothing.
8.  Set the airflow. For the high flasks: fill a 100 mL cylinder with water, hold it upside down in a tub of water, put the air line under it, and time how long the air takes to push out 100 mL. Adjust the valve until that takes 20 seconds, which is 300 mL per minute. For the gentle flasks: close the valve down to a few bubbles a second.
9.  Write down the start time.

### How to look under the microscope (no counting)

1.  Put a drop of the culture, flask or tank water on a plain slide with a cover slip.
2.  Store-bought algae: check for one kind of cell and no swimming animals.
3.  Dinoflagellate mix: write down the two or three most common kinds, roughly how big they are, and any animals.
4.  Note whether the cells look whole or broken.
5.  Take a phone photo through the eyepiece.

### Hours 0 to 48

1.  Leave the air running without stopping.
2.  Once a day, at the same time: sensor reading, pH and temperature in every flask.
3.  Once a day: check the airflow on every high line with the cylinder. If a line is more than 25% off, fix it and write it down.

### Hour 48

1.  Look at one flask from each group under the microscope and note whether the cells look whole or broken.
2.  Take the sensor reading, pH and temperature.
3.  Turn the air off and take the air stones out.
4.  At dawn the next morning, read oxygen in the high and still flasks.

### Hours 48 to 96

1.  Keep taking the daily sensor reading, pH and temperature.
2.  At hour 96, take the final sensor reading from every flask.
3.  Add bleach to every flask (1 part to 10), wait 30 minutes, pour down the sink with lots of water, and wash the flasks.
4.  Bleach and rinse the air stones and lines so they can be used again in the tanks.
5.  Enter everything in the spreadsheet.

## Stage 8. Peroxide screen and half-life test (42 flasks)

### The day before

1.  Make the codes and random layout with the program, as before.
2.  Label 42 flasks of 250 mL with the code, the algae and the dose: 39 for the screen and 3 for the half-life test.
3.  Measure the cell size of *Thalassiosira* and of the dinoflagellate mix under the microscope. Write the size order I expect in the pre-registration before anything is dosed.

### Hour 0

1.  Set the flasks out in the random layout.
2.  Pour 200 mL of seawater into each of the 39 screen flasks and add the same measured volume of one mixed culture to each: 15 flasks of *Nannochloropsis*, 12 of *Thalassiosira*, 12 of the dinoflagellate mix.
3.  Pour 200 mL of plain seawater with no algae into each of the 3 half-life flasks.
4.  Take a sensor reading from every screen flask.
5.  Make fresh 0.1% peroxide: 1 mL of 3% plus 29 mL of distilled water.
6.  Dose the flasks with a micropipette. For each kind of algae: 3 flasks get 160 µL of distilled water (the controls), 3 get 160 µL of the 0.1% peroxide (0.8 mg/L), 3 get 320 µL (1.6 mg/L), and 3 get 640 µL (3.2 mg/L). The last 3 *Nannochloropsis* flasks get 160 µL today and are the "three dose" flasks.
7.  Dose each of the 3 half-life flasks with 160 µL.
8.  Swirl every flask 5 times right after dosing. Write down the time each one was dosed.
9.  Read the peroxide in every dosed flask 15 minutes after its dose, then at 1 hour and at 4 hours. Use the kit for the three-dose flasks and the half-life flasks and strips for the rest. Write down each reading with its time.
10. If a flask's first reading is outside 50% to 150% of its planned dose, write that down. That flask is left out of the main result.
11. Throw out the 0.1% peroxide at the end of the day.

### Hour 24

1.  Read the peroxide in every dosed flask.
2.  Take a sensor reading from every screen flask.
3.  Make fresh 0.1% peroxide.
4.  For each of the 3 three-dose flasks: if the peroxide left is 0.5 mg/L or less, add another 160 µL. If it's more, skip the dose and write down why.

### Hour 48

1.  Sensor reading, pH and temperature in every flask.
2.  Make fresh 0.1% peroxide.
3.  Read the peroxide left in the 3 three-dose flasks and dose again by the same rule.

### Hour 72

1.  Take a sensor reading from every screen flask.
2.  Start a regrowth tube from every screen flask (steps below).
3.  Bleach every flask for 30 minutes, pour out, and wash.

### How to do a regrowth test (used here and in the tanks)

1.  Label clean 50 mL tubes with the code and what the sample is.
2.  Put 45 mL of fresh f/2 in seawater into each tube.
3.  Mix the flask or tank (10 gentle inversions for a flask, a gentle stir for a tank), take exactly 5.0 mL, and add it to its tube.
4.  Write down the peroxide strip reading of the flask or tank at that moment.
5.  Make three extra tubes for the batch. One gets 5 mL of healthy culture that was heated in a water bath until dead [temperature and time not set yet]. One gets 5 mL of healthy untreated culture. One gets nothing, and is the blank.
6.  Stand all the tubes together under the culture light in random order, at normal room temperature.
7.  Read every tube with the sensor on days 0, 2, 4, 7 and 14. Subtract the blank tube's reading from the same day.
8.  On day 7, check the batch: the untreated tube has to be at least 4 times its day 0 reading, and the heat-killed tube must not have grown. If either check fails, the whole batch is marked inconclusive.
9.  Work out how many times each tube grew: its day 7 reading divided by its day 0 reading. Compare each treated tube with the untreated tube started the same day.
10. A tube whose day 7 reading is no higher than the blank's average plus 3 times its spread is recorded as "no regrowth."
11. The day 14 reading is extra. Growth that shows up at day 14 and not at day 7 is reported as slow recovery.
12. Bleach the tubes and wash them for reuse.

### After the screens

1.  Enter everything in the spreadsheet.
2.  Run the analysis program. It gives the percent cut and the 95% interval for each group, and the peroxide half-life in plain seawater and in the flasks with algae.
3.  Check the half-life. It has to be 35.4 hours or shorter for the daily tank doses to work. If it's longer, the daily doses would keep getting skipped, so I sort that out with Ms. Fernandez before the tanks.
4.  Decide the tank dose by the rule written in advance. If three doses of 0.8 mg/L cut *Nannochloropsis* by at least 50% and the regrowth cut is at least 25%, the tank dose is 0.8 mg/L, up to 3 doses. If not, it's 1.6 mg/L once if that cut *Nannochloropsis* by at least 50%. If nothing qualifies, the tanks still run at 0.8 mg/L and I report that.

## Stage 9. Trial jar for the bloom pulse

This replaces the old pilot tanks. It checks that the nutrients I add on day 21 will actually push a tank past 10 µg/L.

1.  Fill a clean jar with 1 L of seawater and add dinoflagellate culture at the amount per liter I plan to use in the tanks.
2.  Read it with the sensor daily for a few days to see the starting level in µg/L.
3.  Add the bloom pulse for 1 L: 0.10 mL of nitrate stock, 0.10 mL of phosphate stock and 0.50 mL of silicate stock.
4.  Read it daily for a week.
5.  If it clearly passes 10 µg/L, the pulse stays as it is. If it doesn't, multiply all three amounts by one fixed number [not decided yet, 3 is my starting guess].
6.  Write the final pulse in the pre-registration before day 0. Every tank gets the same one.
7.  Bleach the jar.

## Stage 10. Lock everything in before the tanks start

1.  Settle what's left in the "15. Not decided yet" tab with Ms. Fernandez, mainly the size of the bloom pulse and how much algae each tank starts with.
2.  Write these into the pre-registration, with the date: what the dinoflagellate mix is made of, the tank dose, the size of the bloom pulse, the starting amount of algae, and my predictions (whether air alone will change anything, whether peroxide will cut the mix, and the order I expect: untreated highest, then at-bloom, then 3-days-later, with at-forecast lowest).
3.  Have Ms. Fernandez review it. After this, nothing in it changes.
4.  Update the analysis program for the 14-tank layout and test it on made-up numbers.
5.  Check the device: it has to keep a separate record for each of the 11 treated tanks, with that tank's arm and treatment, the calibration slope for its algae, and the dosing time from Stage 6. Do a full dry run with no algae.
6.  Check that every air line, the dosing line and the sensing head reach every tank spot.
7.  Make the tank codes and the random layout with the program. Label 14 boxes with the code, the algae and the group.
8.  Make enough seawater for 14 tanks: 56 L, plus some spare and a few liters for replacing sampled water.
9.  Give each kind of algae its last transfer in f/20 a few days before day 0.
10. Test on the trial jar how small a water sample still gives a chromatography band I can see, and fix the sample volume.

## Stage 11. Tank day 0

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| Tanks | Algae | Treatment starts | Treatment |
| 1 | Dinoflagellate mix | Never | Untreated |
| 3 | Dinoflagellate mix | The day the forecast fires (at-forecast arm) | One tank each: air and peroxide, air, peroxide |
| 3 | Dinoflagellate mix | 3 days after the forecast fires (3-days-later arm) | One tank each: air and peroxide, air, peroxide |
| 3 | Dinoflagellate mix | The day the tank passes 10 µg/L (at-bloom arm) | One tank each: air and peroxide, air, peroxide |
| 1 | *Nannochloropsis* | Never | Untreated |
| 1 | *Nannochloropsis* | The day the forecast fires | Peroxide |
| 1 | *Thalassiosira* | Never | Untreated |
| 1 | *Thalassiosira* | The day the forecast fires | Air |

1.  Set the 14 boxes out in the random layout.
2.  Check the salinity of the seawater one more time.
3.  Fill each box to the 4 L line.
4.  Read each of the three cultures with the sensor.
5.  Work out the volume of culture each tank needs so every tank of the same algae starts with the same amount [starting amount not decided yet, it has to read well under 10 µg/L]. Add it from one well-mixed jar per kind. All 10 dinoflagellate tanks are filled from the same jar.
6.  Stir each tank gently with a clean rod. Rinse the rod between tanks.
7.  Put an air stone in each of the 7 tanks that can get air (the 3 air tanks, the 3 air and peroxide tanks, and the *Thalassiosira* air tank). Leave the air off.
8.  Set the lids on loosely.
9.  Take the first sensor reading from every tank.
10. Read pH, temperature and oxygen in every tank.
11. Mark the water level on each box.
12. Write down the time. This is day 0.

## Stage 12. Days 1 to 20: warm-up

Nothing is treated and no nutrients are added. The same routine happens every day at the same time and in the same tank order.

1.  Turn the room lights off or shade the tanks the same way as every other day.
2.  Read the blank: dip the sensing head in clean seawater, wait for it to settle, take 3 readings.
3.  For each tank: stir gently with the clean rod, dip the sensing head to the same depth as always, wait for the number to settle, take 3 readings, and tell the device which tank it was. Rinse the head in clean seawater before the next tank.
4.  Read pH, temperature and oxygen in each tank. Rinse each probe between tanks.
5.  Check the water level. If a tank has lost more than 5% to evaporation, top it up to the mark with distilled water and write it down. If any water was taken out for a sample today and not poured back, put back the same volume of fresh seawater at 27.5 and write down the tank and the mL. That goes for every tank, treated or not.
6.  Look at the device log. If the forecast fires for any tank during the warm-up, that's a false alarm. Write it down. [Whether the device is allowed to act on a warm-up alarm is something I still have to settle.]
7.  Write everything in the notebook and the spreadsheet.
8.  Once a week: look at a drop from each dinoflagellate tank under the microscope for animals and for changes in the mix. Check the backup culture jars too.
9.  During the first week: time how long the daily routine takes and tell you.

## Stage 13. Day 21: nutrients go in

1.  Do the normal daily readings first.
2.  Take the first sensor reading from every tank.
3.  Check each tank against the crash rule: if its day 21 reading is under 10% of its day 0 reading, it has crashed and is left out of the main result. It still gets the nutrients and still gets read.
4.  The device works out each tank's warm-up mean: its average reading from day 14 to day 21.
5.  Add the bloom pulse to all 14 tanks: 0.41 mL of nitrate stock, 0.40 mL of phosphate stock and 1.99 mL of silicate stock per tank, or those amounts times the factor from Stage 9.
6.  Stir each tank gently.
7.  Turn the device's control on for the 11 treated tanks.
8.  Fill the dosing bottle with fresh 0.1% peroxide and check its strength with the kit.

## Stage 14. Days 21 to 40: the bloom phase

### Every day

1.  Do the full daily routine from Stage 12 in every tank.
2.  The device runs the forecast for each treated tank from that day's readings and gives a probability, p.
3.  Check each tank against the start rules below. The device does this by itself. My job is to watch, measure peroxide, and log.
4.  In any tank that is due a peroxide dose, read the peroxide left with the kit first. If it's above 0.5 mg/L, that dose is skipped.
5.  Check every tank against the safety stops below.
6.  Check the air lines and the dosing bottle.
7.  Write down every time a person had to step in, however small.
8.  Once a week, and when a treatment starts or ends, photograph each tank from the side and from above.
9.  Once a week: microscope check of the dinoflagellate tanks, and check the strength of the peroxide in the dosing bottle and refill it.

### When treatment starts

1.  The forecast "fires" for a tank the first day its p reaches 0.45. Write down that day for every treated tank.
2.  An at-forecast arm tank starts treatment the day its forecast fires.
3.  A 3-days-later arm tank starts treatment 3 days after its forecast fires. If it passes 10 µg/L before the 3 days are up, it starts that day.
4.  An at-bloom arm tank starts treatment the first day it reads above 10 µg/L, whatever the forecast said.
5.  The two treated store-bought tanks start the day their forecast fires, the same as the at-forecast arm.
6.  Backup: if a tank's reading has gone up 2 days in a row and is more than 2 times its warm-up mean, and the forecast still hasn't fired 2 days after that, the rule counts as the start signal. The log records which one it was.
7.  On the day a tank's first treatment starts, take its first chromatography sample before the treatment goes on (steps below).
8.  On the day the first treated tank of a kind of algae starts, also take the first chromatography sample from the untreated tank of that algae.

### What each treatment does once it starts

1.  Air only: the air goes on at 2.4 L per minute for 24 hours. Set the flow with the upside-down cylinder method (a 1000 mL cylinder fills in 25 seconds at this rate). At 24 hours the device checks the off rules. If they aren't met, it runs another 24 hours, up to 192 hours in all.
2.  Peroxide only: one dose of 3.2 mL of 0.1% peroxide, which is 0.8 mg/L. After 24 hours the device checks the off rules. If they aren't met and the peroxide left is 0.5 mg/L or less, it doses again, up to 3 doses in all.
3.  Air and peroxide: the air goes on and stays on. The tank gets one peroxide dose at the start. At 24 hours and at 48 hours, if the off rules aren't met and the peroxide left is 0.5 mg/L or less, it gets another dose, up to 3 in all.

### When treatment stops

1.  Normal off: all three of these are true. The forecast is below 0.36, the reading is below 10 µg/L, and the reading isn't rising.
2.  Limit reached: 192 hours of air or 3 doses of peroxide in one episode.
3.  Too far: the tank's reading has been below 80% of its warm-up mean for 2 days in a row. The goal is to trim the bloom, not wipe out the algae.
4.  On the day a tank's first episode ends, start a regrowth tube from it and take its second chromatography sample. Start a regrowth tube from the untreated tank of the same algae on the same day.
5.  On the day the last treated tank of a kind of algae finishes its first episode, take the second chromatography sample from the untreated tank of that algae.
6.  After a tank switches off, the device keeps watching it. If the forecast climbs back to 0.45, a new episode starts by the same rules.

### How to take a chromatography sample (for the poster)

1.  Take the set volume of water from the tank [volume not decided yet, about 250 mL is my estimate, the same every time].
2.  Filter it through a glass fiber filter with the vacuum pump, and pour the filtered water back into the same tank. Rinse the flask and funnel with distilled water before the next tank.
3.  Fold the filter in half with tweezers, algae side in, and put it in a labeled tube.
4.  In the fume hood or the cleared acetone spot (P5), with the supervisor there, add a small measured amount of acetone to the tube. Cap it, wrap it in foil and leave it in the fridge overnight.
5.  Keep the first extract cold and dark until the second one from the same tank is ready.
6.  Spot the same number of drops of each extract side by side on one strip of chromatography paper.
7.  In the fume hood or the cleared acetone spot (P5), stand the paper in a covered jar with a little acetone below the spots.
8.  When the solvent has climbed most of the way up, take the paper out and photograph it right away, before the green fades.
9.  Label the photo with the tank code and the date. It's a picture for the poster, not a measurement.

### Safety stops (any tank, any day)

1.  Oxygen below 4 mg/L: no peroxide in that tank. Air stays on or comes on.
2.  pH below 7.6 or above the upper limit: treatment off. [Upper limit proposed: the untreated tank of the same algae's highest pH so far plus 0.2, never below 8.6 and never above 9.0.]
3.  Peroxide left above 2.8 mg/L: no more doses in this episode. The device can't see this one, so I send the stop command myself.
4.  An aerated tank more than 2 °C warmer than the untreated tanks: check the pump and the air line.
5.  More than 5% of the water gone to evaporation: top up with distilled water. Water taken out for a sample is replaced with seawater, not distilled water (Stage 12).
6.  A leak near an outlet: unplug at the wall first.
7.  Every stop goes in the log. The tank stays in its group.

### If something breaks

1.  If a tank misses its treatment for more than 12 hours or gets the wrong dose, write down exactly what happened. That tank is left out of the main result and reported separately.
2.  If a tank is spilled, broken, loses more than 10% of its water or gets the wrong culture, the same applies.
3.  If animals that eat algae show up in a dinoflagellate tank on 2 microscope checks in a row, the same applies.
4.  I don't swap in a spare tank after day 0, and I don't fill a hole with a guess.

## Stage 15. Days 40 to 45: cool-down

1.  Day 40: do the daily readings.
2.  From day 40 on, no new treatment episodes are started. An episode already running finishes by its normal rules.
3.  Days 41 to 45: keep doing the full daily readings in every tank, to see whether any bloom comes back.
4.  Keep reading the regrowth tubes on their days 0, 2, 4, 7 and 14 until the last one is done.
5.  Day 45: take the last readings. Download the device log and back it up in two places.

## Stage 16. Cleanup

1.  Turn off and unplug the air pump, the dosing pump and the device.
2.  With the supervisor there and the room ventilated, add bleach to every tank: about 400 mL per 4 L tank. Wait 30 minutes.
3.  Pour each tank down the sink with a lot of running water.
4.  Bleach the air stones, tubing, stirring rods, regrowth tubes and anything else that touched cultures.
5.  Bleach the culture jars I don't need to keep.
6.  Rinse everything, let it dry, and return what was borrowed.
7.  Wipe down the benches with diluted bleach.
8.  Check that any used acetone is in the school's chemical waste, and the 3% peroxide is capped and stored.

## Stage 17. Working out the results

1.  Check that every notebook page has been typed into the spreadsheet.
2.  Turn every tank reading into µg/L with the calibration slope for that tank's algae.
3.  For every tank, write down: the highest chlorophyll after day 21, the number of days above 10 µg/L, the day it first passed 10 µg/L, the day its forecast fired, the lead time between those two, the hours of air and doses of peroxide it got, its regrowth result, its lowest reading against its warm-up mean, and its lowest oxygen.
4.  Check each untreated tank. If it never passed 10 µg/L, there was no bloom to treat for that algae, and I say so.
5.  For each treatment, line up the untreated tank, the at-bloom tank, the 3-days-later tank and the at-forecast tank, and see whether the peaks go down in that order.
6.  At each start time, compare the three treatments.
7.  Compare the peroxide *Nannochloropsis* tank with the untreated *Nannochloropsis* tank, and the air *Thalassiosira* tank with the untreated *Thalassiosira* tank.
8.  Check whether any treated tank dropped below 80% of its warm-up mean.
9.  Count how many times a person had to step in.
10. Compare what happened with the predictions written before day 0.
11. Put the chromatography photos and the tank photos in order for the poster. They are pictures, not data.
12. Write it up as what happened in this one run. There's one tank per group, so there's no pass or fail for the tanks. A pattern across several tanks counts as evidence. One tank by itself doesn't.
13. List the limits plainly: one tank per group, each store-bought algae got one treatment only, nothing was tested about treating water that wasn't going to bloom, and nothing was tested about safety for animals.
14. Report everything that was left out and why, and every safety stop.
