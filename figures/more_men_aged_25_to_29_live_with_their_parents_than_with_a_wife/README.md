# More American men aged 25 to 29 live with their parents than with a wife

In the 2026 survey, 28% of them lived with their parents and 23% with a wife. In 1970 it was 11% and 75%.

The lines first crossed in 2018. They were level in 2022 and 2025.

![Men aged 25 to 29 living with a wife and with their parents, 1970 to 2026: 75 and 11 percent in 1970, 23 and 28 percent in 2026](CARD.png)

| Year | With their parents | With a wife | With their parents, of the men who don't live with a wife |
|---|---:|---:|---:|
| 1970 | 11.4% | 75.2% | 45.9% |
| 1980 | 13.5% | 59.1% | 33.1% |
| 1990 | 18.4% | 47.4% | 34.9% |
| 2000 | 17.0% | 40.9% | 28.8% |
| 2010 | 20.9% | 30.6% | 30.2% |
| 2018 | 26.6% | 24.6% | 35.3% |
| 2020 | 27.2% | 23.2% | 35.4% |
| 2022 | 23.3% | 23.4% | 30.5% |
| 2025 | 22.7% | 23.5% | 29.7% |
| 2026 | 27.5% | 23.4% | 36.0% |

Available years: `tables/1_men_25_to_29_1970_2026.tsv`.

- The line for a wife counts a spouse in the home, since 2019 also husbands of men.
- Wives alone are 23.0% in 2026. The order of the two lines stays the same in every year but 2022, a tie either way: 23.3% with their parents, 23.4% with a spouse, 23.1% with a wife.
- Of all men aged 25 to 34, a third live with a wife either way: 33.6% with a spouse, 33.1% with a wife. Of the men aged 25 to 29 who don't live with a wife, 36% live with their parents; of those who don't live with a spouse it's 36%, too.

Both counts since 1998: `tables/wives_alone.tsv`.

## Men and women aged 25 to 34, the Census Bureau's own table

| Year | Men living with their parents | Women living with their parents |
|---|---:|---:|
| 1960 | 10.9% | 7.4% |
| 1970 | 9.5% | 6.6% |
| 1980 | 10.5% | 7.0% |
| 1990 | 15.0% | 8.1% |
| 2000 | 12.9% | 8.3% |
| 2010 | 16.4% | 10.5% |
| 2020 | 22.0% | 13.4% |
| 2022 | 18.7% | 12.4% |
| 2025 | 19.2% | 13.6% |
| 2026 | 20.2% | 15.6% |

The men's highest year is 2020, the women's 2026. Together 8.2 million lived with their parents in 2026, 17.9% of that age. Available years since 1960: `tables/2_men_and_women_25_to_34_1960_2026.tsv`.

## Most of them work

In the 2026 survey, 72% of the men and women aged 25 to 34 who lived with their parents had a job, and 12% were in school. `tables/3_at_home_and_at_work_2026.tsv`

## Is it the rent?

A study at Boston College compared 2007 with 2025, ages 25 to 34. The share living with parents rose 5.9 points for men and 4.9 for women. Rents, rental vacancies, inflation, jobs and wages together explain 2.7 points for men and 3.0 for women, the study estimates.

## Sources
- Men aged 25 to 29, 1970 to 1995: Census Bureau, Current Population Reports, series P-20, table 2 of the yearly report on marital status and living arrangements. The first is No. 212, page 13: https://www2.census.gov/library/publications/1971/demographics/p20-212.pdf
- Men aged 25 to 29, 1998 to 2026: Census Bureau, Current Population Survey, Annual Social and Economic Supplement, person files. The newest: https://www2.census.gov/programs-surveys/cps/datasets/2026/march/asecpub26csv.zip
- Ages 25 to 34 since 1960: Census Bureau, table AD-1: https://www2.census.gov/programs-surveys/demo/tables/families/time-series/adults/ad1.xls
- The larger survey: Census Bureau, American Community Survey, person file of 2024: https://www2.census.gov/programs-surveys/acs/data/pums/2024/1-Year/csv_pus.zip
- Median age at first marriage: Census Bureau, table MS-2: https://www2.census.gov/programs-surveys/demo/tables/families/time-series/marital/ms2.xls
- Rents, rental vacancies, inflation, jobs and wages: Geoffrey T. Sanzenbacher, "Why Are More Young Adults Living with Their Parents?", Center for Retirement Research at Boston College, September 2026: https://crr.bc.edu/wp-content/uploads/2026/09/IB_26-19.pdf

All addresses with days and checksums: `sources.tsv`.

## How to check
```
python3 build/count.py --check
sha256sum -c MANIFEST.sha256
```

It makes the four tables again from the saved rows, tests selected numbers a second way and compares every line with a number on this page (but for the list of sources and this paragraph) and ALT.txt with the saved rows and tables. In LIMITS.md it covers the shares and gaps of the two surveys, of the men out of school and of the count with every son at home. `python3 build/count.py --papers FOLDER` compares the saved rows with the official files, if you put them in FOLDER. `python3 build/draw.py` draws the card again (needs Pillow). `python3 build/larger_survey.py` counts the larger survey from its person file, `python3 build/sampling_error.py` works out the sampling error.

By hand: open report No. 212, page 13. Men aged 25 to 29, in thousands: 6,659 in all, 4,909 + 93 + 3 with a wife, 759 with their parents.

## What speaks against a big reading
- Another 15% of these men live with an unmarried partner. With a wife or a partner it's 38%, more than with their parents.
- It holds for the late twenties. Of all men aged 25 to 34, 34% live with a wife and 20% with their parents.
- It doesn't hold for women. At 25 to 29, 31% live with a spouse and 20% with their parents.
- The gap of 2026 is 4.1 points, with a standard error of 1.8. In 2025 both shares rounded to 23%.
- The larger survey shows the same order with far more answers. There the share with parents went down, from 28% in 2018 to 26% in 2024.
- Of the men who don't live with a wife, a smaller share lives with parents than in 1970: 36% against 46%. The low was 27%, in 2007.
- Unmarried college students in dorms count as living at home in this survey. Among men aged 25 to 29 recorded as out of school in 2026, 26.7% lived with parents and 23.4% with a spouse.

More: [LIMITS.md](LIMITS.md).
