# About 364,000 calls to VA mental health clinics went to numbers later found wrong

**At 15 medical centers of the Department of Veterans Affairs (VA), veterans called mental health clinics about 772,000 times from August 2024 through July 2025. About 364,000 of those calls, 47%, went to phone numbers that the VA's inspector general found wrong when they were tested in late 2025.**

![Share of veterans' calls to six kinds of VA clinics that went to numbers later found wrong: mental health 47 percent, radiology 16, optometry 13, audiology 9, podiatry 3, dental 2](CARD.png)

| Kind of clinic | Calls to numbers later found wrong | All calls | Share | Wrong numbers | Numbers tested |
|---|---|---|---|---|---|
| **Mental health** | **364,000** | **772,000** | **47%** | 19 | 45 |
| Radiology | 93,500 | 594,000 | 16% | 24 | 76 |
| Optometry | 71,200 | 535,000 | 13% | 12 | 29 |
| Audiology | 26,300 | 300,000 | 9% | 11 | 26 |
| Podiatry | 12,300 | 383,000 | 3% | 8 | 23 |
| Dental | 5,800 | 346,000 | 2% | 4 | 20 |
| All six | 573,000 | 2,900,000 | 20% | 78 | 219 |

The report rounds the counts of calls, so the rows add up only roughly to the last one.

The Veterans Crisis Line is a separate service and is not in this count. How to reach it: https://www.veteranscrisisline.net/

## What it means in plain words
The inspector general's team called 219 phone numbers of six kinds of clinics. 78 were wrong. The team reached a different clinic, was cut off automatically or heard that the number was not in service.

It also counted how many calls had gone to those 78 numbers in the year from August 2024 through July 2025. Mental health had 19 of the wrong numbers, and they had received almost half of all calls to mental health clinics in that year.

![Where the 78 wrong numbers were listed: 67 only in the operators' directories, 9 only on public websites, 2 in both](CARD_2.png)

| Where the wrong number was listed | Numbers |
|---|---|
| Only in the operators' directories | 67 |
| Only on public websites | 9 |
| In both | 2 |

VA operators use those directories to transfer a caller to a clinic. The inspector general learned that the VA had no national policy that required routine checks of them.

The split is for all six kinds of clinics. The report doesn't give it for mental health alone. Since only 9 of the 78 were on websites alone, at least 10 of the 19 wrong mental health numbers were in the operators' directories.

## What the other side says
- The medical centers were given all 78 wrong numbers and said that they would be corrected. By April 2026, 11 of them had reported 43 corrected, across all six kinds of clinics.
- On June 9, 2026, the VA's health administration agreed to create a process for routinely updating and checking the numbers and to check every year where its automated phone menus lead. It agreed in principle to three more recommendations, on tracking calls, on voicemail and on who watches the numbers. The target for all five is May 2027. All five were marked open on the inspector general's website on January 1, 2027.
- Its answer says: "VHA will begin this work by conducting an enterprise-wide information refresh to collect accurate specialty care contact information from all facilities."

## What speaks against a big reading
- **Calls, not people.** One veteran who called ten times is ten calls.
- **Tested after the year.** The calls were made from August 2024 through July 2025, the numbers were tested in late 2025. A number may have gone wrong in between.
- **Not a national rate.** The 15 medical centers were chosen from 132 by their complaints about unanswered calls. Five with very high complaint rates were taken automatically, and 11 of the 15 were in the group with more complaints. 73 of the 78 wrong numbers were in that group.
- **Most of the numbers worked.** 141 of 219 were accurate, and 26 of 45 in mental health.
- **No harm is measured.** The report doesn't say what became of each call, or that anybody went without care because of it.

More in `LIMITS.md`.

## Sources
- Department of Veterans Affairs, Office of Inspector General, "Review of Medical Facilities' Management of Specialty Care Calls", report 25-03621-145, July 23, 2026: https://vaoig.gov/sites/default/files/reports/2026-07/vaoig-25-03621-145_final.pdf
- The report's page, with the state of the five recommendations: https://vaoig.gov/reports/review/review-medical-facilities-management-specialty-care-calls

Addresses, days and checksums: `sources.tsv`. The table and the passages used, word for word, are in `sources/`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: 364,000 / 772,000 = 47.2%, in table 1 on page 8 of the report.
