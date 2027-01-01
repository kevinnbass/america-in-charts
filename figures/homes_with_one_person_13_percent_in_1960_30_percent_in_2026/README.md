# Homes with one person: 13% in 1960, 30% in 2026

**In 1960, 13.1% of American homes had one person in them. In 2026 it was 29.5%, the highest share in the table. Homes with five or more people went from 22.6% to 8.5%.**

![Share of American homes with one person, 13% in 1960 and 30% in 2026, and with five people or more, 23% and 8.5%](CARD.png)

| | 1960 | 1990 | 2026 |
|---|---|---|---|
| All homes, millions | 52.8 | 93.3 | 137.1 |
| One person, millions | 6.9 | 23.0 | 40.5 |
| One person, share | 13.1% | 24.6% | 29.5% |
| Five or more, millions | 11.9 | 9.7 | 11.7 |
| Five or more, share | 22.6% | 10.3% | 8.5% |

Every year: `tables/1_homes_with_one_person_and_with_five_or_more_1960_2026.tsv`. 1973 is the first year with more homes of one person than of five or more.

Counted in people instead of homes, 3.9 of 100 lived alone in 1960 and 12.0 of 100 in 2026 (homes with one person, divided by homes times people per home).

## Is it the widows?
In part. The yearly tables by age begin in 1967.

| Living alone | 1967 | 1990 | 2010 | 2026 |
|---|---|---|---|---|
| 18 to 64, millions | 5.1 | 14.0 | 20.1 | 22.2 |
| Share of all aged 18 to 64 | 4.9% | 9.2% | 10.5% | 11.1% |
| 65 and older, millions | 4.2 | 9.2 | 11.3 | 18.3 |
| Share of all 65 and older | 23.7% | 31.3% | 29.3% | 28.0% |

Of the 31 million more people who live alone than in 1967, 17 million are under 65 and 14 million are 65 or older. In both years 45% of the people living alone were 65 or older. Since 2010, 76% of the growth is 65 and older.

![Share of adults who live alone: 18 to 64, 5% in 1967 and 11% in 2026; 65 and older, 24% and 28%](CARD_2.png)

## Sources
- Census Bureau, table HH-4, Households by Size, 1960 to 2026, released November 2026.
- Census Bureau, tables AD-3, Living Arrangements of Adults, by age, 1967 to 2023, released November 2024.
- Census Bureau, public file of the March 2026 survey (Annual Social and Economic Supplement): our count by age.
- Second survey for 2025: American Community Survey, tables B11016 and B11010.
- Before 1960: "Historical Statistics of the United States" (1975), series A 335-349, read from the scan: 7.1% in 1940, 10.9% in 1950, 13.1% in 1960.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). `build/read_march_2026_file.py` counts 2026 by age again from the survey's public file.

Our count of the public file gives 40,503 thousand people living alone in 2026, table HH-4 gives 40,500. The second survey gives 29.2% for 2025, table HH-4 29.5%.

What speaks against a big reading: `LIMITS.md`.
