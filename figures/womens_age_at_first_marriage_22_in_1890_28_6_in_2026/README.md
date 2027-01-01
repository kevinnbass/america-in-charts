# Women now first marry at 28.6. In 1890 it was 22.

**Women's estimated median age at first marriage in the United States rose from 22.0 years in 1890 to 28.6 in 2026. It didn't climb all the way: it fell to 20.1 by 1956 and was back at 22.0 in 1980.**

![Women's estimated median age at first marriage: 22 in 1890, 20.1 in 1956, 28.6 in 2026](CARD.png)

## Every year there is
| Women | …0 | …1 | …2 | …3 | …4 | …5 | …6 | …7 | …8 | …9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1890s | 22.0 |  |  |  |  |  |  |  |  |  |
| 1900s | 21.9 |  |  |  |  |  |  |  |  |  |
| 1910s | 21.6 |  |  |  |  |  |  |  |  |  |
| 1920s | 21.2 |  |  |  |  |  |  |  |  |  |
| 1930s | 21.3 |  |  |  |  |  |  |  |  |  |
| 1940s | 21.5 |  |  |  |  |  |  | 20.5 | 20.4 | 20.3 |
| 1950s | 20.3 | 20.4 | 20.2 | 20.2 | 20.3 | 20.2 | 20.1 | 20.3 | 20.2 | 20.2 |
| 1960s | 20.3 | 20.3 | 20.3 | 20.5 | 20.5 | 20.6 | 20.5 | 20.6 | 20.8 | 20.8 |
| 1970s | 20.8 | 20.9 | 20.9 | 21.0 | 21.1 | 21.1 | 21.3 | 21.6 | 21.8 | 22.1 |
| 1980s | 22.0 | 22.3 | 22.5 | 22.8 | 23.0 | 23.3 | 23.1 | 23.6 | 23.6 | 23.8 |
| 1990s | 23.9 | 24.1 | 24.4 | 24.5 | 24.5 | 24.5 | 24.8 | 25.0 | 25.0 | 25.1 |
| 2000s | 25.1 | 25.1 | 25.3 | 25.3 | 25.3 | 25.3 | 25.5 | 25.6 | 25.9 | 25.9 |
| 2010s | 26.1 | 26.4 | 26.6 | 26.6 | 27.0 | 27.1 | 27.4 | 27.4 | 27.8 | 28.0 |
| 2020s | 28.1 | 28.6 | 28.2 | 28.4 | 28.6 | 28.4 | 28.6 |  |  |  |

Read it like this: line 1980s, column …0 is 1980. Up to 1940 the numbers come from the census every ten years, from 1947 on from a yearly survey. An empty field has no number in the bureau's table. Women and men, one line a year: `tables/1_age_at_first_marriage_every_year.tsv`.

## What it means in plain words
Take the young women who are expected to marry at some point in their lives. At 28.6, half of them have done so; the other half still have it ahead of them.

The Census Bureau works this out from how old women are and whether they have ever been married. First it estimates what share of young women will ever marry. Then it halves that share. Then it finds the age at which that many are already married. Divorced and widowed women count as having married, and a second marriage doesn't count again.

## Men, too
![Men's estimated median age at first marriage: 26.1 in 1890, 30.5 in 2026](CARD_2.png)

| Estimated median age at first marriage | 1890 | 1956 | 1980 | 2000 | 2026 |
|---|---|---|---|---|---|
| Women | 22.0 | 20.1 | 22.0 | 25.1 | 28.6 |
| Men | 26.1 | 22.5 | 24.7 | 26.8 | 30.5 |

The men's number was a little higher in 2025 (30.8).

## What speaks against a big reading
- **It went down before it went up.** Women's median fell from 22.0 in 1890 to 21.2 in 1920 and to 20.1 in 1956, the lowest in the table. Measured from 1956, the rise is 8.5 years; measured from 1980, it is 6.6, the same as from 1890.
- **Little has changed since 2021:** 28.6, 28.2, 28.4, 28.6, 28.4, 28.6.
- **The source changes.** Census up to 1940, yearly survey from 1947 on. Since 2019 the estimates include same-sex married couples.
- **It is an estimate, not a count of weddings,** and it rests on how many women are expected to marry.
- **The table gives no reason for the rise.**

More in `LIMITS.md`.

## Sources
- **The numbers:** U.S. Census Bureau, table MS-2, Estimated Median Age at First Marriage, by Sex: 1890 to Present, November 2026: https://www2.census.gov/programs-surveys/demo/tables/families/time-series/marital/ms2.xls
- **1976 and 2026 once more in words:** the bureau's news release of November 17, 2026: https://www.census.gov/newsroom/press-releases/2026/new-estimates-on-families-and-living-arrangements.html
- **How the median is worked out, and who is in the survey:** Current Population Survey, subject definitions: https://www.census.gov/programs-surveys/cps/technical-documentation/subject-definitions.html

Days and checksums: `sources.tsv`. The bureau's workbook is here unchanged: `sources/ms2.xls`.

## How to check
`python3 build/count.py --check` reads the workbook again and stops on any changed number. `python3 build/count.py` writes the tables. Both need only Python 3. `python3 build/draw.py` draws the cards (needs Pillow).
