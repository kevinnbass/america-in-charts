# They came to Israel young and almost caught up in children

**Secular Jewish women who came to Israel from the former Soviet Union in 1990 and 1991, in their late thirties, have had about 1.5 children each. Israeli-born secular Jewish women of their age have had about 2.6. Those who came in the same two years in their late teens have had about 2.2, against about 2.4.**

![Children per woman by age on arrival: about 1.5 against 2.6 for women who came at about 38, about 2.2 against 2.4 for women who came at about 18](CARD.png)

| Born | Age on arrival | Newcomers | Born in Israel | Gap |
|---|---|---|---|---|
| 1950 to 1954 | 35 to 41 | 1.54 | 2.61 | 1.06 |
| 1955 to 1959 | 30 to 36 | 1.71 | 2.53 | 0.82 |
| 1960 to 1964 | 25 to 31 | 1.79 | 2.44 | 0.64 |
| 1965 to 1969 | 20 to 26 | 1.89 | 2.45 | 0.55 |
| 1970 to 1974 | 15 to 21 | 2.19 | 2.41 | 0.22 |
| 1975 to 1979 | 10 to 16 | 2.14 | 2.32 | 0.18 |

Every number is read off the study's graph and good to about 0.03. The study prints one of them in words: a gap of "about 0.2 children" for women born in the early 1970s (page 382). All 26 points: `tables/children_per_woman_by_age_on_arrival.tsv`.

![Two pairs of bars with the same numbers](CARD_2.png)

## Who was asked
1,041 secular Jewish women who came from the former Soviet Union in 1990 and 1991, with 1,939 children, and 8,404 secular Jewish women born in Israel, with 20,518 children. They described themselves as secular in Israel's Social Surveys of 2003 to 2020. Their children were counted in the population register at the end of 2020.

## Where the change comes from
The gap shrank by about 0.84 children. About 0.65 of it is newcomers with more children, and about 0.20, a quarter, is Israeli-born women with fewer.

## What they left and where they came
In the late 1980s, Jewish women in Russia and Ukraine were having about 1.5 children each, at the birth rates of those years. Jewish women in Israel were having 2.79 (page 378 of the study). Among secular women born in Israel, the most common family has three children (Okun 2013, page 493). Researchers at the Taub Center write that in Israel "strong pronatalist norms cut across all educational classes and levels of religiosity" (page 2).

## Sources
- Gustavo Schifris and Barbara S. Okun, "Cohort fertility of immigrants to Israel from the former Soviet Union", Demographic Research 50, article 13, February 29, 2024: https://www.demographic-research.org/volumes/vol50/13/50-13.pdf (open access, Creative Commons Attribution 3.0 Germany; figure 1 is copied here unchanged, its two halves joined)
- Alex Weinreb, Dov Chernichovsky and Aviv Brill, "Israel's Exceptional Fertility", Taub Center, December 2018: https://www.taubcenter.org.il/wp-content/uploads/2020/12/exceptionalfertilityeng.pdf
- Barbara S. Okun, "Fertility and marriage behavior in Israel: Diversity, change, and stability", Demographic Research 28, article 17, 2013: https://www.demographic-research.org/volumes/vol28/17/28-17.pdf

## How to check
`python3 build/count.py --check` reads the figure again and stops on any changed number (needs Pillow and numpy). `python3 build/draw.py` draws the cards.

What speaks against a big reading: `LIMITS.md`.
