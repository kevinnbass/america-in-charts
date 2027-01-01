# 34% of men went to church nearly every week. Now 22%.

**In 1972, 33.6% of American men went to religious services every week or nearly every week. In 2024 it was 22.4%. Men who never go went from 11.2% to 32.7%.**

![Share of men at religious services every week or nearly every week, 1972 to 2024: 34% in 1972, 22% in 2024; women 46% and 29%](CARD.png)

| | 1972 | 2018 | 2022 | 2024 |
|---|---|---|---|---|
| Men, every week or nearly | 33.6% | 25.1% | 18.1% | 22.4% |
| Women, every week or nearly | 46.5% | 30.1% | 25.6% | 28.7% |
| Men, never | 11.2% | 32.9% | 37.7% | 32.7% |
| Women, never | 8.2% | 27.4% | 29.8% | 27.0% |

- From 1972 to 1994 no survey found fewer than 27% of men there every week or nearly.
- Women fell by more points than men, and they still go more often in every survey.
- In every survey since 2012, more men never go than go every week or nearly.

## Young men
Single surveys ask only 195 to 539 men under 35, so all surveys of a decade are put together: 23% in the 1970s, 14% in the 2020s (`tables/2_under_35_by_decade.tsv`).

![Men under 35 at religious services every week or nearly every week, by decade: 23, 21, 20, 19, 17 and 14 percent](CARD_2.png)

Gallup asks who goes at least once a month. Men aged 18 to 29: 45% in 2000-2001, 33% in 2022-2023, 40% in 2024-2025. Men aged 50 to 64: 53%, 41% and 42%. The whole table: `sources/gallup_at_least_monthly_by_sex_and_age.tsv`.

## Married men
In 2024, 29% of married men went every week or nearly, and 14% of men who weren't married. In 1972 it was 37% and 26% (`tables/3_men_by_marriage.tsv`).

## Sources
- General Social Survey, NORC at the University of Chicago: 1972-2024 cumulative file, Release 3a, July 2026, question ATTEND, "How often do you attend religious services?", weight WTSSPS. Our count.
- Gallup, "Rise in Young Men's Religiosity Realigns Gender Gaps", April 16, 2026.
- Pew Research Center, "Religion Remains Stable in the U.S., With Mixed Signals for Young Adults", October 28, 2026 (a check, see `LIMITS.md`).

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). `build/read_sources.py gss7224_r3a.dta` makes the counts in `sources/` again from the official file (needs numpy).

What speaks against a big reading: `LIMITS.md`.
