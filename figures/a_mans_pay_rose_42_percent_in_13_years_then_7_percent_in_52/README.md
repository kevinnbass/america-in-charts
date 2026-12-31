# A man's pay rose 42% in 13 years. Then 7% in 52

The median pay of a man who works full time all year went from $47,720 in 1960 to $67,760 in 1973 and $72,380 in 2025, all in 2025 dollars. In 42 of the 52 years after 1973 it was lower than in 1973 (25 of 52 with the PCE index).

![Pay of men who work full time, every year from 1960 to 2025: up 42% by 1973, then up 7% by 2025](CARD.png)

| 2025 dollars | 1960 | 1973 | 2025 | 1960 to 1973 | 1973 to 2025 |
|---|---:|---:|---:|---:|---:|
| Men, full time all year | $47,720 | $67,760 | $72,380 | +42% | +7% |
| Women, full time all year | $28,960 | $38,380 | $60,760 | +33% | +58% |

Every year: `tables/1_pay_1960_2025.tsv`.

## Does the price index decide it?
| | Men, 1960 to 1973 | Men, 1973 to 2025 |
|---|---:|---:|
| Census Bureau's own index (used here) | +42% | +7% |
| PCE | +44% | +14% |
| CPI-U | +39% | −11% |

With each of the three, the 13 years brought far more than the 52. A comparison with 1979 does turn around (+10% or −4%), so it isn't used.

## The schooling of these men
Of the men 25 and older who worked full time all year, 20% had four years of college in 1973. In 2025, 43% had a 4-year degree. The group with a high school diploma and nothing more went from 37% to 27%.

| Median income, 2025 dollars | 1973 | 2025 | Change |
|---|---:|---:|---:|
| Grade school | $51,200 | $42,700 | −17% |
| Some high school | $63,000 | $48,700 | −23% |
| High school diploma | $72,800 | $59,700 | −18% |
| Some college | $79,300 | $73,700 | −7% |
| 4 years of college | $93,900 | $104,100 | +11% |
| More than that | $107,300 | $150,000 | +40% |

Every group without a 4-year degree has less than in 1973. With the PCE index the group with some college is level. These are incomes, not only pay, because the report of 1975 prints schooling only that way. They are different men in 1973 and 2025, not the same men later.

## Sources
- Census Bureau, Table P-38, pay by sex: https://www2.census.gov/programs-surveys/cps/tables/time-series/historical-income-people/p38ar.xlsx
- Census Bureau, "Money Income in 1973 of Families and Persons in the United States", January 1975, table 58, page 122: https://www2.census.gov/library/publications/1975/demographics/p60-97.pdf
- Census Bureau, Current Population Survey, March 2026, our own count: https://www2.census.gov/programs-surveys/cps/datasets/2026/march/asecpub26csv.zip
- Economic Report of the President, 2007, tables B-7 and B-60: https://www.govinfo.gov/content/pkg/ERP-2007/pdf/ERP-2007.pdf
- The same, 2012, tables B-7, B-49 and B-62: https://www.govinfo.gov/content/pkg/ERP-2012/pdf/ERP-2012.pdf
- The same, 2014, page 189, note 8: https://www.govinfo.gov/content/pkg/ERP-2014/pdf/ERP-2014.pdf
- The same, 2026, tables B-30, B-32 and B-39: https://www.govinfo.gov/content/pkg/ERP-2026/pdf/ERP-2026.pdf

Two more for the second count, and the sha256 of every file: `sources.tsv`.

## How to check
```
python3 -I build/make.py --check
sha256sum -c MANIFEST.sha256
```

It makes the tables and the card again from the saved files, looks for the numbers in the words, and counts a second time from the printed reports of 1962 and 1975, from Tables P-24 and P-36 and from the raw survey file. It needs Python 3 and Pillow. `build/asec_2026.py` is the count from the survey file, which is too large to include.

By hand: 67,760 / 47,720 = 1.42 and 72,380 / 67,760 = 1.07.

## What speaks against a big reading
- Benefits aren't in it, and they grew faster than wages: 22% against 7% from 1991 to 2013, for the average worker. Average pay per hour WITH benefits rose 64% from 1973 to 2025. That also was slower than before: it had gone up 27% in the 11 years to 1973. This page has no figure with benefits for the man in the middle.
- 1973 was a high point. From any other year of the 1970s the rise to 2025 is 9% to 17%, and 17% to 26% with the PCE index.
- With the PCE index the 7% is 14%. With the CPI-U it's a fall of 11%.
- It compares the man in the middle of two years. It doesn't follow one man, whose pay also rises with age.
- Pay has risen 9% since 2014.
- None of this says why pay stopped rising.

More: [LIMITS.md](LIMITS.md).
