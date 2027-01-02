# IEC 2026 test rules

Approved by Vihaan on January 2, 2027, and committed to this repo the same day. The station list for Test 1 is still to be added, and has to be in this file before any 2026 IEC data is downloaded. Written before any 2026 IEC chlorophyll was available on the Water Quality Portal.

The frozen Long Island Sound model gets scored once on IEC’s 2026 data, against a calendar forecast. These rules are fixed first, so nothing can be picked after seeing the results.

**Carried over** means the rule comes from the project brief, an earlier test plan or the existing IEC script. **New** means it was written for this test. Vihaan approved both kinds on January 2, 2027.

## Two tests, both fixed in advance

On January 2, 2027, Vihaan chose to run two tests: one on all the Sound stations, and one on A4 and B3M.

1. **Test 1, all IEC Sound stations.** This is the main test, and it alone decides what may be claimed.
2. **Test 2, A4 and B3M.** This is the second test. It is reported whatever it shows, and labelled underpowered if it has fewer than 30 usable visits or 5 blooms.

If the two disagree, Test 1 still decides the claim and Test 2 is reported beside it. Neither test can be dropped, swapped or promoted after the 2026 data is seen.

Vihaan chose the two groups, then approved the rule that Test 2 is reported but never used to claim a win. That makes Test 1 the main test.

## Calendar and timing, chosen by Vihaan on January 2, 2027

1. **Calendar to beat.** Final: one built from IEC’s 2018-2025 visits. The earlier IEC test used 2018-19 only, which is a weaker opponent.
2. **When to run.** Final: once, after IEC confirms that all of 2026 is posted.

## What this sample can show

Test 2 can’t settle whether the model works, and it will probably be underpowered. Test 1 is fairer, but may still end without a clear answer.

| Stations | Usable visits expected | Blooms expected | Chance of showing a real edge over the calendar |
| --- | --- | --- | --- |
| A4 and B3M | about 6 to 10 | about 2 to 3 | about 10% |
| All IEC Sound stations | about 67 | about 21 | about 35 to 45% |

These are rough planning estimates. The visit and bloom counts assume 2026 looks like an average year in 2020-25 (404 visits and 126 blooms over six years). The chances come from simulated scores, assuming the model’s true edge equals the 2020-25 gap (AUC 0.667 against 0.566). They treat visits as independent, so the real chances are probably lower.

**A4 and B3M can show** how each forecast turned out, visit by visit, and whether IEC and CT DEEP measured similar chlorophyll in the same week.

**They can’t show** that the model beats the calendar, or that it fails. With about 3 blooms and 6 other visits, one visit can swing the AUC a long way.

**Including the other stations is legitimate** because the 2020-25 IEC result already used them, and the list is fixed before 2026 is seen. It would not be legitimate to add or drop stations afterward. IEC’s point that it doesn’t sample C1 or C2 limits the same-station comparison with CT DEEP, and doesn’t limit the model test.

## The rules

| Item | Rule | Source |
| --- | --- | --- |
| Model | Logistic regression, C = 0.05, balanced classes, the 35 locked features, trained on CT DEEP data through 2019. No refit and no feature changes. | Carried over |
| Bloom | Chlorophyll above 10 µg/L at the same station within 21 days after the visit. | Carried over |
| Visits scored | 2026 visits where chlorophyll that day is 10 µg/L or lower, so the test is about blooms that haven’t started. | Carried over |
| Unresolved visits | Left out when no later visit falls in the 21 days, or when the record ends before the 21 days do and no bloom was seen. Never counted as “no bloom”. | Carried over |
| Water sample | One row per station and date, using the shallowest sample at 1.5 m or less. Byram River sites are excluded. | Carried over |
| Station list | Test 1: every station with at least one scored visit in the 2020-25 test, written out and saved before the 2026 download. Test 2: A4 and B3M. | New; both groups chosen by Vihaan |
| Calendar | The bloom rate for that station and month, from IEC visits scored the same way, from 2018 until 21 days before January 1, 2026. With fewer than 5 such visits, use the month’s rate across stations, then the overall rate. | 2018-2025 chosen by Vihaan; method carried over from the CT DEEP tests |
| Tides and wind | The same sources and cleaning as the October 2026 test, extended through December 2026. | New |
| Missing nutrients | Filled with the training median, as before. | Carried over |

## How the tests are judged

Both tests use the same number: the model’s AUC minus the calendar’s AUC on the 2026 visits. For Test 1, the interval comes from 2,000 bootstrap resamples of stations, seed 42. (Carried over from the October 2026 test.)

Each test needs at least 30 usable visits and 5 blooms. Below either number it is called underpowered and only described. (Carried over from the IEC script.)

| Test 1 result | What may be claimed |
| --- | --- |
| One-sided p below 0.05 | The model beat the calendar on IEC’s 2026 data. |
| The whole 95% interval is below zero | The calendar beat the model on IEC’s 2026 data. |
| Anything else | No clear difference. The sample could not separate them. |
| Fewer than 30 visits or 5 blooms | Underpowered. Described only, with no claim either way. |

The wording in this table is new. “No clear difference” must not be reported as “the model matches the calendar”.

**Test 2 makes no claim of its own.** Its visit and bloom counts are always reported, along with both AUCs if it has at least one bloom and one visit without a bloom. If it clears the 30-visit and 5-bloom floor, it also gets an interval, resampled by survey date because two stations are too few to resample. Otherwise it carries the word “underpowered” wherever it appears. (New)

## Also reported, without a claim

- **Model AUC on its own,** with its interval, beside the 2020-25 value of 0.667 \[0.606, 0.725\]. (New)
- **Alerts at the 0.93 threshold,** chosen earlier on IEC’s 2018-19 visits: alerts, blooms caught, precision, recall and lift over the base rate. The withdrawn 0.60 threshold is not used. (Carried over)
- **The old 2018-19 calendar,** so the result can be compared with the earlier 0.566. (New)
- **The interval resampled by survey date,** because stations visited on the same day tend to bloom together. (New)
- **Test 2 visit by visit:** date, chlorophyll, model forecast, calendar forecast and what happened. (New)
- **IEC against CT DEEP** at A4 and B3/B3M, for 2026 samples within 3 days of each other: number of pairs, median ratio and agreement on the 10 µg/L line. IEC’s coordinates differ slightly from CT DEEP’s. (Carried over, narrowed to two stations)

## Order of work

1. Commit these rules and the station list to the repo.
2. Add a 2026-only section to the IEC script and test it on 2025 data. The script currently pools everything from 2020 on.
3. Confirm with IEC that 2026 is complete, then download the full record once.
4. Run the checks below. Score only if all of them pass.
5. Score both tests once, in the same run, and save the output and the raw file.

## Checks before scoring

- The script still gives the 2020-25 result: 404 visits, 126 blooms, AUC 0.667 and threshold 0.93. (New, modeled on the October test)
- Every 2026 chlorophyll sample has a readable depth. The script treats an unreadable depth as the surface, so a format change could let deep samples in. (New)
- Units are µg/L and the lab method is still EPA 445.0. (New)
- Samples with no chlorophyll value are dropped as before, and the number dropped is reported. (New)

If a check fails, fix only how the file is read, and log the fix before any score is computed.

## What is already known about 2026

- CT DEEP’s 2026 data through July 17 was scored on October 14, 2026. The model lost to the calendar there (0.814 against 0.883, 6 blooms). IEC samples nearby water, so this test is new data from a second lab and not a fully blind look at the season.
- The 35 features were chosen partly on CT DEEP’s 2023-25 results.
- No IEC chlorophyll values from 2026 were looked at while writing these rules.

## After the result

Both results are reported together as they come out, including to IEC. The model, threshold, labels, stations and calendar don’t change afterward. If IEC later corrects its data, a rerun is reported beside the first result and doesn’t replace it. (New)

## Sources

From the project repo as of January 1, 2027: the project brief, the S1 numbers sheet, the 2026 prospective and calendar test plans, the scientific method notes, and the IEC and locked pipeline scripts.
