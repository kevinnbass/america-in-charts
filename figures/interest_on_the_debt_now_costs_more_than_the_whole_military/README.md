# Interest on the debt now costs more than the whole military

In fiscal year 2026, which ended on Sept. 30, 2026, net interest cost the United States $1,052 billion and national defense $965 billion. It was the third year in a row. In each of the 88 years from 1936 to 2023 the military cost more than net interest.

![Net interest and national defense, 1940 to 2026, after inflation: $1,052 billion against $965 billion in 2026](CARD.png)

| Fiscal year | Military | Net interest | Gross interest | Net interest for every $100 of military |
|---|---:|---:|---:|---:|
| 1968 | $81.9 billion | $11.1 billion | $14.6 billion | $14 |
| 1991 | $273.3 billion | $194.4 billion | $285.4 billion | $71 |
| 1996 | $265.7 billion | $241.1 billion | $343.9 billion | $91 (highest from 1936 to 2023) |
| 2021 | $753.9 billion | $352.3 billion | $562.4 billion | $47 |
| 2023 | $820.3 billion | $658.3 billion | $879.2 billion | $80 |
| 2024 | $873.5 billion | $879.9 billion | $1,133.0 billion | $101 |
| 2025 | $916.1 billion | $970.1 billion | $1,215.6 billion | $106 |
| 2026 | $965.2 billion | $1,051.8 billion | $1,360.0 billion | $109 |

The table is in the dollars of each year. The picture is in 2026 dollars.

## What speaks against a big reading
- **Gross interest passed the military long ago.** Count all the interest on Treasury debt, also what the government pays to its own funds, and it was higher than National Defense in 1991, in every year from 1993 to 2001, and in 2023 (Historical Tables, table 3.2, line 901). In 1998 it was $363.8 billion against $268.2 billion. The 88 years are true of net interest only.
- **Veterans' benefits are a separate line**, $416 billion in 2026. With them the military side is $1,381 billion, more than net interest.
- **The White House plan** puts the military ahead again in 2027: $1,205 billion against $1,065 billion of net interest.
- **As a share of the economy** net interest was as high in 1991 as in 2025, 3.2 percent. The military fell from 4.5 to 3.0 percent.
- **It isn't the first time.** Interest was also higher after the Revolution, the Civil War and World War I, and in 1934.

More: [LIMITS.md](LIMITS.md).

## Why it rose
- The total debt: $5.7 trillion at the end of fiscal 2000, $40.2 trillion on Sept. 30, 2026. The total debt has risen in every fiscal year since 1957. Debt held by the public fell from 1998 to 2001.
- The rate: the Treasury paid 1.6 percent on average in September 2021 and 3.5 percent in September 2026.

## Tables
1. `tables/1_interest_and_military_1791_2026.tsv`: both sums in every year since 1791.
2. `tables/2_since_1940_after_inflation.tsv`: every number of the picture.
3. `tables/3_every_line_of_the_budget_2026.tsv`: the whole budget of fiscal 2026, with the official names.
4. `tables/4_shares_and_plan_1940_2031.tsv`: shares of the economy and of spending, veterans' benefits, and the White House plan to 2031.
5. `tables/5_debt_and_rate.tsv`: the total debt since 1790 and the average rate since 2001.
6. `tables/6_gross_interest_1962_2026.tsv`: gross interest, net interest and the military.

## Sources
- U.S. Treasury, Monthly Treasury Statement, September 2026, tables 5 and 9: https://fiscaldata.treasury.gov/static-data/published-reports/mts/MonthlyTreasuryStatement_202609.pdf
- Office of Management and Budget, Historical Tables, April 2026. Table 3.1: https://www.whitehouse.gov/wp-content/uploads/2026/04/hist03z1_fy2027.xlsx
- Table 3.2: https://www.whitehouse.gov/wp-content/uploads/2026/04/hist03z2_fy2027.xlsx
- Table 7.1: https://www.whitehouse.gov/wp-content/uploads/2026/04/hist07z1_fy2027.xlsx
- Table 10.1: https://www.whitehouse.gov/wp-content/uploads/2026/04/hist10z1_fy2027.xlsx
- U.S. Census Bureau, Historical Statistics of the United States, Colonial Times to 1970, series Y 457-465 and Y 466-471, pages 1114 and 1115: https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chY.pdf
- U.S. Treasury, Historical Debt Outstanding: https://fiscaldata.treasury.gov/datasets/historical-debt-outstanding/
- U.S. Treasury, Average Interest Rates on U.S. Treasury Securities: https://fiscaldata.treasury.gov/datasets/average-interest-rates-treasury-securities/

`sources.tsv` has the address, the day and the sha256 of every saved file.

## How to check
```
python3 -I build/make.py --check
python3 -I build/second_count.py
sha256sum -c MANIFEST.sha256
```

The first makes the tables and the picture again from the saved files and compares them byte for byte (Python 3 and Pillow). The second counts the numbers another way (needs pdftotext); its result is `second_count.tsv`.

To see it yourself, open the Treasury statement, go to table 9 and read two lines: National Defense 965,160 and Net Interest 1,051,754, in millions of dollars.

The Census table is a scanned page and was typed in by reading it. In every one of its 149 rows the parts add up to the printed total.
