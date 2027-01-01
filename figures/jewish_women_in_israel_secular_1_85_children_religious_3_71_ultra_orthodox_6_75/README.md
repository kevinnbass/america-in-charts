# In Israel, more faith goes with more children

**At the birth rates of 2022 to 2024, secular Jewish women in Israel have 1.85 children, religious women 3.71 and ultra-Orthodox (Haredi) women 6.75.**

![Children per Jewish woman in Israel, 2022 to 2024, in five groups from secular (1.85) to ultra-Orthodox (6.75)](CARD.png)

| Jewish women in Israel, by how religious they call themselves | 1979 to 1981 | 1991 to 1993 | 2015 to 2017 | 2022 to 2024 |
|---|---|---|---|---|
| Secular, not religious | 2.26 | 1.77 | 2.24 | 1.85 |
| Traditional, not so religious | 2.52 | 2.35 | 2.53 | 2.11 |
| Traditional and religious | 3.22 | 2.86 | 2.88 | 2.71 |
| Religious | 3.84 | 3.79 | 4.33 | 3.71 |
| Ultra-Orthodox (Haredi) | 6.04 | 7.01 | 6.54 | 6.75 |
| All Jewish women | 2.86 | 2.64 | 3.26 | 3.09 |

The number is the total fertility rate: the children a woman would have if the birth rates of those years held through her whole life.

## The same order since 1979
The Central Bureau of Statistics has 24 periods of three years, from 1979 to 1981 up to 2022 to 2024. In each of them the five groups stand in the same order (`tables/1_children_per_jewish_woman_in_israel_1979_2024.tsv`).

![Five lines, one for each group, from 1979 to 2024; they never cross](CARD_2.png)

## Beside the European Union
In 2022 to 2024 no country of the European Union was above the secular Jewish women of Israel. The highest was Bulgaria: 1.78, 1.81 and 1.72, on average 1.77 (`tables/2_european_union_2022_2024.tsv`). The distance is small, 0.08, and it was the other way around in 1991 to 1993 (`tables/3_secular_women_of_israel_and_the_highest_eu_country_by_period.tsv`).

## A second count of Haredi women
The survey has a few hundred Haredi women. The Israel Democracy Institute's yearbook of 2026 prints a second count, which finds Haredi women in administrative records: 6.04 in 2022 to 2024 instead of 6.75. The institute calls that one more accurate. The order stays the same: 6.04 is 2.33 above religious women.

## The child allowance
Israel cut its child allowances sharply in 2002 and 2003. A study published by the National Insurance Institute in 2009 puts the effect of the cut on the yearly chance of a birth among married ultra-Orthodox women, from 2004 to 2007, at 1.4 to 2.7 percent (table 4).

## Sources
- Israel Democracy Institute, Statistical Report on Ultra-Orthodox Society in Israel, editions of 2024, 2025 and 2026, table A/6, with numbers of the Central Bureau of Statistics; edition of 2026, chapter A, box 1.
- Eurostat, fertility indicators (demo_find), total fertility rate, release of December 10, 2026.
- Toledano, Frish, Zussman and Gottlieb, The Effect of Child Allowances on Fertility, National Insurance Institute, Working Paper 101, December 2009.
- Weinreb, Israel's Demography, 2026, Taub Center, page 5: the number that keeps a population level is about 2.08.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).

What speaks against a big reading: `LIMITS.md`.
