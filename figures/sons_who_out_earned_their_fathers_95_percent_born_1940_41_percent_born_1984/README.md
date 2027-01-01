# 95% of sons matched or beat their fathers. Then 41%.

**Of American sons born in 1940, 95.1% had at least as much income at 30 as their fathers had at about that age, after inflation. Of sons born in 1984, it was 40.8%.**

![Share of sons with at least as much income at 30 as their father, by the son's year of birth: 95% for 1940, 80% for 1950, 41% for 1984](CARD.png)

| Born in | 1940 | 1950 | 1960 | 1970 | 1984 |
|---|---|---|---|---|---|
| Sons against fathers, own income | 95.1% | 79.8% | 53.1% | 51.6% | 40.8% |
| Children against parents, family income | 91.5% | 78.5% | 62.3% | 61.0% | 50.3% |
| Daughters against fathers, own income | 43.1% | 38.3% | 21.9% | 24.8% | 25.6% |

- For sons born from 1961 to 1984 the share was below half in every year but one (1970).
- Most of the fall came with the sons born from 1940 to 1964. After that it moved between 40% and 52%.
- The daughters' 43% for 1940 is mostly a matter of the record: see `LIMITS.md`.
- A son who exactly matches his father counts as having done as well. The authors' formula takes "the same or higher" (page 5 of their paper); in words they write "more" themselves (page 13).
- The 1940 Census asked for the amount of wages and salaries only, so a farmer's income can stand at zero. In the 1940 group 24.7% of the fathers stand at zero, and every son of theirs counts as having done as well.
- Without the fathers at zero it is 93.4% for sons born in 1940 and 38.8% for 1984.

All 45 years of birth: `tables/1_every_year_of_birth_1940_1984.tsv`.

## By the father's income

![Share of sons who matched or beat their father, by the father's income: lowest fifth 97% and 63%, second 97% and 46%, middle 96% and 39%, fourth 95% and 30%, highest 83% and 16%](CARD_2.png)

Every year: `tables/2_sons_by_fathers_income.tsv`.

## What the authors hold responsible
For children born in 1980, family income against their parents' family income:

| | At least as much as their parents |
|---|---|
| As it was | 50% |
| With the faster growth of the 1940 group, shared as today | 62% |
| With today's growth, shared as for the 1940 group | 80% |

They write that most of the decline "is driven by the more unequal distribution of economic growth in recent decades rather than the slowdown in GDP growth rates" (page 18).

## Sources
- Opportunity Insights, Harvard University: public tables 1, 3, 4 and 5 of "The Fading American Dream".
- Raj Chetty, David Grusky, Maximilian Hell, Nathaniel Hendren, Robert Manduca and Jimmy Narang, "The Fading American Dream: Trends in Absolute Income Mobility Since 1940", December 2016.
- Scott Winship, "Economic Mobility in America, Part 3", Archbridge Institute, November 2021: the strongest other count.
- Robert Manduca and others, online appendix to "Measuring Absolute Income Mobility", 2024: the newest count for America read here, children against parents.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). `python3 build/read_sources.py FOLDER` makes the files in `sources/` again from the four official workbooks (Winship's four numbers were read off Figure 16 of that report).

What speaks against a big reading: `LIMITS.md`.
