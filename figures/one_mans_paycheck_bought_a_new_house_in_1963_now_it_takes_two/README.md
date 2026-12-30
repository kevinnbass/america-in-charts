# One man's paycheck bought a house in 1963. Now it takes two.

In 1963 the median new house cost 3.0 years of the pay of the median man who worked full time. In 2025 it cost 5.8 years of his pay. The pay of a man and a woman together, both full time, still had to cover 3.1 years.

![The price of a new house in years of full-time pay, 1963 to 2025](card_1.png)

| | 1963 | 1971 | 1981 | 2025 |
|---|---|---|---|---|
| Median price of a new house | $18,000 | $25,200 | $68,900 | $417,400 |
| Median pay, man, full time all year | $5,980 | $9,399 | $20,260 | $72,380 |
| Median pay, woman, full time all year | $3,525 | $5,593 | $12,000 | $60,760 |
| Years of pay, one man | 3.0 | 2.7 | 3.4 | 5.8 |
| Years of pay, man and woman together | 1.9 | 1.7 | 2.1 | 3.1 |
| Mortgage rate, 30 years | no survey yet | 7.5% | 16.6% | 6.6% |
| Payment, share of one man's pay | | 18% | 46% | 35% |
| Payment, share of both pays | | 11% | 29% | 19% |

## Two more pictures of the same thing
- `card_2.png`: the monthly payment at each year's mortgage rate, 1971 to 2025, as a share of one man's pay.
- `card_3.png`: home value in years of family income, every state, 1960 and 2025. It rose in 49 of 50 states. Mississippi went from 2.7 to 2.5.

## Is it only that houses got bigger?
Partly. The median new house had 1,650 square feet in 1978, the first year of that table, and 2,194 in 2025.
- The same houses, followed through sales and refinancings by the Federal Housing Finance Agency, cost 11.5 times as much in 2025 as in 1975. A man's full-time pay went up 5.7 times.
- All owned homes, old and new: the median value was 2.2 years of a man's pay in 1960 and 5.1 years in 2025 (2.8 years for a man and a woman together).
- The Census Bureau's price index for new houses of unchanged kind gives the smallest rise: the house of 1963 would cost a man 4.2 years of pay today, not 3.0.

## The first-time buyer
Median age of householders who had moved into their first owned home in the survey year or the two years before, counted from the public files of the American Housing Survey:

| Survey | Homes in the sample | Median age | Under 30 |
|---|---|---|---|
| 1985 | 1,673 | 29 | 51% |
| 1995 | 2,181 | 32 | 37% |
| 2001 | 2,157 | 32 | 36% |
| 2023 | 1,536 | 35 | 25% |

The Census Bureau does not print this median. The program is `build/ahs_age.py`. The National Association of Realtors publishes its own figure from a mail survey; it is not used here.

## Tables
1. `tables/1_years_of_pay_1963_2025.tsv`: every number of card 1.
2. `tables/2_monthly_payment_1971_2025.tsv`: every number of card 2, also for households.
3. `tables/3_states_1960_2025.tsv`: every number of card 3.
4. `tables/4_other_measures.tsv`: men of 25 to 34, households, a house of unchanged kind, same houses, house size.

## How to check it
```
python3 -I build/make.py --check
python3 -I build/second_count.py
```

The first line makes tables and cards again from the saved files and compares them byte for byte (Python 3 and Pillow). The second line counts the numbers a second way. `sources.tsv` has the address, the day and the sha256 of every file. By hand: 18,000 / 5,980 = 3.0 and 417,400 / (72,380 + 60,760) = 3.1.

## What speaks against a big reading
Read [LIMITS.md](LIMITS.md). In short: new houses are bigger, most of the rise was there by 2005, payments were heavier in the 1980s, and as large a share of households own their home as in the 1960s.
