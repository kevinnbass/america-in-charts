# Medicaid billed the dead. In 2019 it got back half a cent per dollar.

**In fiscal 2019 the states collected $733.4 million from the estates of dead Medicaid patients. Medicaid spent at least $133.1 billion on long-term care that year. That is 0.55%, about half a cent for every dollar.**

![The words "They call it the 'vulture bill.'" cut out of a federal report of 1988, over two bars to scale: $133 billion paid by Medicaid for long-term care in fiscal 2019, $0.7 billion collected from the estates of the dead](CARD.png)

| Fiscal year | Medicaid's long-term care spending | Collected from estates | Share |
|---|---|---|---|
| 2015 | $117.9 billion | $622.3 million | 0.53% |
| 2016 | $122.1 billion | $646.5 million | 0.53% |
| 2017 | $122.0 billion | $754.5 million | 0.62% |
| 2018 | $128.1 billion | $723.9 million | 0.56% |
| 2019 | $133.1 billion | $733.4 million | 0.55% |

Federal and state money together, in dollars of each year. The spending is what Medicaid paid for care directly (fee for service). Care paid through managed care plans is not in it, so the true share is lower. Every state for 2019: `tables/2_by_state_2019.tsv`.

## What happened, in order
| When | What | Where it is written |
|---|---|---|
| 1988 | Michigan's Medicaid staff to federal inspectors: "The legislature refuses to pass it. They call it the 'vulture bill.'" | HHS inspector general, page 44 |
| 1988 | Oregon, ranked first of the 22 states that collected, had taken mobile homes, rings, watches "and even a gold mine" for its claims, and $5,000 worth of advertising pens from one estate | pages 30, 37 and 38 |
| 1988 | Utah: "We only recoup from the naive and uninformed." | pages 13 and 14 |
| 1988 | The inspectors recommend: "Make estate recovery programs mandatory" | page 52 |
| August 10, 1993 | Public Law 103-66 is signed: every state "shall seek adjustment or recovery" | section 13612 |
| 1994 and 1995 | West Virginia passes no such law, is warned that it could lose Medicaid money, then passes it, with an order to its attorney general to sue | 289 F.3d 281, paragraphs 9 and 10; West Virginia Code 9-5-11c(g) |
| 2001 and 2002 | West Virginia loses in two courts | 132 F. Supp. 2d 437; 289 F.3d 281 |
| 2007 and 2011 | Michigan passes its law and begins on July 1, 2011 | In re Rasmer Estate, syllabus |
| March 2021 | Congress's advisers on Medicaid (MACPAC) recommend that each state may decide | MACPAC, page 93 |

The exact words, each with its page and address: `tables/3_what_the_papers_say.tsv`.

## How it works
Medicaid usually doesn't count the home while the patient lives. After the death, the state must claim from the estate what Medicaid paid for nursing home care, care at home, and the hospital and drug bills that go with them, if the patient was 55 or older. What was given away more than five years before the application isn't held against the applicant. So a family that plans early can legally protect a house, and a family that learns of it late can't.

![Utah's words of 1988, "We only recoup from the naive and uninformed", marked on the page, over the sentence of MACPAC of March 2021: "estate recovery likely only occurs for those without the resources and awareness to avoid it through estate planning"](CARD_2.png)

## What the other side says
- **It is fair to the taxpayer.** Medicaid pays although the patient owns a house. The report of 1988: "the issue is enrichment of nonneedy adult heirs, not denial of care to the elderly" (page 48).
- **The family is protected first.** Nothing may be collected while a husband or wife lives, or a child under 21, or a blind or disabled child. States must waive the claim in cases of undue hardship. Heirs don't owe it from their own money.
- **Applicants are told** of it before they accept the care (289 F.3d 281, paragraph 5). People who spoke to MACPAC doubted that many read or understand it (page 92).
- **Some states wanted it.** Seven asked in 1988 that it be made mandatory (page 44).
- **Ending the duty costs money:** $1 billion to $5 billion of federal spending from 2021 to 2030, by the Congressional Budget Office's estimate (MACPAC, page 94).

## What speaks against a big reading
- $733 million is a lot of money, and it pays for care. The half cent is its share of the spending, not the cost of collecting it.
- The collections of 2019 come from care paid in many earlier years. The share compares two sums of one year.
- "Mostly small estates" and "likely" are MACPAC's reading of a survey of ten states and of interviews, not a count of all families.
- Who paid a lawyer and who didn't is not in any table here.
- A bill to end the duty, H.R. 6951, was introduced in the House on January 6, 2026, by Representative Schakowsky and 19 others: https://www.govinfo.gov/content/pkg/BILLS-119hr6951ih/html/BILLS-119hr6951ih.htm

More in `LIMITS.md`.

## Sources
- **The sums:** MACPAC, Report to Congress, March 2021, chapter 3, table 3E-1: https://www.macpac.gov/wp-content/uploads/2021/03/Chapter-3-Medicaid-Estate-Recovery-Improving-Policy-and-Promoting-Equity.pdf
- **1988:** HHS Office of Inspector General, Medicaid Estate Recoveries, OAI-09-86-00078: https://oig.hhs.gov/documents/evaluation/1398/OAI-09-86-00078-Complete%20Report.pdf
- **The order:** Public Law 103-66, section 13612: https://www.govinfo.gov/content/pkg/BILLS-103hr2264enr/html/BILLS-103hr2264enr.htm
- **The code of 2024:** 42 U.S.C. 1396p: https://www.govinfo.gov/content/pkg/USCODE-2024-title42/html/USCODE-2024-title42-chap7-subchapXIX-sec1396p.htm

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` adds up the 51 rows of the table again and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: the line "Total" of table 3E-1 is on page 118 of the MACPAC report, and the scans of the pages of 1988 are in `sources/`.
