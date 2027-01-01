# Medicaid paid health plans an estimated $207.5 million for people who had already died

**For the months from July 2021 through June 2022, Medicaid agencies paid health plans an estimated $207,501,380 to cover people who had died before the month began. $138,645,710 of it was federal money. What the agencies had recovered before the auditors asked is not in that number. The estimate comes from the Office of Inspector General of the U.S. Department of Health and Human Services, in an audit issued on December 22, 2025.**

![The estimate, $207,501,380, and the sentence of the audit that states it](CARD.png)

## The estimate
| | Total | Federal share |
|---|---|---|
| Estimate | $207,501,380 | $138,645,710 |
| 90 percent range, lower end | $170,890,166 | $113,597,808 |
| 90 percent range, upper end | $244,112,594 | $163,693,612 |

About 67 percent of the estimate is federal money. It covers 35 states, Puerto Rico and Washington, DC.

## The 100 payments behind it
![Of 100 flagged payments 99 were for people who had died: 49 not recovered when the auditors asked, 50 already recovered, one death not confirmed](CARD_2.png)

The auditors matched Medicaid's payment records with Social Security's death file. That flagged 409,862 payments of $50 or more, $408,465,511 in all. From these they drew 100 at random, in three bands by size.

| What became of the 100 | Payments | Dollars |
|---|---|---|
| Dead before the month, recovered before the auditors sent their list | 50 | not given in the audit |
| Dead before the month, recovered after that | 5 | $6,144 |
| Dead before the month, no recovery reported | 44 | $67,895 |
| Death could not be confirmed | 1 | not given in the audit |

The estimate is projected from the 49 payments in the second and third rows, $74,039 in all.

## Why the 49 were paid
| Reason given by the Medicaid agencies | Payments | Dollars |
|---|---|---|
| Their sources of death data did not have the date of death | 29 | $25,068 |
| The date was available elsewhere, but not in their Medicaid system | 14 | $36,928 |
| Their system had the right date, but eligibility was not updated | 4 | $4,936 |
| Their system had a later date of death than Social Security | 2 | $7,107 |

All 49 deaths were in Social Security's death file, and the auditors checked each date in the Treasury's Do Not Pay system or in Accurint, a commercial database of records. Social Security can give the full file to states under a data exchange agreement.

## What it means in plain words
- **A fixed monthly payment.** A Medicaid agency pays a health plan a set sum for each member and month. The audit puts it this way: "The State makes the payment regardless of whether the enrollee receives services during the period covered by the payment" (page 2).
- **Who paid whom.** Medicaid agencies paid, health plans received. The money went to the plans, not to the people who had died.
- **Dead before the month.** The month in which somebody died is not counted. Only later months are.

## One case, from an earlier audit in Colorado
A Medicaid member in Colorado died in November 2017, by the state's vital statistics and other sources. The state made payments for that member until January 2019. Then it took the member off the rolls "because that individual did not provide verification of Medicaid eligibility" (Colorado audit, page 7). The state's review in 2021 missed the case, because the member was off the rolls by then. It is one case out of a sample, from the years before the national estimate.

## Earlier audits
The national audit lists 18 audits since 2016 on the same kind of payment, about $289 million in all ($202 million federal). 13 of them were issued before July 2021: Florida, Texas, Tennessee, Wisconsin, Ohio, California, Georgia, Illinois, Minnesota, Indiana, Michigan, New York and North Carolina. These audits cover two to six years each, so their sum is not a yearly number and does not belong on top of the estimate.

## What the other side says
- **The Centers for Medicare & Medicaid Services**, the federal office over Medicaid, agreed to give the states the matched records so that they can recover the money. It pointed to its own audits in 2022, 2023 and 2024 and to guidance of April 25, 2024 on death records.
- **A new check.** Public Law 119-21 of July 4, 2025 requires states to check Social Security's death file at least every quarter from January 1, 2027. The federal office asked for the second recommendation, on putting that check in place, to be closed because it already planned to work with the states.
- **Where it stood on December 15, 2026:** the first recommendation closed as implemented on July 21, 2026, the second open. The federal office agreed with both.
- **Colorado** called the audit work inadequate, because the auditors had not done "outreach to presumed deceased members" themselves. It also said that it can't take money back from providers that have closed or from health plans whose contracts prohibit it, and that it now takes such payments back automatically. The auditors answered that independent death records had confirmed the deaths.

## What speaks against a big reading
- **Half of it had been caught.** Agencies had recovered 50 of the 99 payments before the auditors asked. The estimate is what was left, and some of it has been recovered since or may still be.
- **It is an estimate** from 100 payments. The 90 percent range runs from $170.9 million to $244.1 million.
- **99 of 100 is no error rate for Medicaid.** The 100 came out of payments that a match with death records had already flagged.
- **It shows no fraud and no intent,** by a plan or by an agency.
- **One year only.** It says nothing on whether such payments have gone up or down.

More in `LIMITS.md`.

## Sources
- HHS Office of Inspector General, Medicaid Agencies Made Millions in Unallowable Capitation Payments to Managed Care Organizations on Behalf of Deceased Enrollees, A-04-23-09010, December 22, 2025: https://oig.hhs.gov/documents/audit/11433/A-04-23-09010.pdf
- HHS Office of Inspector General, Colorado Made Capitation Payments to Managed Care Organizations After Enrollees' Deaths, A-07-21-05132, February 14, 2025: https://oig.hhs.gov/documents/audit/10197/A-07-21-05132.pdf
- HHS Office of Inspector General, Recommendations Tracker, updated December 15, 2026: https://oig.hhs.gov/reports/recommendations/tracker/?view-mode=report-grouped&search=A-04-23-09010&hhs-agency=all#results

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again from the rows in `sources/`, projects the estimate again from the three size bands and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). The sentences quoted here are in `sources/passages.tsv` with their pages.
