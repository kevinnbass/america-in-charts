# Half of IRS office buildings had at least half their desks vacant in September 2023

**In September 2023, at least half the desks were listed as vacant in 261 of the 516 office buildings of the Internal Revenue Service (IRS), by the agency's own records. Across all its buildings, 32,558 of 81,571 desks were vacant, 40 percent.**

![All 516 IRS office buildings as squares: in 261 half or more of the desks were vacant, in 255 fewer than half](CARD.png)

| Desks vacant, September 2023 | Buildings | Share |
|---|---|---|
| Half or more | **261** | 50.58% |
| Fewer than half | 255 | 49.42% |
| All | 516 | 100% |

The count was made by the Treasury Inspector General for Tax Administration, the office that audits the IRS. It was published on June 5, 2024. The report says "workstation" where this page says "desk".

![Share of IRS desks listed as vacant each September: 35 percent in 2018, 40 percent in 2023](CARD_2.png)

| September | Vacant | Occupied | All desks | Vacant |
|---|---|---|---|---|
| 2018 | 32,758 | 60,970 | 93,728 | 34.95% |
| 2019 | 31,669 | 60,043 | 91,712 | 34.53% |
| 2020 | 30,146 | 59,534 | 89,680 | 33.62% |
| 2021 | 31,069 | 57,677 | 88,746 | 35.01% |
| 2022 | 31,275 | 54,793 | 86,068 | 36.34% |
| 2023 | 32,558 | 49,013 | 81,571 | **39.91%** |

## What it means in plain words
The IRS gave up 12,157 desks in five years and 8 percent of its floor space. The number of desks in use fell almost as fast, by 11,957. So the vacant ones hardly changed in number, and their share grew.

| Other numbers of the report | | Page |
|---|---|---|
| What the IRS expected to spend on real estate in fiscal 2024 | about $600 million | 1 |
| Highest vacancy the Treasury Department allowed the IRS from September 2023 | 20% | 1, 6 |
| Employees scheduled to work from home more than 80 hours a month who had a desk to themselves, campuses and computing centers left out | 14,169 of 23,253 | 2, 4 |
| People in the Remote Work Project, who no longer needed a desk | 8,424 | 2 |
| Planned further cut in space through fiscal 2026 | 421,000 square feet, less than 2% | 6 |
| People the IRS hired from outside in fiscal 2023, by its own answer | 16,405 | 15 |
| Occupied desks, September 2022 to September 2023 | down 5,780 | 5 |

## What the other side says
The IRS agreed with the recommendations. It answered that it was hiring for the work that Congress paid for in 2022, that programs for working from home may be temporary, that leases run for years, and that a few rooms are often impractical to give back. It disagreed with the inspectors' estimate of possible savings, $10.8 million a year.

On hiring, the report says that the managers of the buildings told the inspectors there was enough vacant space for "most, if not all, of the projected hiring demand" (p. 6).

## What speaks against a big reading
- **It is not half of all desks.** It is 40 percent of them. Each building counts once, whether it is large or small.
- **It is not a headcount.** The records say which desks are vacant. They don't say who sat where on a given day.
- **The line is at 50 percent exactly.** A building with half its desks vacant is among the 261. The report doesn't say how far above half the others were.
- **The space did shrink,** from 24.3 to 22.3 million square feet between fiscal 2018 and 2023.
- **The 20 percent limit was new.** It is dated September 1, 2023, and an agency above it has to present a plan to get there within four years.
- **It is September 2023, not today.** In March 2025 the IRS ended most work from home, and about 31,000 people left between January 2025 and January 2026. The two changes pull in opposite directions.

More in `LIMITS.md`.

## Sources
- Treasury Inspector General for Tax Administration, report 2024-100-027, June 5, 2024: https://www.tigta.gov/sites/default/files/reports/2025-08/2024100027fr.pdf
- The same office, report 2018-10-020, April 11, 2018, on errors in the desk records: https://www.tigta.gov/sites/default/files/reports/2025-08/201810020fr.pdf
- The same office, report 2026-IE-R004, March 30, 2026, on the end of most work from home: https://www.tigta.gov/sites/default/files/reports/2026-03/2026ier004fr.pdf
- The same office, report 2026-IE-R009, June 9, 2026, on departures: https://www.tigta.gov/sites/default/files/reports/2026-06/2026ier009fr.pdf

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: 261 / 516 = 50.58% and 32,558 / 81,571 = 39.91%.
