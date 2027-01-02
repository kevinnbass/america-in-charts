# Women in ten jobs, 1970 and 2025: lawyers 5% to 42%, plumbers 1% to 2%

**In 1970, 5 of every 100 American lawyers were women. In 2025, 42 were. Among veterinarians it went from 6 to 66. Among plumbers and pipe fitters it went from 1 to 2, and among bricklayers it was 1 in both counts.**

![Women among every 100 people in the job, 1970 and 2025: veterinarians 6 and 66, pharmacists 12 and 61, lawyers 5 and 42, doctors 9 and 41, dentists 3 and 39, carpenters 1 and 3, electricians 2 and 3, plumbers 1 and 2, power linemen 1 and 2, bricklayers 1 and 1](CARD.png)

| Job | Men 1970 | Women 1970 | Women in 100, 1970 | Men 2025 | Women 2025 | Women in 100, 2025 | 90% margin, points |
|---|---|---|---|---|---|---|---|
| Veterinarians | 18,083 | 1,093 | 5.7 | 39,300 | 77,242 | **66.3** | 2.5 |
| Pharmacists | 97,893 | 13,349 | 12.0 | 145,020 | 223,315 | **60.6** | 1.7 |
| Lawyers | 252,097 | 12,655 | 4.8 | 679,369 | 494,607 | **42.1** | 1.0 |
| Doctors | 255,424 | 25,133 | 9.0 | 557,101 | 390,856 | **41.2** | 1.0 |
| Dentists | 89,974 | 2,802 | 3.0 | 120,570 | 76,930 | **39.0** | 1.9 |
| Carpenters | 916,005 | 12,118 | 1.3 | 1,075,433 | 30,466 | **2.8** | 0.4 |
| Electricians | 486,854 | 8,985 | 1.8 | 990,035 | 26,730 | **2.6** | 0.3 |
| Plumbers and pipe fitters | 397,030 | 4,142 | 1.0 | 628,077 | 13,531 | **2.1** | 0.4 |
| Power linemen | 102,643 | 1,244 | 1.2 | 127,521 | 2,108 | **1.6** | 0.7 |
| Bricklayers and stonemasons | 179,257 | 2,313 | 1.3 | 105,613 | 1,449 | **1.4** | 0.8 |

The 1970 numbers come from the Census of that year. The 2025 numbers come from the American Community Survey, the Census Bureau's yearly survey.

## What it means in plain words
In the five jobs that need a professional degree, the share of women grew by 32 to 61 points. In the five trades it grew by less than 2. Together these five trades had 2,926,679 men and 74,284 women at work in 2025, so 2.5 of every 100 were women. In 1970 it was 1.4.

![Men and women at work in five trades in 2025: carpenters 1,075,000 and 30,000, electricians 990,000 and 27,000, plumbers 628,000 and 14,000, power linemen 128,000 and 2,100, bricklayers 106,000 and 1,400](CARD_2.png)

It runs the other way, too. Of every 100 preschool and kindergarten teachers, 1.8 were men in 1970 and 2.6 in 2025.

## What the other side says
Women are kept out of these trades. Congress itself wrote of barriers: a law of October 27, 1992, the Women in Apprenticeship and Nontraditional Occupations Act, finds that "women face significant barriers to their full and effective participation in apprenticeable occupations and nontraditional occupations". It set up help for employers and unions to recruit, train and keep women in such jobs. These tables count heads. They don't measure barriers, and they don't say what would have happened without the law.

## What speaks against a big reading
- **The heads grew.** There were 13,531 women among the plumbers in 2025 and 4,142 in 1970, more than three times as many. Women electricians went from 8,985 to 26,730.
- **One building trade moved clearly more.** Among painters and paperhangers, women went from 4.0 to 10.6 of every 100. Ten more jobs, this one among them, stand in `tables/2_other_jobs_1970_and_2025.tsv`.
- **Some jobs outside the office changed a lot.** Among letter carriers, women went from 7.9 to 37.2 of every 100.
- **A second survey has more women in three of the trades.** In the Current Population Survey, December 2025 to November 2026, women are 4.1 of every 100 carpenters, 3.6 of 100 electricians and 2.5 of 100 plumbers. It has fewer among power linemen (0.4) and bricklayers (0.6).
- **For power linemen and bricklayers the change is inside the margin of the survey.**
- **No cause is in these tables.** More in `LIMITS.md`.

## Sources
- **1970:** Census Bureau, 1970 Census of Population, Subject Reports, Occupational Characteristics, PC(2)-7A, June 1973, table 1, printed pages 1, 2, 4 and 5: https://www2.census.gov/library/publications/decennial/1970/pc-2-7a/42045403v2p7a7bch01.pdf
- **2025:** Census Bureau, American Community Survey 2025, 1-year estimates, October 29, 2026, tables B24114 (all), B24115 (men) and B24116 (women): https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/
- **Second survey:** Census Bureau, Current Population Survey, basic monthly files, December 2025 to November 2026: https://www2.census.gov/programs-surveys/cps/datasets/
- **The law of 1992:** Public Law 102-530, 106 Stat. 3465: https://www.govinfo.gov/content/pkg/STATUTE-106/pdf/STATUTE-106-Pg3465.pdf

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: 12,655 / 264,752 = 4.8% and 494,607 / 1,173,976 = 42.1%; 4,142 / 401,172 = 1.0% and 13,531 / 641,608 = 2.1%.
