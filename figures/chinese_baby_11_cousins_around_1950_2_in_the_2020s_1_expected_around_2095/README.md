# A Chinese baby had about eleven cousins around 1950, has about two in the 2020s, and is expected to have one around 2095

**Demographers estimated the living relatives of an average newborn for nearly every country. In China it went from about 11 cousins in 1950-1955 to about 2 in 2020-2025, and for 2095-2100 they expect about 1. In the United States a newborn went from about 4.5 to about 2, and a woman aged 35 to 39 from about 15 to about 10, with about 6 expected.**

![Cousins of a Chinese newborn as small figures: eleven around 1950, two in the early 2020s, one expected around 2095](CARD.png)

The first three columns are the study's own numbers. The last three are a second count made for this page: a model of the same kind, written anew and run on the newer numbers of the United Nations (2024).

| Living cousins of | Study, 1950-1955 | Study, 2020-2025 | Study, 2095-2100 | Counted again, around 1952 | around 2022 | around 2097 |
|---|---|---|---|---|---|---|
| China, a newborn girl | 10.67 | 2.30 | 1.12 | 10.9 | 2.2 | 0.8 |
| China, a woman aged 35 to 39 | 33.49 | 16.64 | 4.58 | 34.4 | 15.0 | 3.0 |
| China, a woman aged 65 to 69 | 20.90 | 26.70 | 5.53 | 22.5 | 28.6 | 4.1 |
| United States, a newborn girl | 4.49 | 2.08 | 1.50 | 4.9 | 2.2 | 1.4 |
| United States, a woman aged 35 to 39 | 15.29 | 9.69 | 5.83 | 16.4 | 9.2 | 5.4 |
| United States, a woman aged 65 to 69 | 11.63 | 11.61 | 6.23 | 13.1 | 12.9 | 6.1 |

## What it means
A cousin exists only if a parent has a brother or sister, and that brother or sister has a child. So small families in two generations in a row cut the number of cousins twice. In China most of the fall is already over: the newborn of the early 2020s has about two cousins. In the United States the fall is slower.

Cousins are also born after you are. That is why a woman in her late thirties has many more of them than a newborn.

![Cousins of an American woman aged 35 to 39 as small figures: fifteen around 1950, ten in the early 2020s, six expected around 2095](CARD_2.png)

## The family around the crib
Living relatives of an average newborn in the study. Great-grandparents become more common because people live longer.

| Relatives | 1950-1955 | 2020-2025 | 2095-2100 |
|---|---|---|---|
| China, cousins | 10.67 | 2.30 | 1.12 |
| China, aunts and uncles | 8.16 | 3.85 | 2.76 |
| China, brothers and sisters | 1.76 | 0.78 | 0.55 |
| China, grandparents | 2.79 | 3.73 | 3.89 |
| China, great-grandparents | 1.71 | 4.57 | 5.36 |
| United States, cousins | 4.49 | 2.08 | 1.50 |
| United States, aunts and uncles | 5.47 | 3.74 | 3.26 |
| United States, brothers and sisters | 1.11 | 0.83 | 0.65 |
| United States, grandparents | 3.57 | 3.71 | 3.80 |
| United States, great-grandparents | 4.10 | 5.08 | 5.37 |

The newest United Nations numbers give a little less for China's far end, 0.8 cousins instead of 1.1. Both lie inside the study's range of 0.7 to 1.5.

## What speaks against a big reading
- All of these are estimates from a model of births and deaths. They are not a count of cousins.
- The numbers for 2095 are a projection. Its authors give a range of 0.7 to 1.5 cousins for China.
- The first number rests on an assumption: that the birth and death rates of 1950 had held for a long time before. For the United States, where families had been changing, that matters more.
- Grown Chinese of the 2020s can have more cousins than those of 1950. Another team (Eberstadt and Verdery, 2023) estimates that about nine in ten Chinese in their thirties have ten or more cousins in 2020, against fewer than four in ten in 1950. The loss falls on the children. The two studies differ on that age group.
- An American woman aged 65 to 69 had as many cousins in the early 2020s as around 1950, about 12.
- More in `LIMITS.md`.

## Sources
- **The study:** Alburez-Gutierrez, Williams and Caswell, "Projections of human kinship for all countries", PNAS, December 19, 2023: https://doi.org/10.1073/pnas.2315722120
- **Its appendix, country by country:** Tables S2 (newborn), S3 (35 to 39) and S4 (65 to 69): https://pmc-oa-opendata.s3.amazonaws.com/PMC10756196.1/pnas.2315722120.sapp.pdf
- **The other estimate for China:** Eberstadt and Verdery, "China's Revolution in Family Structure", American Enterprise Institute, February 2023: https://aei.org/wp-content/uploads/2023/02/Chinas-Revolution-in-Family-Structure.pdf
- **Births and deaths for the second count:** United Nations, World Population Prospects 2024: https://population.un.org/wpp/

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` reads the rows in `sources/`, runs the second count again and stops on any changed number (needs numpy). `python3 build/draw.py` draws the cards (needs Pillow). By hand: in the appendix, column c, rows CHN and USA, on pages 29, 43, 47 and 61.
