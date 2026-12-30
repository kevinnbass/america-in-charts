# Americans married more in the Great Depression than they do now
In 1932, the lowest year of the Depression, there were **7.9 marriages for every 1,000 people**. In 2023 there were **6.1**. Every year from 2003 to 2023 lies below 1932. No year from 1867 to 2002 does.

In 1930, **73 percent** of Americans aged 25 to 34 were married. In 2025 it was **39 percent**, and the highest state, Idaho, has 53. At every age under 65 a smaller share is married today than in 1930.

![Marriages per 1,000 people, 1867 to 2023](cards/1_EVERY_YEAR.png)
![Married by age, 1930 and 2025](cards/2_EVERY_AGE.png)
![Married people aged 25 to 34, every state, 2025](cards/3_EVERY_STATE.png)

## Married, percent of each age group
| Age | 1930 | 1940 | 2025 |
|---|---|---|---|
| 15 to 19 | 7 | 7 | 1 |
| 20 to 24 | 40 | 40 | 9 |
| 25 to 29 | 68 | 69 | 29 |
| 30 to 34 | 79 | 79 | 48 |
| 35 to 44 | 82 | 82 | 62 |
| 45 to 54 | 79 | 79 | 67 |
| 55 to 64 | 70 | 71 | 66 |
| 65 and over | 49 | 49 | 58 |

All 157 years, all censuses from 1890 to 1970 and all states are in `tables/`.

## Sources
The Census Bureau's Historical Statistics (editions of 1949 and 1975) and Statistical Abstract, the National Center for Health Statistics, and the American Community Survey. Every address, day and sha256 is in `sources.tsv`.

## How to check
1. Save the files named in `sources.tsv` in one folder under the names given there.
2. Run this:
```
python3 build/make_tables.py --src FOLDER --check
python3 build/draw.py --check cards
```
The first line rebuilds the tables and runs the second counts: two printed editions against each other, marriages divided by people, and the three survey years.
The second line draws the cards again and compares every pixel (needs Pillow).
The figures from the printed volumes were read off the page images. In all 36 cells for ages 25 to 34, single, married, widowed, divorced and "not reported" add up to the printed total.

## What speaks against a big reading
- At 65 and over it is the other way round: 58 percent married now, 49 in 1930, because fewer are widowed.
- Part of the gap is later marriage. It shrinks from 39 points at 25 to 29 to 4 points at 55 to 64. It does not close.
- About 16 percent of people aged 25 to 34 lived with a partner in 2023. With them it is 55 percent, still below 73.
- Divorce has fallen by more than half since 1981.
- The rate has been level since 2022, not falling.
- A low number of marriages says nothing by itself about whether people are better or worse off.
