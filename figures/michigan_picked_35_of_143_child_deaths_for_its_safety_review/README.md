# 143 child deaths called for a review. Michigan picked 35.

**From January 1, 2023 through June 30, 2024, 143 child deaths reported to Michigan's health department met the department's own criteria for a Safe Systems Review. Its Office of Family Advocate selected 35 of them. The state's Auditor General found 27 more deaths that met the criteria and that the office had never screened. In all, 135 deaths that met the criteria had no completed review.**

![The passage from page 11 of the audit: 35 child death notifications selected rather than all 143; 108 didn't get that review](CARD.png)

| Deaths that met the department's criteria | Number | Share | Where it stands |
|---|---|---|---|
| Picked for a Safe Systems Review | 35 | 20.6% | audit, page 11 |
| In the office's pool, not picked | 108 | 63.5% | 143 minus 35, page 11 |
| Never screened by the office, no review | 27 | 15.9% | audit, page 11 |
| All that met the criteria | 170 | 100.0% | 143 plus 27 |
| Without a completed review | 135 | 79.4% | audit, page 1; also 108 plus 27 |

Of the 143 in the pool alone, 35 are 24.5%.

![170 squares, one for each death that met the criteria: 35 picked, 108 not picked, 27 never screened](CARD_2.png)

## What it means

A Safe Systems Review is not a police investigation. It goes back through the history of a child's case, brings the people who work in child welfare together, and asks what the system should change. It is meant to be free of blame, so that workers can report errors without fear of punishment (audit, page 8).

The department's protocol, as the auditors describe it on page 10, says that a review "will be completed" when a child dies and at least one of these is true:

- the child was in an open foster care case at the time, or in the six months before;
- child protective services was involved with the child or the immediate family at the time, or in the six months before;
- the department's director or one of two other kinds of directors asks for a review.

The auditors write that picking 35 "was not consistent with" that protocol (page 11). They rated the finding a material condition, the more serious of their two grades, because of the number of deaths not evaluated or reviewed and what that could mean for finding needed improvements (page 12).

## Other numbers in the audit

| What | Number | Page |
|---|---|---|
| Child deaths the office did not screen | 150 | 10 |
| Of these, met the criteria | 27 (18%) | 11 |
| Finished reviews the auditors tested | 21 of 35 | 20 |
| Of these, with wrong information, such as cause of death or scoring | 6 (29%) | 11 |
| Chances to improve listed in the report on the 2022 reviews, safety planning among them | 163 | 12 |
| Full-time staff of the office on June 30, 2024, for all its duties | 6 | 18 |

The report on the 2022 reviews was approved in May 2024. As of February 11, 2025, the department's Out-of-Home Services Bureau had been given the main recommendations, but its management had not been given the report (page 12).

## What the other side says

- **Too many cases, limited resources.** The office told the auditors that this is why it took a sample (page 11).
- **No law required it.** The office said that no state or federal mandate requires these reviews (page 11). The department describes them as part of voluntary work with the National Partnership for Child Safety (page 12).
- **It agreed and acted.** "OFA agrees with the finding and took immediate steps to enhance the SSR process" (page 12). It had changed its data checks in February 2024.
- **Its plan of June 27, 2025** says that the office "is in the process of updating the SSR protocol with a formalized sampling methodology". The expected day was June 30, 2026.

On the sample, the auditors write that they "were unable to confirm whether OFA followed a sampling selection criteria" or to judge whether the method was reasonable (page 11).

## What speaks against a big reading

- **Other investigations exist.** No Safe Systems Review doesn't mean that nobody looked into a death. The department writes that the same office investigates all deaths of children who had recent contact with child protective services or were in the department's care (report of June 2025, page 215). Police, medical examiners and local review teams have their own work.
- **These are not 143 deaths from abuse.** The criteria ask about recent contact with the child welfare system, not about the cause of death.
- **The auditors' overall grade was "Sufficient, with exceptions"** (page 9). In the reviews they tested, everybody who should take part did.
- **The department counts differently.** For 2023 it has published two sets of numbers, and neither is tied to the audit's:

| Year | Alerts of child deaths | Reviews | Department report |
|---|---|---|---|
| 2023 | 353 | 65 | June 2024 |
| 2023 | 336 | 46 | June 2025 |
| 2024 | 339 | 25 | June 2025, "as of this date", more to come |

More in `LIMITS.md`.

## Sources

1. Michigan Office of the Auditor General, "Office of Family Advocate", report 491-2201-24, April 10, 2025: https://audgen.michigan.gov/wp-content/uploads/2025/04/r491220124-186329.pdf
2. Michigan Department of Health and Human Services, "Office of Family Advocate (491-2201-24), Department Final Corrective Action Plan", June 27, 2025, pages 2 and 3: https://audgen.michigan.gov/wp-content/uploads/2026/12/491-2201-24-Office-of-Family-Advocate-CAP-Final.pdf
3. Michigan Department of Health and Human Services, "Child and Family Services Plan 2020 - 2024 Final Report", June 2024, attachment D, page 41: https://www.michigan.gov/mdhhs/-/media/Project/Websites/mdhhs/Inside-MDHHS/State-Plans-and-Amendments/CFSP_Annual_Progress_and_Services_Report_2025.pdf?rev=43a1b6a37f27416d95beacc7b9571026&hash=26F825B512A41D8D65FA8C3D2D4667F9
4. Michigan Department of Health and Human Services, "Annual Progress and Services Report 2026", June 2025, page 215 and attachment D, page 39: https://www.michigan.gov/mdhhs/-/media/Project/Websites/mdhhs/Inside-MDHHS/State-Plans-and-Amendments/CFSP_Annual_Progress_and_Services_Report_2026.pdf?rev=fd42cb3ce3c8495b9dce1213d82e5478&hash=EAB84C31B43921CDB11C8D5062D0B1D9

Checksums and days: `sources.tsv`. The passages, word for word with their pages: `sources/passages.tsv`.

## How to check

`python3 build/count.py --check` takes the numbers out of the passages again, compares them with the tables and with this page, and stops on any changed digit. To test the passages themselves, open the audit at pages 1, 8 to 12, 18 and 20, or make a text of it (`pdftotext -raw`) and run `python3 build/count.py --check audit=FILE`. `python3 build/draw.py` draws the cards (needs Pillow).
