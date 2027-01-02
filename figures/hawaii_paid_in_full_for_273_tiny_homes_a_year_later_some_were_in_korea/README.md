# Hawaii paid in full for 273 tiny homes. A year later, some were in Korea.

**In January 2023, Hawaii's governor declared an emergency on homelessness and suspended the state's purchasing law. In June 2024, the state's office on homelessness signed a contract for 273 tiny homes: design, build, transport and deliver them, for $5.86 million. It paid in full on October 11, 2024, ten days after the deadline had been moved by six months. In October 2025, the official who runs the office told the state auditor that some of the homes were in a yard on Oahu and others in Korea. He considered that to have met the delivery terms.**

![Hawaii paid in full. A year later, some homes were in Korea. 273 tiny homes, paid in full on October 11, 2024, above the passage from page 26 of the state auditor's report](CARD.png)

Everything here comes from one report: Hawaii Office of the Auditor, Report No. 26-11, October 2026. Pages are the report's printed pages.

## The 273 homes

| Day | What happened | Page |
|---|---|---:|
| June 25, 2024 | Contract signed: 273 tiny homes, $5,860,082 | 26, 6 |
| September 30, 2024 | First deadline | 26 |
| October 1, 2024 | Deadline moved by six months, to March 31, 2025 | 26 |
| October 11, 2024 | Paid in full | 26 |
| March 31, 2025 | Second deadline | 26 |
| October 2025 | The coordinator on homelessness is interviewed by the auditor | 26 |

The auditor's words on that interview:

> "Initially, he said, '[w]e have all of those units,' but later corrected himself by saying, 'we have most of those units.' According to the Coordinator, some of the units were stored at a base yard on O'ahu and others were in Korea, which he considered to have met the contract requirement that the units be transported and delivered to State-designated sites."

**Who pays for the trip?** The contract's price included transport and delivery. The auditor writes: "The contract was not amended to reduce the not-to-exceed amount to account for the savings in transportation and delivery costs that the State apparently agreed to assume, including the cost to ship the units from Korea, import fees and tariffs, and charges to transport the units from the harbor." (page 26).

## What the emergency switched off

A purchasing law makes a state ask for offers, so that other companies may bid. The governor said in January 2023: "as long as we're in a housing crisis, we'll treat it like an emergency." His proclamation suspended the State Procurement Code and other rules, to get housing built faster. By July 10, 2026, there were 24 such proclamations (page 3).

With that power, the office chose one nonprofit, HomeAid Hawaii, for planning, and then gave it no-bid contracts to develop projects, "as well as a contract to design, build, transport, and deliver 273 tiny homes" (page 2).

Who chose it, and why? The auditor writes: "The conflicting accounts and absence of contemporaneous documentation left us unable to determine who selected or approved HomeAid as the State's kauhale planner and principal contractor – or why" (page 45). "Kauhale" are villages of small homes.

## What was paid, and what it cost

![Hawaii paid over $726,000 more than its contractor said it spent: $5.86 million paid, about $5.13 million in costs reported](CARD_2.png)

| | Dollars | Page |
|---|---:|---:|
| Paid by the state | 5,860,082 | 6, 26 |
| Costs in HomeAid's closeout report | about 5.13 million | 26 |
| Difference, as the report prints it | more than 726,000 | 26 |

"SOHHS's records contain no evidence of any repayment or credit of that amount from HomeAid" (page 26). SOHHS is the Statewide Office on Homelessness and Housing Solutions.

Across the payment requests that the auditor tested, the office approved every one. The auditor counts more than $13.7 million paid without an adequate check of whether the state owed it (page 2).

## The nonprofit

| Year | Employees | Revenue |
|---|---:|---:|
| 2022 | 1 | $235,338 |
| 2023 | 3 | $2.2 million |
| 2024 | 13 | $142,926,278 |

Pages 46 to 48. Almost all of the 2024 revenue came from State contracts. **That includes a contract of $113 million for housing after the Maui fire.** It came from another office and is no part of the homelessness program or of this audit (pages 47 and 49). So the homelessness emergency did not bring the nonprofit $143 million.

## What the other side says

The office answered on October 2, 2026 (pages 59 to 71):

- The program has added 896 beds at 26 places and served more than 2,900 people. Most of them moved on to permanent housing, group homes or family.
- HomeAid has developed 292 tiny homes at established sites.
- The count of people without shelter fell from 4,042 in 2024 to 3,513 in 2026, by 13.1 percent. The office adds that this count can't by itself show what the program did.
- It accepts all 11 recommendations, will check payments more strictly and will recover amounts that were not owed.

The coordinator told the auditor that no other nonprofit in Hawaii develops and builds projects for homeless people (page 46). The office's answer doesn't mention Korea.

## What speaks against a big reading

- **The homes were shipped from Korea.** Homes that were in Korea had not yet been sent; nothing says that they were lost.
- **"Most of those units" had come**, by the coordinator's account.
- **The report doesn't say how many were in Korea**, or where they are now.
- **The coordinator took the job in early 2025**, after the payment of October 2024.
- **The people without shelter are fewer than before:** 4,042 in 2024, 3,513 in 2026. In 2022 it was 3,743.
- **Some of the $13.7 million may prove to be owed**, the auditor says, if papers turn up that support it (page 50).
- **The report names no crime.**

More in `LIMITS.md`.

## Files and how to check

- `tables/`: the days, the money, the nonprofit by year, the people without shelter by year.
- `sources/numbers.tsv` and `sources/quotations.tsv`: every number and quotation with its page. `sources/audit_page_26_passage.png`: the passage on the card. `sources/marked_words.tsv`: the words marked in yellow.
- `python3 build/count.py --check` makes the tables again and stops on a changed digit. With the report saved as text (`pdftotext 26-11.pdf report.txt`), `python3 build/count.py --check report=report.txt` finds every number and quotation on its page.
- `python3 build/draw.py` draws both cards (needs Pillow).

## Source

Hawaii Office of the Auditor, "Audit of the Statewide Office on Homelessness and Housing Solutions' Administration of the Kauhale Initiative", Report No. 26-11, October 2026: https://files.hawaii.gov/auditor/Reports/2026/26-11.pdf
