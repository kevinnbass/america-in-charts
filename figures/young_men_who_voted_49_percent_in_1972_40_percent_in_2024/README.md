# Young men voted like young women. Now they're 7 points behind.

**In 1972, 48.8% of American men aged 18 to 24 said they voted, and 50.4% of the women that age. In 2024 it was 40.4% of the men and 47.4% of the women.**

![Share of men and women aged 18 to 24 who said they voted, presidential elections 1972 to 2024: men 49% and 40%, women 50% and 47%](CARD.png)

| Aged 18 to 24 | 1972 | 1976 | 1996 | 2008 | 2020 | 2024 |
|---|---|---|---|---|---|---|
| Men | 48.8% | 40.9% | 29.8% | 41.0% | 45.8% | 40.4% |
| Women | 50.4% | 43.4% | 35.0% | 47.7% | 50.2% | 47.4% |
| Women ahead by, points | 1.6 | 2.5 | 5.2 | 6.7 | 4.4 | 7.0 |

- In every presidential election since 1972, a larger share of young women than of young men said they voted.
- From 1976 to 2024 the women went up 4.0 points and the men down 0.5.
- At the young women's rate, about 1 million more young men would have voted in 2024 (15.07 million men aged 18 to 24).

## On other bases, 2024
| Said they voted, as a share of | Men 18 to 24 | Women 18 to 24 | Men 18 to 29 | Women 18 to 29 |
|---|---|---|---|---|
| all people | 40.4% | 47.4% | 42.5% | 49.1% |
| citizens | 44.2% | 51.3% | 47.5% | 54.0% |
| citizens who answered the question on voting | 55.8% | 62.7% | 58.9% | 64.8% |
| the registered | 78.5% | 85.1% | 79.6% | 84.6% |

## Old and young
In 2024, 72.4% of men aged 65 and older said they voted, and 71.2% of the women. In 1972 it was 70.7% and 58.4%.

![Share of men and women who said they voted in 2024 by age: 40 and 47 percent at 18 to 24, 50 and 55 at 25 to 44, 62 and 65 at 45 to 64, 72 and 71 at 65 and older](CARD_2.png)

## Sources
- U.S. Census Bureau, historical table A-1, "Reported Voting and Registration by Race, Hispanic Origin, Sex and Age Groups: November 1964 to 2024", April 2025.
- U.S. Census Bureau, table 1, "Reported Voting and Registration, by Sex and Single Years of Age: November 2024", and its margins of error, table 1a, April 2025.
- U.S. Census Bureau, "Voting and Registration in the Election of November 2024", report P20-590, August 2026 (for `LIMITS.md`).

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). `build/read_sources.py hst_vote01.xlsx vote01_2024.xlsx vote01a_2024.xlsx` makes the files in `sources/` again from the official ones.

What speaks against a big reading: `LIMITS.md`.
