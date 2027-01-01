# The only child became twice as common

**In June 1976, 10.7% of American mothers aged 40 to 44 had just one child. In June 2024 it was 22.2%.**

![Share of mothers aged 40 to 44 with just one child, 1976 to 2024: 11% in 1976, 22% in 2024](CARD.png)

| Mothers aged 40 to 44 | 1976 | 1990 | 2024 |
|---|---|---|---|
| Just one child | 10.7% | 20.1% | 22.2% |
| Children a mother | 3.4 | 2.4 | 2.4 |

Most of the rise came before 1990. In every survey since, the share has been between 20.1% and 23.1%. At the share of 1976, 1.0 million fewer mothers of that age would have just one child in 2024: (22.2 - 10.7) percent of 8.9 million.

## Was 1976 only the baby boom?
Partly, and the second card shows it. Of the mothers aged 50 to 54 in the census of 1960, born from 1905 to 1910 and young in the Great Depression, 25.5% had just one child. Among the mothers of the baby boom it fell to about 11%. Then it doubled, and it has stayed there.

![Share of mothers with just one child by the year they were born, 1895 to 1984](CARD_2.png)

## From the child's side
In 2023, 15.3 million of 72.3 million children under 18 had no brother or sister in the home: 21.1%. That counts homes on one day. Some of these children have a sibling who has moved out, and some will get one later.

## What Americans call ideal
In July 2025, 4% told Gallup that one child is the ideal number for a family. 40% said two, 27% three, 11% four and 4% five or more.

## Sources
- Census Bureau, Historical Table 2, June surveys of 1976 to 2024, released August 25, 2025.
- Census Bureau, censuses of 1960 and 1970, reports PC(2)-3A, Women by Number of Children Ever Born, read from the scans.
- Census Bureau, Table C3, children by siblings in the home, 2023.
- Gallup, Americans' Ideal Family Size Remains Above Two Children, September 4, 2025.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). `build/read_june_2024_file.py` counts 2024 again from the survey's public file.

Three roads to 2024: the historical table, table 1 of the 2024 release, and our count of the survey file. Each gives 22.2%. Two roads to 1976: the survey of 1976, and the census of 1970, in which 10.7% of the mothers born from 1930 to 1935 had one child.

What speaks against a big reading: `LIMITS.md`.
