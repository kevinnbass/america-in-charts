# Churchgoing men have the bigger families: 2.84 children against 1.65

**American men aged 40 to 59 who go to religious services every week, of any faith, have 2.84 children on average. Men who never go have 1.65. For women it's 2.41 and 2.03, a gap a third as wide.**

![Children per person aged 40 to 59: men who go to services every week 2.84, men who never go 1.65; women 2.41 and 2.03](CARD.png)

| Aged 40 to 59, surveys of 2021, 2022 and 2024 | Every week | Never | Gap, with its 95% margin | People asked |
|---|---:|---:|---:|---:|
| Men, children on average | 2.84 | 1.65 | 1.19 ± 0.41 | 205 and 460 |
| Women, children on average | 2.41 | 2.03 | 0.38 ± 0.26 | 323 and 528 |
| Fathers alone | 3.21 | 2.29 | 0.92 ± 0.41 | 172 and 310 |
| Mothers alone | 2.62 | 2.59 | 0.03 ± 0.26 | 277 and 405 |
| Men with no children | 11% | 28% | | 205 and 460 |
| Women with no children | 8% | 22% | | 323 and 528 |
| Men with three or more | 50% | 22% | | 205 and 460 |

"Every week" means every week or several times a week. The question is "How often do you attend religious services?", so church, synagogue, mosque and temple all count. Children are all children born alive that a person ever had, people with none included. Averages use the survey's weights.

## Mothers are nearly level
Women who go every week are mothers more often. Among the mothers, the two groups have almost the same number of children, 2.62 and 2.59. In the surveys of 2010 to 2018 they were further apart, 2.79 and 2.45. For fathers the two groups differ in both: how many men are fathers, and how many children a father has.

## Is it marriage?
Partly. Of the men who go every week, 77% are married now, against 59% of the men who never go (women: 69% and 49%). Among married men alone the gap is still there: 3.06 against 1.98 children (145 and 234 men).

## Did the children bring dad to church?
The main table can't say: it asks who goes today, and the children came before. Four older surveys (1991, 1998, 2008, 2018) also asked how often people went at age 12. Men aged 40 to 59 who went every week as boys had 2.34 children, men who never went as boys 1.38 (365 and 73 men). For women it was 2.34 and 2.22 (493 and 41 women). See `tables/4_by_attendance_at_age_12.tsv`.

## Since the 1970s
![Children per man aged 40 to 59 by survey decade: men at services every week 2.98 in the 1970s and 2.84 in 2021 to 2024, men who never go 2.75 and 1.65](CARD_2.png)

| Men aged 40 to 59 | 1972-78 | 1980-89 | 1990-98 | 2000-08 | 2010-18 | 2021-24 |
|---|---:|---:|---:|---:|---:|---:|
| Every week | 2.98 | 3.09 | 2.50 | 2.43 | 2.38 | 2.84 |
| Never | 2.75 | 2.41 | 1.90 | 1.70 | 1.66 | 1.65 |
| Gap | 0.2 | 0.7 | 0.6 | 0.7 | 0.7 | 1.2 |

Women, fathers and mothers by decade: `tables/2_children_by_sex_and_attendance_since_1972.tsv`.

## Source
General Social Survey, NORC at the University of Chicago, 1972-2024 cumulative file, Release 3a, July 2026: https://gss.norc.org/content/dam/gss/get-the-data/documents/stata/GSS_stata.zip . Variables CHILDS, ATTEND, ATTEND12, SEX, AGE, MARITAL, weight WTSSPS. All numbers here are our count of that file. Day and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). `python3 build/read_survey.py gss7224_r3a.dta OUTFILE` makes the rows in `sources/` again from the official file.

What speaks against a big reading: `LIMITS.md`.
