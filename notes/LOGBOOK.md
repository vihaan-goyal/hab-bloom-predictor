# Lab logbook

Hands-on work and project events for the bench experiments, in date order. Claude keeps this file
from what Vihaan reports in chat, plus emails and project files. Code changes are in git, not here.

## Rules for this file

- One entry per thing done. Each entry has an ID, the date it happened, a tag, what was done, and
  where the information came from.
- Nothing goes in without a source. If a detail was not reported (time, amount, brand), the entry
  says "not recorded" instead of a guess.
- Numbers Vihaan reports are copied exactly as given. Where the full data lives somewhere else
  (data sheet, sensor log, photo), the entry points to it.
- Entries are never deleted or rewritten. A mistake is fixed with a new entry that names the old ID.
- An entry written after the day it happened is marked "entered later" with the date it was written.
- Tags: `stock` (keeping cultures alive, not an experiment), `setup`, `calibration`, `screen`,
  `tank run`, `supplies`, `meeting`, `approval`, `decision`, `docs`.

## Culture register

| ID | Species | Source | Arrived | Started | Vessel | Status |
|---|---|---|---|---|---|---|
| NAN-1 | *Nannochloropsis* sp. (per project notes; tube label not yet confirmed in chat) | Algae Research Supply culture kit | 2026-11-17 | 2026-12-05 (L-020) | two clear glass bottles, A and B, on a bookshelf at home; about 5 mL reserve in tube B | started 2026-12-05 from 18-day-old starter; in lag phase |

## Entries

### 2026-11-17

**L-001** `supplies` (entered later, 2026-12-05)
The *Nannochloropsis* culture kit arrived. Kit format per the seller's site: a 50 mL culture flask,
1 mL of dense starter in a 1.5 mL tube, f/2 nutrients, and salt for 500 mL of media. Number of kits
and tubes: not recorded. How it was stored after arrival: not recorded.
Source: commit `88da532` (project notes); kit format from algaeresearchsupply.com, read 2026-12-05.

### 2026-11-21

**L-002** `decision` (entered later, 2026-12-05)
Lab work moved from Bi-Cultural Hebrew Academy to Westhill High School. Form 3 and the research plan
were updated to match. Who supervises at Westhill was not settled.
Source: Vihaan, chat (2026-11-21).

### 2026-11-29

**L-003** `approval` (entered later, 2026-12-05)
CSEF student registration submitted.
Source: Vihaan, chat; `notes/mitigation/LAB_SETUP_NOTES.md`.

### 2026-11-30

**L-004** `approval` (entered later, 2026-12-05)
CSEF emailed that the project is referred to their Scientific Review Committee (SRC). The email says
all required forms appear to be in, no forms are due now, and they will say if anything more is
needed after the review.
Source: email from the CSEF registration chair, dated 2026-11-30, read 2026-12-05.

### 2026-12-03

**L-005** `docs` (entered later, 2026-12-05)
Short plan written for Ms. Grant (Westhill science head): Google Doc "Westhill Algae Lab - For
Ms. Grant".
Source: this project's notes.

### 2026-12-04

**L-006** `meeting` (entered later, 2026-12-05)
Vihaan met Ms. Grant. Her points, from his phone notes: control every variable (light, temperature,
salinity); explain the "point of no return" level; say exactly what the control is; could the
experiments be done in test tubes; write a very detailed procedure to go through together; make it
work at home scale too; his mom may need to come in to supervise, so set up a meeting with her;
explain how the model predicts a bloom and why nitrogen and phosphorus are not in it.
Source: Vihaan's phone notes, shared in chat 2026-12-04.

**L-007** `supplies` (entered later, 2026-12-05)
CSEF is not running the mini-grant this year. The $496.74 of grant items have no funding.
Source: Vihaan, chat (from a CSEF email).

**L-008** `docs` (entered later, 2026-12-05)
Full procedure written for Ms. Grant: Google Doc "Westhill HAB Lab - Full Procedure". On 2026-12-05
it was split into 10 tabs and 7 diagrams were added.
Source: this project's notes; drafted with Claude, edited by Vihaan.

### 2026-12-05

**L-009** `stock`
Vihaan checked the kit starter tubes: still green. The kit is 18 days old. The seller's guide says
to start within 24 to 48 hours, that an opened, lit culture holds about a week, and that a green
culture is alive.
Source: Vihaan, chat; seller's "How to Culture Algae" page, read 2026-12-05.

**L-010** `decision` `stock`
Vihaan decided to start growing the stock culture now from this kit, because he cannot spend money
on a second one. This keeps the starter alive. It is not part of any experiment: no screen flask or
tank is inoculated, nothing is treated, and nothing measured on it counts toward a hypothesis. The
CSEF SRC review (L-004) had not answered yet on this date.
Still to record once done: time started, number of tubes used, how much media, which water, which
vessel, where it sits, and the light.
Source: Vihaan, chat.

**L-011** `stock` `supplies`
Vihaan reports he has two starter tubes and all the supplies to grow them. Claude gave him the
start-up steps (seller's small-kit instructions, with one change suggested by Claude: start each
tube in 10 to 15 mL of media instead of about 50 mL because the starter is old). Not yet started
as of this entry.
Source: Vihaan, chat.

**L-012** `supplies`
Vihaan reports 8 bags of culture salt on hand, each labelled for 500 mL of water (4 L of media in
total). Number of nutrient vials: not recorded. He asked about distilled water for the media; Claude
answered that it is fine with the salt and nutrients added. Which water he used: not recorded yet.
Source: Vihaan, chat.

**L-013** `docs`
Checked the seller's directions before mixing: "Algae Culturing Manual v3" (PDF the seller shared
to Vihaan's Google Drive on 2026-11-17). It says one bag of salts per half litre of water, and f/2
nutrients at 1 mL per litre (the small-kit page says to add the whole vial to the 500 mL bottle).
Vihaan has a larger jar for mixing the full 500 mL. Media not reported as mixed yet.
Source: the manual PDF, read 2026-12-05; Vihaan, chat.

**L-014** `stock`
Media, step 1: Vihaan put the salt in the water and reports the water is clear now (no white
cloudiness). Reported at about 00:57 local time. Planned amounts were one salt bag in 500 mL of
distilled water in the larger jar; the water type, the volume measured and the number of bags
actually used: not confirmed yet. Nutrients not added yet as of this entry.
Source: Vihaan, chat.

**L-015** `stock` `supplies` (corrects L-001)
Vihaan read the f/2 nutrient vial label: add the whole vial to 1 gallon of water with media salts.
So the vial is dosed for all 8 salt bags together (8 x 500 mL is about 1 gallon), and one 500 mL
jar needs one eighth of the vial. This means the kit is the 1-gallon size, so the kit format written
in L-001 (50 mL flask, 1 mL starter tube) was taken from the wrong product page and is not
confirmed. Size of the two starter tubes, the vial volume, the number of vials, and whether the kit
came with flasks: not recorded.
Source: Vihaan, chat (reading the vial label).

**L-016** `stock` `decision`
Vihaan reports the f/2 vial holds 15 mL. With the label dose (whole vial per gallon, 8 salt bags),
one 500 mL bag gets 15 / 8 = about 1.9 mL. This is about 4 mL per litre, higher than the 1 mL per
litre in the seller's manual; the vial label is followed. Claude's earlier figure of 0.5 mL per
500 mL (given before the vial size was known) is withdrawn. Vihaan considered mixing the whole
gallon in the distilled-water jug and decided against it; media is made one bag at a time.
Source: Vihaan, chat.

**L-017** `stock`
Media, step 2: Vihaan reports the media is finished (salt dissolved, f/2 nutrients added). Reported
at about 01:07 local time. Planned recipe: one salt bag in 500 mL of distilled water in the larger
jar, with about 1.9 mL of f/2 (one eighth of the 15 mL vial). How the f/2 was measured and the exact
amount, and confirmation of the water type and volume: not recorded. The algae had not been added
yet as of this entry.
Source: Vihaan, chat.

**L-018** `stock` `supplies`
Vihaan reports the two starter tubes of algae are 15 mL each. This fills in the tube size left open
in L-015. Whether the tubes are full to 15 mL: not recorded. Claude's advice for starting them: one
tube per container (A and B), about 30 mL of media added to each (about twice the algae volume, and
never more than 4 parts media to 1 part culture), in clear containers of about 250 to 500 mL with
the lids resting on loosely. Not yet reported as done.
Source: Vihaan, chat.

**L-019** `stock`
Vihaan reports starter tube A has been emptied (poured out to start culture A) and that he is
skipping the rinse of the empty tube. Reported at about 01:19 local time. The container used, how
much media was added to it, and whether tube B has been started: not recorded yet. Plan given by
Claude: container A gets all of tube A (15 mL) plus 30 mL of media; container B gets about 10 mL of
tube B plus 20 mL of media, with about 5 mL left in tube B as a reserve.
Source: Vihaan, chat.

**L-020** `stock`
Both stock cultures started. Vihaan reports he did steps 1 to 4 of the start-up list Claude gave him
and skipped step 5 (rinsing the empty tube). Reported at about 01:20 local time. The steps as
written: (1) washed hands, rinsed two clean clear containers (8 to 16 oz) with distilled water and
labelled them A and B with the date; (2) flicked both algae tubes to mix; (3) container A: all of
tube A (15 mL) plus 30 mL of media; (4) container B: about 10 mL of tube B plus 20 mL of media, with
about 5 mL left in tube B as a reserve. The media is the batch from L-017. Amounts are the planned
ones, measured with kitchen spoons or not: not recorded. Which containers he used, where they sit
and the room temperature: not recorded.
Source: Vihaan, chat (with a screenshot of the step list).

**L-021** `stock`
Vihaan reports the start-up list is done through step 10. Reported at about 01:26 local time.
Steps 6 to 10 as written: (6) lids rested on loosely and each container swirled gently; (7) tube B
reserve (about 5 mL): cap loosened slightly, standing in normal room light; (8) media jar: lid on,
somewhere cool and dark; (9) f/2 vial: closed, cool and dark; (10) containers A and B in two
different spots, in normal room light and away from sunny windows. The work is being done at home.
Exact locations, container types and room temperature: not recorded. Plan from here: room light on
days 1 and 2 (Dec 5 and 6), lamp on a 12 hours on, 12 hours off cycle from day 3 (Dec 7), one swirl
a day, and no visible change expected for up to 10 days.
Source: Vihaan, chat.

**L-022** `stock`
Vihaan sent a photo of the two stock cultures at about 01:30 local time. What the photo shows: two
tall clear glass bottles with dark caps, standing about half a metre apart on the middle shelf of a
bookshelf indoors, each labelled with a yellow note ("A" and "B"). Each has a layer of green liquid
at the bottom; the layer in A is deeper than in B, which matches the amounts in L-020. The caps are
on the bottles; whether they are loose or tight cannot be seen. The labels show the letter only, no
date. The shelf looks dimly lit. This fills in the container type and location left open in L-020
and L-021. Bottle volume and room temperature: not recorded. The photo was shared in chat and is not
stored in the repo.
Source: photo from Vihaan, chat; described by Claude.

**L-023** `supplies` `meeting`
Vihaan reports he sent an email to Ms. Grant (Westhill science head) at about 01:35 local time. The
draft, written with Claude, tells her he started growing the kit's starter algae at home this
weekend only to keep it alive (stock culture, not any of the experiments), and asks whether the
science department has a small white LED lamp or plant light he could borrow for a few weeks, plus
a spare outlet timer. Whether he changed the wording before sending, and the address it went to:
not recorded. No reply yet.
Source: Vihaan, chat; the Gmail draft made 2026-12-05.

**L-024** `setup`
Device status as reported by Vihaan at about 01:39 local time: the fluorometer is built, and the
temperature and pH sensors are hooked up. Nothing is in a case yet; the parts are loose. Not built
yet, as far as reported: the aeration switch and air pump, the peroxide injector, and any enclosure.
Whether the sensors are logging to a file, and whether anything is calibrated: not recorded.
Source: Vihaan, chat.
