# America lost its big families

**In June 1976, 35.9% of American women aged 40 to 44 had four or more children. In June 2024 it was 12.6%.**

![Share of women aged 40 to 44 with four or more children, 1976 to 2024: 36% in 1976, 13% in 2024](CARD.png)

| Women aged 40 to 44 | 1976 | 1990 | 2024 |
|---|---|---|---|
| Four or more children | 35.9% | 12.8% | 12.6% |
| Exactly two children | 21.7% | 35.0% | 33.5% |

Nearly the whole fall came before 1990. Since then the share has been between 9.6% (1998) and 13.2% (2018). At the share of 1976, 2.5 million more women of that age would have had four or more children in 2024: (35.9 - 12.6) percent of 10.946 million.

## Was 1976 only the baby boom?
The census of 1960 asked women how many children they had ever had. Of the women aged 50 to 54, born from 1905 to 1910 and young in the Great Depression, 20.4% had four or more. That was the lowest of the five age groups from 40 to 64. Every one of them is above 2024.

![Share of women with four or more children by the year they were born, 1895 to 1984](CARD_2.png)

## What Americans call ideal
Gallup asks what number of children is ideal for a family. Three or more: 70% in 1967, 29% in 1990, 42% in 2025 (`tables/3_three_or_more_children_is_ideal_gallup.tsv`). Gallup writes: "High costs for housing, child care, healthcare and higher education, coupled with delayed marriage and parenthood, birth control and declining religiosity, are likely among the factors holding down birth rates despite a continued preference for more children."

## Sources
- Census Bureau, Historical Table 2, June surveys of 1976 to 2024, released August 25, 2025.
- Census Bureau, census of 1960, report PC(2)-3A, Women by Number of Children Ever Born, tables 1 to 3, read from the scan.
- Gallup, Americans' Ideal Family Size Remains Above Two Children, September 4, 2025.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). `build/read_june_2024_file.py` counts 2024 again from the survey's public file.

Three roads to 2024: the historical table, table 1 of the 2024 release, and our count of the survey file. Each gives 12.6%. For the 1970s, the National Center for Health Statistics gives 37% of women born in 1935, from birth records.

What speaks against a big reading: `LIMITS.md`.
