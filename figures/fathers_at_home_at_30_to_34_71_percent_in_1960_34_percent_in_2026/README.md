# Young dads at home: 71% in 1960, 34% in 2026

**In 1960, 71% of American men aged 30 to 34 lived with a child of their own. In March 2026 it was 34%. There are almost twice as many men that age now, and fewer of them live with their child.**

![Share of men aged 30 to 34 who live with a child of their own: 71% in 1960, 34% in 2026](CARD.png)

| Men aged 30 to 34 | 1960 | 1970 | 1980 | 1990 | 2000 | 2007 | 2015 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| Live with a child of their own | 71.0% | 72.2% | 60.8% | 49.3% | 48.3% | 48.9% | 45.0% | 32.6% | 34.2% |
| All men, millions | 5.9 | 5.7 | 8.3 | 10.9 | 9.6 | 9.6 | 10.4 | 11.8 | 11.3 |
| With their child, millions | 4.2 | 4.1 | 5.0 | 5.4 | 4.6 | 4.7 | 4.7 | 3.9 | 3.9 |

Every year counted: `tables/1_fathers_at_home_30_to_34_1960_2026.tsv`. A child of their own is a never-married son or daughter under 18 in the same home, by birth, marriage or adoption.

![Each dot is 100,000 men aged 30 to 34: 59 dots in 1960, 42 of them with their child; 113 dots in 2026, 39 of them with their child](CARD_2.png)

## Do men just become dads later?
Partly. But the older men fell, too.

| Live with a child of their own | 1960 | 1970 | 1990 | 2007 | 2026 |
|---|---|---|---|---|---|
| Men aged 30 to 34 | 71.0% | 72.2% | 49.3% | 48.9% | 34.2% |
| Men aged 35 to 39 | 74.5% | 77.3% | 61.9% | 57.9% | 48.9% |
| Men aged 40 to 44 | 69.8% | 73.0% | 58.5% | 57.4% | 56.0% |

At 40 to 44 most of the fall was over by 1990. (35 to 39 in 1960 is 74.48% before rounding.)

## Is it marriage?
A big part of it. In 1960, 79% of the men aged 30 to 34 headed a home with their wife. In 2026, 44% had a wife at home. But of those with a wife at home, 89% had a child of their own there in 1960 and 64% in 2026 (`tables/3_men_30_to_34_with_a_wife_at_home.tsv`).

## Who isn't in it
Fathers who live apart from their child, in any year. No table here says how many they are.

## Sources
- **1960:** census, report PC(2)-4A, table 5, page 37 (fathers): https://www2.census.gov/library/publications/decennial/1960/population-volume-2/41927943v2p4a-4e_ch01.pdf
- **1970:** census, report PC(2)-4A, table 6, page 39 (fathers): https://www2.census.gov/library/publications/decennial/1970/pc-2-4a/42045395v2p4a4cch01.pdf
- **1960 and 1970, all men by age:** https://www2.census.gov/programs-surveys/popest/tables/1900-1980/national/asrh/
- **1980 and 1990:** the bureau's printed reports of its March survey, P-20 No. 366, 365, 447 and 450
- **2000 and 2007 to 2026:** the public files of the same March survey, the Current Population Survey, counted here. Newest: https://www2.census.gov/programs-surveys/cps/datasets/2026/march/asecpub26csv.zip

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. For 2023 the bureau prints its own table of fathers: 4,162 thousand aged 30 to 34 and 5,521 thousand aged 35 to 39. The count here gives 4,164 and 5,521. `python3 build/read_survey.py ZIP YEAR OUTFILE` makes the rows from an official file, `python3 build/draw.py` draws the cards (needs Pillow).

What speaks against a big reading: `LIMITS.md`.
