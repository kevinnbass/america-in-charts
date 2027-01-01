# Women 25 to 29 who had never given birth: 31% in 1976, 63% in 2024

**In 1976, 31% of American women 25 to 29 had never given birth. In 2024 it was 63%. At 30 to 34 it went from 16% to 40%.**

![Women 25 to 29 who had never given birth rose from 31% in 1976 to 63% in 2024, passing half between the surveys of 2014 and 2016](CARD.png)

| Women who had never given birth | 1976 | 1990 | 2012 | 2014 | 2016 | 2024 |
|---|---|---|---|---|---|---|
| 25 to 29 | 30.8% | 42.1% | 49.4% | 49.6% | 53.8% | 63.0% |
| 30 to 34 | 15.6% | 25.7% | 28.2% | 28.9% | 30.8% | 40.3% |
| 35 to 39 | 10.5% | 17.7% | 17.2% | 18.5% | 18.5% | 23.2% |
| 40 to 44 | 10.2% | 16.0% | 15.1% | 15.3% | 14.4% | 18.8% |
| 45 to 50 | not asked | not asked | 16.8% | 16.7% | 17.1% | 14.9% |

All 28 surveys: `tables/1_never_given_birth_by_age.tsv`.

![Women who had never given birth by age, 1976 and 2024: 31 and 63 percent at 25 to 29, 16 and 40 at 30 to 34, 11 and 23 at 35 to 39, 10 and 19 at 40 to 44](CARD_2.png)

## What comes before the first baby
| | 1976 | Newest |
|---|---|---|
| Median price of a new house | $44,200 | $417,400 (2025) |
| Median income, household headed by somebody 25 to 34 | $14,000 | $94,880 (2025) |
| The house in years of that income | 3.2 | 4.4 (2025) |
| Tuition and fees, public four-year college, in 2023-24 dollars | $3,252 (1976-77) | $9,872 (2023-24) |
| Median age at first marriage, women | 21.3 | 28.6 (2026) |

Every year: `tables/2` to `tables/4`. These stand beside the births. They don't prove the cause.

## Sources
- U.S. Census Bureau, Current Population Survey, June supplement, historical table H1, released August 25, 2025. The newest one.
- Second count for 2024: table 2 of the 2024 detailed tables, 10,743,000 women and 3,970,000 mothers.
- Second count for 1976: the report printed in 1977 (P-20, No. 308, tables 18 to 20). Married and single women put together give 30.7%.
- House prices, household income and age at first marriage: U.S. Census Bureau. Tuition: U.S. Department of Education.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` makes the tables again from `sources/`, compares them and tests every number used. It fails when one has changed. `python3 build/draw.py` draws the two cards (needs Pillow).

By hand: open table H1 and read the column "25 to 29 years" for 1976 and 2024.

## What speaks against a big reading
Most women still have children, later. Of women 45 to 50, 14.9% had never given birth in 2024, fewer than the 16.8% of 2012. See `LIMITS.md`.
