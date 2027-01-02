# America's two futures: seven old people for a child, or three children for an old person

**Sumter County, Florida, has 90,822 people aged 65 and older and 12,009 children under 18, more than seven to one. Utah County, Utah, has 226,526 children under 18 and 67,099 people aged 65 and older, more than three children for every old person.**

![Everybody by age in two counties: Sumter County in Florida is widest at 75 to 79 with 16 percent of its people, Utah County is widest at 20 to 24 with 13 percent and has wide bars for every age of childhood](CARD.png)

| July 1, 2025 | Sumter County, Florida | Utah County, Utah |
|---|---:|---:|
| All people | 157,772 | 759,859 |
| Children under five | 3,150 | 60,296 |
| Children under 18 | 12,009 | 226,526 |
| Aged 65 and older | 90,822 | 67,099 |
| Half of the people are younger than | 68.3 | 26.8 |

Sumter is the oldest American county with more than 1,000 people. Utah County is the youngest of the 294 counties with at least 250,000 people, and second among them by its share of children under five. 83 percent of the people there were Latter-day Saints in 2020.

## Which way the country goes
For every 100 people aged 65 and older, America had 133 children in April 2020 and 111 in July 2025. Every age in both counties and in the country: `tables/1_two_counties_by_age_2025.tsv`.

## Sources
U.S. Census Bureau, county estimates by age, April 1, 2020 and July 1, 2025. U.S. Religion Census 2020 for the Latter-day Saints.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the card (needs Pillow). `python3 build/read_census.py cc-est2025-agesex-all.csv OUT.tsv.gz` makes the county rows in `sources/` again from the official file. Addresses and checksums: `sources.tsv`.

What speaks against a big reading: `LIMITS.md`.
