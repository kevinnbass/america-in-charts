# Weekly churchgoing Mormon women: 71 percent had four or more children, then 37 percent

**Of Latter-day Saint women aged 40 to 59 who go to services every week, 71 percent had four or more children in the surveys of 1972 to 1998, and 37 percent in those of 2000 to 2022. Both groups are small, 47 and 45 women.**

![Mormon women aged 40 to 59 at church every week with four or more children: 71 percent in surveys from 1972 to 1998, 37 percent from 2000 to 2022; of all adults aged 30 and older in 2023-24, 35 percent of Mormons and 13 percent of Americans have had four or more](CARD.png)

| Latter-day Saint women aged 40 to 59 at services every week | Surveys 1972-1998 | Surveys 2000-2022 |
|---|---:|---:|
| Women asked | 47 | 45 |
| Four or more children | 71% | 37% |
| Children on average | 4.15 | 3.33 |
| No children | 9% | 3% |
| Children of those who are mothers | 4.55 | 3.44 |

The drop is 34 points, with a margin of 23 points.

## They still have bigger families
Pew Research Center asked Americans aged 30 and older in 2023 and 2024: 35 percent of Latter-day Saints have had four or more children, and 13 percent of all adults.

## Who is counted
The survey asks people for their religion and writes down the church. Latter-day Saints stand there under two names (codes 60 and 64). From 2024 on they can't be told apart in the public file, so the count ends with the survey of 2022.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the card (needs Pillow). `python3 build/read_survey.py gss7224_r3a.dta OUTFILE mormon_women` makes the rows in `sources/` again from the official file. Addresses and checksums: `sources.tsv`.

What speaks against a big reading: `LIMITS.md`.
