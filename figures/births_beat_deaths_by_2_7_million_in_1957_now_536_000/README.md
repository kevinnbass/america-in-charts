# Births beat deaths by 2.7 million in 1957. Now it's 536,000.

**In the year to June 30, 1957, America had 4.31 million births and 1.58 million deaths: 2.73 million more births. In the year to June 30, 2026, it had 3.58 million births and 3.05 million deaths: 536,225 more births, in a country with twice as many people.**

**In the 1950s, births minus deaths made 9 of every 10 people America gained. Since April 2020 it's fewer than 1 in 4. The rest was net immigration.**

![Births minus deaths in the United States each year, 1941 to 2026: 2.7 million in 1957, 536,000 in 2026](CARD.png)

| Year to June 30 | Births | Deaths | Births minus deaths | Net immigration |
|---|---|---|---|---|
| 1957 | 4,312,000 | 1,581,000 | 2,731,000 | 350,000 |
| 2024 | 3,608,832 | 3,093,940 | 514,892 | 2,734,459 |
| 2025 | 3,632,833 | 3,106,340 | 526,493 | 1,256,385 |
| 2026 | 3,582,967 | 3,046,742 | 536,225 | -28,344 |

All years since 1941: `tables/`.

![Births minus deaths and net immigration each year, 1941 to 2026](CARD_2.png)

## Which count is used
The newest one: Vintage 2026, released by the Census Bureau on December 17, 2026. Each new count replaces the older ones back to 2020. The differences are large: net immigration in the year to June 2023 was first put at 1,138,989 and now stands at 2,264,060 (`tables/3_how_the_newest_years_were_revised.tsv`). The next count will change these numbers again.

## Sources
- U.S. Census Bureau, Vintage 2026 population estimates: 2020 to 2026.
- U.S. Census Bureau, Vintage 2020 population estimates: 2011 to 2020.
- U.S. Census Bureau, Statistical Abstract 2012 (table 4) and 2000 (table 4): 2001 to 2009 and 1988 to 1999.
- U.S. Census Bureau, Current Population Reports P-25, No. 1023 (1988) and No. 706 (1977): 1971 to 1987 and 1941 to 1970. Both printed pages are in `sources/`.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` makes the tables again from `sources/`, compares them and tests every number used. It fails when one has changed. `python3 build/draw.py` draws the two cards (needs Pillow).

By hand: open `sources/census_p25_706_table_1.png`, lower block, row 1956-1957. Then `sources/NST-EST2026-ALLDATA.csv`, first row, columns NATURALCHG2026 and INTERNATIONALMIG2026.

## What speaks against a big reading
Deaths rose because the country is bigger and older. 1957 is the highest year. In the newest year births minus deaths was the only source of growth. See `LIMITS.md`.
