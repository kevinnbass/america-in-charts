# Three of every four American toolmakers are gone since 1970

**In 1970, 194,851 men in the United States worked as tool and die makers. In 2025 it was 47,549, give or take 4,266. That is 75.6% fewer.**

![195,000 men at work as toolmakers in 1970 and 48,000 in 2025, one figure for 2,000 men](CARD.png)

A toolmaker makes the thing that makes the thing: the mold that a plastic toy brick comes out of, the die that presses a car door into shape, the fixtures and gauges that a production line needs.

| Year | Toolmakers, men | Give or take (90%) | Bricklayers, men | Give or take (90%) |
|---|---|---|---|---|
| 1970 | 194,851 |  | 161,456 |  |
| 1980 | 184,253 |  | 164,102 |  |
| 1990 | 141,769* |  | 195,165* |  |
| 2010 | 55,559 | 4,552 | 136,115 | 8,834 |
| 2021 | 53,369 | 4,108 | 123,684 | 6,622 |
| 2022 | 49,108 | 3,814 | 126,494 | 7,295 |
| 2023 | 49,746 | 4,148 | 121,616 | 7,387 |
| 2024 | 44,950 | 3,539 | 113,560 | 6,942 |
| 2025 | 47,549 | 4,266 | 105,613 | 8,803 |

*1990 counts men at work and men looking for work. All other years count men at work only. The censuses of 1970 to 1990 asked a large sample; the tables used here print no margin beside the number.

Census 2000 is printed for men and women together, at work or looking for work: 121,748 toolmakers, and 212,212 bricklayers, blockmasons and stonemasons.

## Who is left
| | 1970 | 2024 |
|---|---|---|
| Middle age of the men (half are older) | 43.1 | 52.2 |
| Under 30 | 48,224 | 5,861 |
| 55 and older | 39,393 | 18,437 |

In 1970 there were as many toolmakers under 30 as there were toolmakers of any age in 2025. The ages of 1970 include men looking for work (203,655 men in all). The ages of 2024 come from 501 men in the survey file; the margins are 0.9 years for the middle age, 1,922 for the men under 30 and 2,611 for those 55 and older.

## And the bricklayers
![People in the United States grew from 203 to 342 million, bricklayers at work fell from 164,000 to 107,000](CARD_2.png)

163,608 bricklayers, men and women, were at work in 1970, and 107,062 in 2025, give or take 8,718. The country had 203,211,926 people in 1970 and 341,784,859 in 2025. So there was one bricklayer for every 1,242 people, and then one for every 3,192.

It was not a steady fall. There were more bricklayers in 1990 and in 2000 than in 1970. The drop came after 2000.

## What speaks against a big reading
- **Computers do part of the work.** Machines that follow a program cut much of the steel that hands once guided. In 2025 the survey counted 71,172 men who run or program such machines, and 323,876 male machinists. The Labor Department has 170,000 operators of such machines, men and women. Some of them do what a toolmaker did in 1970 under another name.
- **Toolmakers use these machines themselves.** The Labor Department lists it among their tasks: "Set up and operate conventional or computer numerically controlled machine tools".
- **Fewer toolmakers is not the same as fewer tools.** These tables count people. They say nothing about how many molds and dies are made, or about those bought from abroad.
- **Other counts differ.** The Labor Department has 56,700 toolmakers, men and women, in 2025. The smaller monthly labor survey has about 30,000, from 99 interviews over twelve months. And the 1970 count with men looking for work in it, 203,655, makes the fall 76.7%.
- **Most of the fall is older than 2010.** From 2010 to 2025 the number went from about 56,000 to about 48,000.
- **Fewer houses are built with brick.** Of the new single-family houses, 35% had brick as the main outside wall in 1973 and 16% in 2025. That alone would call for fewer bricklayers.
- More in `LIMITS.md`.

## Sources
- **1970 and 1980, men at work:** Census Bureau, 1980 Census of Population, PC80-1-D1-B, March 1984, table 323, pages 1-390, 1-391, 1-400, 1-401, 1-410, 1-411, 1-420 and 1-421. The four regions are added up here. The rows as printed: `sources/census_1980_table_323_rows.png`.
- **1970, ages:** Census Bureau, 1970 Census of Population, PC(2)-7A, June 1973, tables 1 and 3, pages 5, 6, 33 and 35.
- **1990:** Census Bureau, CP-S-1-1, 1992, table 1, page 8. Journeymen and apprentices added up.
- **2000:** Census Bureau, Technical Paper 65, October 2003, table 9.
- **2010 and the ages of 2024:** American Community Survey, person files, counted here.
- **2021 to 2025:** American Community Survey, tables B24114, B24115 and B24116. The tables for 2025 are of October 29, 2026.
- **The monthly labor survey:** Census Bureau, Current Population Survey, December 2025 to November 2026, counted here.
- **The job:** Labor Department, O*NET OnLine, 51-4111.00 and 51-9161.00.
- **Brick:** Census Bureau, new single-family houses by main outside wall.

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts again from the rows in `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: in table 323, the line "Tool and die makers", column 1970, employed, male, has 56,201 in the Northeast, 102,619 in the North Central region, 17,979 in the South and 18,052 in the West.
