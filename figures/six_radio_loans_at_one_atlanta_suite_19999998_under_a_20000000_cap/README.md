# Six radio companies, one Atlanta suite: $2 under the $20 million cap

**In March 2021, six radio companies that list one office suite in Atlanta got $19,999,998 in loans of the Paycheck Protection Program. The limit for one corporate group was $20,000,000. In October 2021 all six loans were forgiven.**

![Six loans set end to end, from zero to $19,999,998, against the limit of $20,000,000 for one corporate group](CARD.png)

| Borrower | Paid out | Loan | Employees listed | Forgiven on | Amount forgiven |
|---|---|---|---|---|---|
| Cumulus Broadcasting LLC | 2021-03-25 | $9,822,232 | 500 | 2021-10-14 | $9,874,617.24 |
| CMP Susquehanna LLC | 2021-03-25 | $8,496,322 | 500 | 2021-10-20 | $8,543,051.77 |
| San Francisco Radio Assets LLC | 2021-03-20 | $784,172 | 69 | 2021-10-06 | $788,201.77 |
| Chicago FM Radio Assets LLC | 2021-03-20 | $420,860 | 36 | 2021-10-06 | $423,081.21 |
| Chicago Radio Assets LLC | 2021-03-20 | $253,050 | 22 | 2021-10-06 | $254,385.54 |
| DC Radio Assets LLC | 2021-03-20 | $223,362 | 14 | 2021-10-06 | $224,540.85 |
| **All six** | | **$19,999,998** | 1,141 | | **$20,107,878.38** |
| **Limit for one corporate group** | | **$20,000,000** | | | |

All six list 3280 Peachtree Road NW, Suite 2200, Atlanta, and Fifth Third Bank as the lender. All six are first loans, coded as radio stations.

## What it means
The Paycheck Protection Program was the pandemic loan program of the Small Business Administration. Banks made the loans, the government stood behind them, and a loan could be forgiven, so that the borrower didn't have to pay it back.

The rule of January 14, 2021 said that businesses in a single corporate group "shall in no event receive more than $20,000,000 of PPP loans in the aggregate". A group means companies that are majority owned, directly or indirectly, by a common parent.

Cumulus Media, which then owned 406 radio stations, wrote in its annual report for 2021 that certain subsidiaries got $20.0 million in these loans from Fifth Third Bank in the first half of 2021, and that they were forgiven in October 2021. Its business address in that filing is 3280 Peachtree Road NW, Suite 2300, in the same building. This is the company's own account of its loans. It is not a second $20 million to be added.

## How big is small?
![The size line for a small radio company, $41.5 million a year, beside the revenue of Cumulus Media: $816 million in 2020 and $916 million in 2021](CARD_2.png)

In the size table of the Small Business Administration that was in force in March 2021, a radio station business was small up to $41.5 million in average yearly receipts, subsidiaries and affiliates included. Cumulus Media had revenue of $816.2 million in 2020 and $916.5 million in 2021.

## Beside the other radio loans
| Year | First loans to radio stations, $150,000 and more | Together | The six loans' share |
|---|---|---|---|
| 2020 | 355 | $165.3 million | 0% |
| 2021 | 62 | $62.9 million | 31.8% |
| Both years | 417 | $228.2 million | 8.8% |

## What the other side says
- **Congress let them in.** Under the Economic Aid Act of December 2020, a news or radio business with more than one location could qualify if it had no more than 500 employees at each location. It had to certify that the money would support local or emergency information. Being larger than the size table was no bar.
- **The sum is within the limit.** $19,999,998 is less than $20,000,000.
- **Forgiveness was part of the program.** It could cover the loan and the interest. The $107,880.38 above the loans is no breach of the limit, which is about the loans.

## What speaks against a big reading
- The loan file doesn't name owners. One address and one bank don't prove that one parent had the majority of all six, and the filing of Cumulus Media doesn't name the six loans.
- Nothing in these papers says how the sum came about, or that anybody aimed at the limit.
- The six loans are 8.8% of the first loans to radio stations in both years together, and loans under $150,000 aren't in that sum.
- More in `LIMITS.md`.

## Sources
- **The loans:** Small Business Administration, Paycheck Protection Program (PPP) FOIA, loans of $150,000 and more, last modified October 21, 2024: https://data.sba.gov/dataset/ppp-foia
- **The limit and the rule for radio groups:** Federal Register, January 14, 2021, pp. 3696, 3699, 3702 and 3706: https://www.govinfo.gov/content/pkg/FR-2021-01-14/pdf/2021-00451.pdf
- **Cumulus Media:** annual report for 2021 (Form 10-K), filed February 23, 2022, filing 0001058623-22-000028, in the Financial Statement and Notes data: https://www.sec.gov/files/dera/data/financial-statement-notes-data-sets/2022q1_notes.zip
- **What counts as small:** Small Business Administration, Table of Small Business Size Standards, August 19, 2019, row 788: https://data.sba.gov/sites/default/files/distribution/SBA-GCBD-2014-08-001/sba-table-of-size-standards_effective-august-19-2019_v0.xlsx

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` adds the loans again from the rows in `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: in the official loan file, the six loans stand in rows 265939, 265953, 269682, 273946, 280335 and 282571, with the heading as row 1.
