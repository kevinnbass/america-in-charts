# New York State bought 247,343 medical items for COVID. Three went out during the emergency

**As of November 2020, New York State had bought 247,343 pieces of medical equipment for COVID-19, at a cost of $452.8 million. By the state Health Department's records, three of them were sent out during the public health emergency. Another 321 went out from the stock that the state had owned before COVID. The numbers are from an audit by the New York State Comptroller, published April 11, 2025.**

![247,343 dots, one for each medical item that New York State bought for COVID-19, and three dots for the items sent out during the emergency](CARD.png)

| Stock | Items owned | Already out before COVID | Sent out during the emergency |
|---|---|---|---|
| Owned before COVID | 4,841 | 1,046 | 321 |
| Bought during COVID, as of November 2020 | 247,343 |  | 3 |
| Donated or from the federal government | 51 |  | 0 |
| All | 252,235 | 1,046 | 324 |

Audit, pages 2, 11, 13 and 16. The same in `tables/1_bought_and_sent_out.tsv`.

## What it means in plain words
- **Medical items** here are equipment that is used again and again: "Purchases included pulse oximeters, oxygen tanks, infusion pumps, oxygen concentrators, BiPAP/CPAP machines, ventilators, and X-ray machines." A pulse oximeter measures the oxygen in the blood. Masks and gloves are not in the count.
- **Sent out** means lent to a hospital or another medical facility that asked. The state keeps the equipment and can call it back. The audit's term is "forward deployed".
- **The rest** is 247,340 items. The audit calls them "still unused in boxes at warehouses, for which the State continues to incur contracted warehouse management costs".

## Old stock and new stock
![Of 324 items sent out during the emergency, 321 came from stock owned before COVID and 3 from the 247,343 items bought for COVID](CARD_2.png)

## Who decided
- The Health Department says that it didn't decide: "DOH was not involved in decisions to order supplies and Durable Medical Equipment (DME) during the onset of the COVID-19 pandemic." (DOH is the Health Department.)
- "According to DOH officials, the former Executive Chamber ultimately dictated the DME and quantities to be procured early in the pandemic." The Executive Chamber is the governor's office.
- "OGS officials stated McKinsey was responsible for projecting the quantity of DME the State would need to respond to COVID-19." OGS is the state's purchasing office, McKinsey a consulting firm.

These are statements of the two agencies to the auditors. The original list of recommended amounts was not available to the audit.

## After the emergency
| When | What | Number |
|---|---|---|
| December 2021 | Medical facilities surveyed | 829 |
| December 2021 | Facilities that answered | 546 |
| December 2021 | Items in which the answers showed interest | 24,585 |
| August 2023 and February 2024 | Items sent to two facilities that had answered | 4 |
| May 2021 to January 2022 | Items a committee named to be kept | 51,140 |
| 2024 | Items beyond that, without a strategic plan | 198,430 |
| December 2024 | Items recommended for scheduled upkeep | 4,468 |
| December 2024 | Of these, past due | 4,036 |

Audit, pages 15, 16 and 20. The same in `tables/2_after_the_emergency.tsv`.

## What the other side says
- **Nobody knew how bad it would get.** The audit itself says that "those involved in procuring DME were most likely under a great deal of pressure to secure medical equipment for the people of New York".
- **The law.** The Health Department said that section 167 of the State Finance Law keeps it from giving surplus equipment to facilities.
- **The department's answer of October 8, 2025:** "DOH has confidence in its utilization of surplus DME." And: "The Medical Emergency Response Cache (MERC) Medical Workgroup has identified several entities that could benefit from this surplus DME, and the group is currently working to ascertain need while ensuring compliance with State Finance Law and OGS rules."
- **The purchasing office's answer of September 4, 2025:** a group is to write guidance for buying in declared emergencies. "The workgroup had its first meeting on August 18, 2025."

## What speaks against a big reading
- **It is an emergency reserve.** Equipment that stays in reserve because the worst didn't come is not by itself a mistake. The audit doesn't say how many items would have been right.
- **Small and large things are counted alike.** An oxygen meter and a ventilator are one item each. The audit gives no number of each kind.
- **Three is what the records show.** They may miss something: 12 pulse oximeters were not in their place, and the department said that they may have been used without being recorded. The auditors found that reasonable.
- **247,340 is a subtraction,** bought less sent out, not a count of boxes. The auditors checked 4,728 items in five warehouses, and most were where they should be.
- **Interest is not an order.** The 24,585 items are what facilities said they were interested in.
- **Other goods did move.** Officials estimated that at the height of the pandemic as many as 12 trucks a day arrived with equipment and protective goods, and 10 delivered across the state (audit, page 13). What was on them isn't in these numbers.
- **The state of things is that of 2024 and 2025.** The audit covers January 2020 through June 2024. The department's answer of October 2025 gives no new count.

More in `LIMITS.md`.

## Sources
1. Office of the New York State Comptroller, "State Public Health Emergency Medical Stockpile", audit 2023-S-14, April 11, 2025: https://www.osc.ny.gov/files/state-agencies/audits/pdf/sga-2025-23s14.pdf
2. New York State Department of Health, comments on the final audit report, October 8, 2025: https://www.osc.ny.gov/files/state-agencies/audits/pdf/sga-2025-23s14-dohresponse.pdf
3. New York State Office of General Services, corrective action plan, September 4, 2025: https://www.osc.ny.gov/files/state-agencies/audits/pdf/sga-2025-23s14-ogsresponse.pdf

Days and checksums: `sources.tsv`. The passages word for word, with page: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` counts everything again from the audit's two tables and its passages and stops on any changed number. With `audit=FILE` it also compares the passages with a text of the audit that you made yourself. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
