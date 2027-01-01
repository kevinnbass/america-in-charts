# FEMA took a $1.1 billion COVID estimate backed by one sheet of paper

**The first cost estimate for one state's COVID medical staffing project came to about $1.1 billion. The inspectors of the Department of Homeland Security write that it "was supported by one sheet of paper with no itemized costs". FEMA, the federal disaster agency, first set aside $853,255,368 for the project, on September 29, 2020. By December 27, 2021, after later estimates, it had set aside $9,553,782,360.**

![The inspectors' sentence on the first cost estimate, with the words "one sheet of paper with no itemized costs" marked; FEMA's policy, which wanted unit costs and not a lump sum; $853 million first set aside on September 29, 2020](CARD.png)

## Every step

| Version | Day | Change | Set aside after it |
|---|---|---:|---:|
| 0 | September 29, 2020 | $853,255,368 | $853,255,368 |
| 1 | October 21, 2020 | $0 | $853,255,368 |
| 2 | January 28, 2021 | $2,542,357,177 | $3,395,612,545 |
| 3 | March 31, 2021 | $1,131,870,849 | $4,527,483,394 |
| 4 | May 28, 2021 | $2,706,758,485 | $7,234,241,879 |
| 5 | December 27, 2021 | $2,319,540,481 | $9,553,782,360 |
| 6 | January 4, 2022 | $0 | $9,553,782,360 |
| 7 | March 15, 2022 | $0 | $9,553,782,360 |
| 8 | November 30, 2022 | $0 | $9,553,782,360 |
| 9 | April 21, 2023 | -$500,000,000 | $9,053,782,360 |

Table 1 of the report, printed page 4. The last column is added up here; it meets the report's own subtotal and total. Dollars of each day, not adjusted for prices.

![Money that FEMA had set aside for the project after each step: $853 million on September 29, 2020, $9.55 billion on December 27, 2021, and $9.05 billion after a cut of $500 million on April 21, 2023](CARD_2.png)

## The other numbers

| What | Number | Printed page |
|---|---|---|
| Places the project was first meant for | 236 health care facilities in one state | 3 |
| Set aside beyond what had been spent, April 2023 | at least $1.5 billion | 3 |
| Drawn by the state, April 2024 | about $8.1 billion | 7 |
| Not yet drawn, April 2024 | about $1 billion | 3 |
| Payment checks finished, April 2024 | 0 percent | 7 |
| Questioned by FEMA itself in its first look at $1.3 billion, March 2024 | $255 million | 7 |
| Payments that FEMA later said it had tested | 42 payments, $7.095 billion | 19, 22 |
| Of these, found proper by FEMA | $7.027 billion, 99 percent | 19, 22 |
| Status of the audit that the inspectors asked for, April 2026 | "Open and Unresolved" | 22 of the 2026 report |

## What it means in plain words

- **An estimate isn't a bill.** The $1.1 billion is what the work was expected to cost at first. It isn't a payment.
- **Set aside isn't spent.** FEMA's word is "obligated": the money is promised to the project, and the state draws it as it is needed.
- **What FEMA's policy asked for:** an estimate by a licensed engineer or another estimating professional, "based on the unit costs for each component of the scope of work and not on a lump sum amount".
- **Who made the estimate:** FEMA officials told the inspectors that they relied on the organization to which the state passed the money. The report gives no name and no date for the sheet.
- **The sheet belongs to the first estimate only.** Of the later ones the report says that they "did not contain sufficient information to validate actual costs incurred from the previous obligations".
- **The disaster fund.** In August 2023 FEMA paused new money that wasn't essential for saving or sustaining lives, and named the fund's low balance as the reason. The inspectors write that money left unused for long periods "may have contributed" to it.

## What the other side says

FEMA's answer of September 20, 2024 is printed in the report:

- There was little to compare prices with in 2020. The inspectors say the same: "FEMA initially had limited historical data to reference."
- "Actual expenditures during the height of pandemic averaged over $430 million per month, which was in line with the original estimates."
- The money came in five steps because each was quickly used up.
- "Based on its testing of 36 disbursements for FYs 2021 and 2022, totaling $6.854 billion, FEMA validated $6.786 billion, or 99 percent of assessed disbursement dollar value as proper." Six more payments, $241 million, were all found proper.
- A major factor in the cut of $500 million was that there were fewer COVID cases. The inspectors answer that FEMA gave them nothing to support this.

## What speaks against a big reading

- **The money reached those it was meant for.** The inspectors write that the recipients they reviewed "received Federal funds as intended".
- **The inspectors call no payment on this project ineligible.** They questioned all $8.1 billion because its eligibility wasn't settled, and their table has $0 under "ineligible".
- **FEMA's later test came out at 99 percent.** The inspectors did not verify it; their fieldwork ended on March 31, 2024.
- **It is one project, picked for its size,** about 14 percent of the $69 billion that FEMA had set aside for COVID emergency work by the end of fiscal year 2023. It says nothing about the average project.
- **A short estimate isn't a wrong one.** The first $853 million was used up within months.

More in `LIMITS.md`.

## Sources

1. Department of Homeland Security, Office of Inspector General, "FEMA's Insufficient Oversight of COVID-19 Emergency Protective Measures Grants Led to Over $8.1 Billion in Questioned Costs and $1.5 Billion in Over-obligated Funds", OIG-25-13, January 30, 2025: https://www.oig.dhs.gov/sites/default/files/assets/2025-01/OIG-25-13-Jan25.pdf
2. Department of Homeland Security, Office of Inspector General, "FEMA Pandemic Response: $13 Billion Wasted and Rife with Fraud Underscores Need for Stronger Controls in Future", OIG-26-11, June 24, 2026: https://www.oig.dhs.gov/sites/default/files/assets/2026-06/OIG-26-11-Jun26.pdf

Days and checksums: `sources.tsv`. The passages word for word, with their pages: `tables/3_passages.tsv`.

## How to check

`python3 build/count.py --check` makes the three tables again from `sources/`, adds up the steps, compares them with the totals that the report prints, and stops on a changed digit. With `oig_25_13=FILE` and `oig_26_11=FILE` it also looks up the quotations in the text of the reports. FEMA's answer is printed as pictures: read printed pages 18, 19 and 22 by eye. `python3 build/draw.py` draws both cards (needs Pillow).
