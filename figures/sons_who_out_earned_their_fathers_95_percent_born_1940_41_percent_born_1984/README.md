# 95% of sons matched or beat their fathers. Then 41%.

**Of American sons born in 1940, 95.1% had at least as much income at 30 as their fathers had at about that age, after inflation. Of sons born in 1984, it was 40.8%.**

![Twelve bars, the share of American sons with at least as much income at 30 as their father had at about that age, after inflation, by year of birth, every fourth year. 1940: 95%, 1944: 93%, 1948: 86%, 1952: 69%, 1956: 59%, 1960: 53%, 1964: 44%, 1968: 49%, 1972: 48%, 1976: 40%, 1980: 40%, 1984: 41%. Estimates from census, survey and tax records. Each man's own income, not his household's. Source: Opportunity Insights, Harvard University.](CARD__v2.png)

[This card in words](ALT__v2.txt) · [its 12 bars as a table](tables/4_sons_every_fourth_year_of_birth.tsv) · [all 45 years](tables/1_every_year_of_birth_1940_1984.tsv) · [what this page does not show](LIMITS.md)

These are estimates, and 51 of the 54 points had gone by the sons born in 1964. [Another count](https://www.archbridgeinstitute.org/wp-content/uploads/2022/02/Economic-Mobility-in-America_Part-3_Scott-Winship-1.pdf), which measures the fathers later in life, finds no fall: 47% of sons born 1952 to 1959 and 50% of those born 1976 to 1983 had higher earnings than their fathers (page 34).

**The same share, every year of birth:**

![Share of sons with at least as much income at 30 as their father, by the son's year of birth: 95% for 1940, 80% for 1950, 41% for 1984](CARD.png)

| Born in | 1940 | 1950 | 1960 | 1970 | 1984 |
|---|---|---|---|---|---|
| Sons against fathers, own income | 95.1% | 79.8% | 53.1% | 51.6% | 40.8% |
| Children against parents, family income | 91.5% | 78.5% | 62.3% | 61.0% | 50.3% |
| Daughters against fathers, own income | 43.1% | 38.3% | 21.9% | 24.8% | 25.6% |

- For sons born from 1961 to 1984 the share was below half in every year but one (1970).
- Most of the fall came with the sons born from 1940 to 1964. After that it moved between 40% and 52%.
- The daughters' 43% for 1940 is mostly a matter of the record: see [LIMITS.md](LIMITS.md).
- A son who exactly matches his father counts as having done as well, by the authors' own formula (page 5 of [their paper](https://opportunityinsights.org/wp-content/uploads/2018/03/abs_mobility_paper.pdf)); in words they write "more" themselves (page 13).
- The 1940 Census asked for the amount of wages and salaries only, so a farmer's income can stand at zero. In the 1940 group 24.7% of the fathers stand at zero, and every son of theirs counts as having done as well.
- Without the fathers at zero it is 93.4% for sons born in 1940 and 38.8% for 1984.

All 45 years of birth: [the table](tables/1_every_year_of_birth_1940_1984.tsv).

## By the father's income

![Share of sons who matched or beat their father, by the father's income: lowest fifth 97% and 63%, second 97% and 46%, middle 96% and 39%, fourth 95% and 30%, highest 83% and 16%](CARD_2.png)

Every year: [the table](tables/2_sons_by_fathers_income.tsv).

## What the authors hold responsible
For children born in 1980, family income against their parents' family income:

| | At least as much as their parents |
|---|---|
| As it was | 50% |
| With the faster growth of the 1940 group, shared as today | 62% |
| With today's growth, shared as for the 1940 group | 80% |

They write that most of the decline "is driven by the more unequal distribution of economic growth in recent decades rather than the slowdown in GDP growth rates" (page 18).

## Sources
- **Both cards on sons by year of birth, and the card by the father's income:** Opportunity Insights, Harvard University, [table 3](https://opportunityinsights.org/wp-content/uploads/2018/04/table3_absmob_by_cohort_parpctile_gnd.xlsx) of "The Fading American Dream".
- **Children against parents:** tables [1](https://opportunityinsights.org/wp-content/uploads/2018/04/table1_national_absmob_by_cohort_parpctile.xlsx), [4](https://opportunityinsights.org/wp-content/uploads/2018/04/table4_robustness_by_cohort.xlsx) and [5](https://opportunityinsights.org/wp-content/uploads/2018/04/table5_counterfactuals_by_par_pctile.xlsx) of the same study.
- **The study:** Raj Chetty, David Grusky, Maximilian Hell, Nathaniel Hendren, Robert Manduca and Jimmy Narang, ["The Fading American Dream: Trends in Absolute Income Mobility Since 1940"](https://opportunityinsights.org/wp-content/uploads/2018/03/abs_mobility_paper.pdf), December 2016. It gives the 95% and the 41% itself (pages 3, 13 and 15).
- **The strongest other count:** Scott Winship, ["Economic Mobility in America, Part 3"](https://www.archbridgeinstitute.org/wp-content/uploads/2022/02/Economic-Mobility-in-America_Part-3_Scott-Winship-1.pdf), Archbridge Institute, November 2021.
- **A later count, children against parents:** Robert Manduca and others, [online appendix](https://www.adrianadermon.com/pdf/Absolute_Mobility_2024_Online_Appendix.pdf) to "Measuring Absolute Income Mobility", 2024.

All were opened on December 31, 2026. Every address with its checksum: [sources.tsv](sources.tsv).

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 -IB build/draw_v2.py OUT.png` draws the card with the bars and compares it with the one here, `python3 build/draw.py` draws the other two (both need Pillow). `python3 build/read_sources.py FOLDER` makes the files in `sources/` again from the four official workbooks (Winship's four numbers were read off Figure 16 of that report).

What this page does not show, and what speaks against a big reading: [LIMITS.md](LIMITS.md).
