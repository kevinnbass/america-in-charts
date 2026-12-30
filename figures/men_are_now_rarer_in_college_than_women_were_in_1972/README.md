# Men are now rarer in college than women were in 1972

In the fall of 1972, the year Congress passed Title IX, women were 43.1% of America's college students. In the fall of 2024 men were 42.3%.

Women passed men in 1979 and have been the majority in every year since. The same gap has turned around.

![Men's and women's share of all college students, 1947 to 2024: women 43 percent in 1972, men 42 percent in 2024, the lines cross in 1979](CARD.png)

| Fall | Men | Women | Men's share | Women's share |
|---|---:|---:|---:|---:|
| 1947 | 1,659,249 | 678,977 | 71.0% | 29.0% |
| 1972 | 5,238,757 | 3,976,103 | 56.9% | 43.1% |
| 1979 | 5,682,877 | 5,887,022 | 49.1% | 50.9% |
| 2020, men's lowest | 7,885,033 | 11,142,377 | 41.4% | 58.6% |
| 2024 | 8,321,300 | 11,338,300 | 42.3% | 57.7% |

All students, undergraduate and graduate, full-time and part-time. Every year: `tables/1_students_by_sex_1947_2024.tsv`.

## Where the gap opens

| | Boys, men | Girls, women |
|---|---:|---:|
| Public high school graduates, 2022-23 | 1,712,277 | 1,711,072 |
| In college by October, finished high school in 1972 | 52.7% | 46.0% |
| In college by October, finished high school in 2024 | 55.4% | 69.5% |
| Applications to colleges with entry requirements, fall 2023 | 5,991,061 | 7,870,030 |
| Accepted | 3,327,668 | 4,763,835 |
| New students at those colleges | 736,636 | 930,811 |

Men were 43% of those applications and 44% of the new students. The colleges accepted 56% of the men's applications and 61% of the women's.

## Sources
- Students 1947 to 2023: National Center for Education Statistics, Digest 2024, table 303.10: https://nces.ed.gov/programs/digest/d24/tables/dt24_303.10.asp
- Students 2024: Digest 2025, table 306.10: https://nces.ed.gov/programs/digest/d25/tables/dt25_306.10.asp
- High school graduates: Digest 2024, table 219.10: https://nces.ed.gov/programs/digest/d24/tables/dt24_219.10.asp
- In college the fall after high school: Digest 2025, table 302.10, from the Census Bureau's October survey: https://nces.ed.gov/programs/digest/d25/tables/dt25_302.10.asp
- Applications: the Center's IPEDS Admissions file for fall 2023, our sum: https://nces.ed.gov/ipeds/datacenter/data/ADM2023.zip
- Bachelor's degrees: Digest 2012, table 310, Digest 2023, table 318.10, and the IPEDS Completions file for 2023-24: https://nces.ed.gov/programs/digest/d12/tables/dt12_310.asp
- Why adults have no degree: Pew Research Center, November 8, 2021: https://www.pewresearch.org/short-reads/2021/11/08/whats-behind-the-growing-gap-between-men-and-women-in-college-completion/
- The classes of 1957, 1972 and 1992: Goldin, Katz and Kuziemko, Journal of Economic Perspectives, 2006: https://www.aeaweb.org/articles?id=10.1257/jep.20.4.133
- The law of June 23, 1972, title IX, section 901: https://www.govinfo.gov/content/pkg/STATUTE-86/pdf/STATUTE-86-Pg235.pdf

All addresses with days and checksums: `sources.tsv`.

## How to check
```
python3 build/count.py --check
python3 build/count.py --papers FOLDER
sha256sum -c MANIFEST.sha256
```

The first tests the tables and this page. The second makes the tables again from the official files, saved in FOLDER under the names in `sources.tsv`. `python3 build/draw.py` draws the card (needs Pillow).

By hand: open table 303.10 and read the last columns of 1972, then the rows "Female" and "Male" of 2024 in table 306.10.

## What speaks against a big reading
- The two shares are close: 43.1% and 42.3%. Without for-profit colleges men had 43.0% in 2023, still below.
- The gap isn't new. Men were at 42.9% in 2003, rose to 43.6% in 2015, fell to 41.4% in 2020 and have come back by a point.
- More men are in college than in 1972: 8.3 million against 5.2 million.
- Boys who finish high school go on at about the rate of 1972: 52.7% then, 55.4% in 2024. In between it rose to 67.5% in 2016. The girls' rate went from 46.0% to 69.5%.
- Colleges accept a smaller share of the men's applications. These sums don't compare grades or test scores.
- In bachelor's degrees the picture is the same: women earned 43.6% in 1972, men 41.7% in 2024.

More: [LIMITS.md](LIMITS.md).
