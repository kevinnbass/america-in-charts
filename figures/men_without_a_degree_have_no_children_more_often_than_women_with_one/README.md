# Childless in their early 40s: men without degrees passed women with degrees

In the Census surveys of 2023 to 2025, 32% of the men aged 40 to 44 without a bachelor's degree had no biological children. For women with one it was 25%.

In the surveys of 1986 to 1988 it was the other way around: 16% of the men and 19% of the women. The two groups were nearly level in 2001 to 2004. By 2009 the men were ahead.

![Share of Americans aged 40 to 44 with no children, 1986 to 2025: men without a degree 16% to 32%, women with a degree 19% to 25%](CARD.png)

| Aged 40 to 44, no children | 1986-88 | 2001-04 | 2009 | 2018-19 | 2023-25 |
|---|---:|---:|---:|---:|---:|
| Men without a degree | 16% | 25% | 26% | 25% | 32% |
| Women with a degree | 19% | 26% | 22% | 20% | 25% |
| Men with a degree | 19% | 26% | 24% | 21% | 28% |
| Women without a degree | 9% | 14% | 14% | 15% | 20% |

We count a bachelor's degree or higher, using four completed years of college before 1996. The count is children born or fathered. Stepchildren and adopted children don't count. The survey is the Census Bureau's Survey of Income and Program Participation, 22 files. Surveys of neighboring years are averaged, each with the same weight. Survey by survey: `tables/2_no_children_40_to_44_by_survey.tsv`.

## Most of the men's rise is men who never married

| Men aged 40 to 44 without a degree | 1986-88 | 2023-25 |
|---|---:|---:|
| Never married | 8% | 33% |
| No children, of those who never married | 87% | 63% |
| No children, of those who ever married | 10% | 17% |

With the marriage share of 1986-88 and the other rates of 2023-25, 21% of these men would have no children.

Of the men aged 40 to 44 without a degree who had ever married, 83% had children in 2023-25 (standard error 1.5 points). Of those with a degree who had ever married, 81% (standard error 1.7 points). The two shares say nothing on causes.

The Census survey of June, another sample, shows the same turn away from marriage: 20.3% of these men had never married in 2014 and 29.5% in 2024.

A study of 722 local job markets, 1990 to 2014, links lost factory work to local marriage and birth rates. Where imports hit harder in industries with a higher share of male workers, the share of young women who were married and births per 1,000 women fell behind the other markets. Where they hit harder in industries with a higher share of female workers, both rates came out ahead of the others.

## What speaks against a big reading
- **The gap was small for years.** In the surveys of 2009, 2014 and 2018 the men were ahead by 2 to 3 points, each time within the margin of error of a single survey. In 2019 it was 6 points, in 2023-25 nearly 8.
- **Men leave children out.** In a federal survey of 2002 men reported about four in five of their early births, and births outside marriage were missed most. If one in five of the never-married men with no children has one after all, 32% becomes 28%.
- **Men left out before 1996.** We left out about 8% of the men without a degree in those surveys. Filled in by marriage, 1986-88 stays at 16%. If every one of them had no children, it would be 22%, more than the women's 19%.
- **This survey counts more people without children than the June survey does.** For women with a degree the June survey has 22.0% in 2024, for women without one 16.0%. It doesn't ask men.
- **A third survey has the same order at a lower level.** In the General Social Survey, ages 40 to 49, 17.2% of the men without a degree and 28.5% of the women with one had no children in 1994 to 1999. In 2018 to 2024 it was 20.8% and 15.6%.
- **Ages 45 to 49** show the same order in 2023-25: 28% of the men without a degree and 21% of the women with one. At that age the two groups were level in 2009. Some people have a first child after 44.
- **Men with a degree** are at 28%, also above the women with one. The gap to men without a degree is 4 points.
- More people hold a degree than in the 1980s, so the groups aren't made up of the same kind of people.

More: [LIMITS.md](LIMITS.md).

## Sources
- Census Bureau, Survey of Income and Program Participation, 1984 to 2025: https://www2.census.gov/programs-surveys/sipp/data/datasets/
- Census Bureau, Fertility of Women in the United States, June 2024, table 6: https://www2.census.gov/programs-surveys/demo/tables/fertility/2024/am-women-fertility/t6.xlsx
- Census Bureau, Men's Fertility and Fatherhood: 2014, table 8, the Bureau's own count for men: https://www.census.gov/content/dam/Census/library/publications/2019/demo/P70-162.pdf
- NORC, General Social Survey 1972 to 2024: https://gss.norc.org/content/dam/gss/get-the-data/documents/stata/GSS_stata.zip
- Autor, Dorn and Hanson, When Work Disappears, 2019, table 3: https://www.ddorn.net/papers/Autor-Dorn-Hanson-WhenWorkDisappears.pdf
- Joyner and others, The Quality of Male Fertility Data in Major U.S. Surveys, 2012: https://scholarworks.bgsu.edu/soc_pub/28

All addresses with days and checksums: `sources.tsv`.

## How to check
```
python3 build/count.py --check
sha256sum -c MANIFEST.sha256
```
The check makes the six tables again from the survey rows in `build/` and compares them. It counts again the numbers in the passages listed in `build/sentences_with_numbers.txt`, the first lines and the first table among them, and looks for those passages here, in LIMITS.md and in ALT.txt. It covers those tables and passages and nothing else. `python3 build/count.py --papers FOLDER` cuts the rows again from the raw files, `python3 build/draw.py` draws the card.
