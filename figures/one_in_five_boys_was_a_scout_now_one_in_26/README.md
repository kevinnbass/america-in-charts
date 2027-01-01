# 1 in 5 boys was a Scout. Now it's 1 in 26.

**At the end of 1972, 4,444,686 boys were Cub Scouts or Boy Scouts. That was 21.1% of all American boys aged 8 to 17. In 2025 the two programs had 834,153 members, 3.8%, and that number counts every girl in them as a boy.**

![Cub Scouts and Boy Scouts as a share of boys aged 8 to 17, 1970 to 2025: 21% in 1972, 4% in 2025](CARD.png)

| Cub Scouts and Boy Scouts | 1972 | 2017 | 2023 | 2025 |
|---|---|---|---|---|
| Members counted as boys | 4,444,686 | 2,080,024 | 790,406 | 834,153 (with the girls) |
| Share of boys aged 8 to 17 | 21.1% | 9.5% | 3.6% | 3.8% |
| One boy in | 5 | 10 | 28 | 26 |

At the share of 1972, 3.76 million more boys would be Cub Scouts or Boy Scouts in 2025.

## Before the bankruptcy
The Boy Scouts of America filed for bankruptcy on February 18, 2020. 82,209 unique and timely claims of sexual abuse were filed in the case. The Latter-day Saints, with about 425,000 young members in the two programs, left on December 31, 2019. Girls came into Cub Scouts in 2018 and into the troops in 2019. In 2017, before all of that, 2.1 million boys were left of 4.4 million.

![Boys in Cub Scouts and Boy Scouts in millions, 1970 to 2025, with the bankruptcy of February 2020](CARD_2.png)

## What is counted
Cub Scouts (with Tiger Cubs and Webelos) and Boy Scouts (with Varsity Scouts; since 2019 Scouts BSA). Explorers, Venturers, Sea Scouts and Learning for Life are left out of every year, because girls were in them long before 2018. The girls are taken out of 2019 to 2024. For 2025 no number of girls is printed in the report, so they are still in.

## Sources
- 1970 to 1972, and all three programs from 1960: the Scouts' 1972 Report to Congress, tables 1 and 2.
- 1985 and 1990: a study for the Carnegie Council on Adolescent Development, table 3 ("All other programs are male only").
- 2005 to 2013 and 2017: the Scouts' yearly reports. 2019: the annual report. 2020 to 2023 and the girls: slides for the local councils, 2024. 2022 and 2024: the Reports to the Nation.
- 2025: the Report to the Nation of April 2026, as Scouting America's magazine prints it.
- Boys by age: Census Bureau for 1960 to 1968, National Cancer Institute for 1969 to 2024.
- Census Bureau, Statistical Abstract, Boy Scouts and Girl Scouts, 1970 to 1999.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).

By hand for 1972: (2,489,989 + 1,954,697) / 21,109,210 = 21.1%.

What speaks against a big reading: `LIMITS.md`.
