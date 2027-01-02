# In most American counties, old people now outnumber the children

**In April 2020, 1,093 of 3,144 American counties had more people aged 65 and older than children under 18. In July 2025 it was 1,710, more than half. The states went from 5 to 17.**

![Map of every American county: 1,093 counties had more people aged 65 and older than children in 2020, 1,710 of 3,144 in 2025; the new ones lie in every part of the country](CARD.png)

| | April 1, 2020 | July 1, 2025 | Change |
|---|---:|---:|---:|
| Counties with more people aged 65 and older than children | 1,093 | 1,710 | +617 |
| States with more people aged 65 and older than children | 5 | 17 | +12 |
| Americans aged 65 and older | 55,628,091 | 64,617,088 | +8,988,997 |
| Americans under 18 | 73,822,227 | 72,021,348 | -1,800,879 |

In 2020 the five states were Florida, Maine, New Hampshire, Vermont and West Virginia. The 17 of 2025 are these five without exception, and Connecticut, Delaware, Hawaii, Massachusetts, Michigan, Montana, New Mexico, Oregon, Pennsylvania, Rhode Island, South Carolina and Wisconsin.

Among the counties that changed sides are Queens in New York, Honolulu in Hawaii and Cuyahoga County (Cleveland) in Ohio. 7 counties went the other way. Every county: `tables/3_every_county.tsv`.

## The same count on last year's file
The Census Bureau counted the same thing for 2020 and 2024 in its release of June 26, 2025: 983 and 1,411 counties, 3 and 11 states. Our program gives exactly these numbers on the file of that year. The file of 2026 changed the estimates of earlier years, too, so its numbers for 2020 are higher. All numbers on this page come from the file of 2026.

## Source
U.S. Census Bureau, Annual County Resident Population Estimates by Selected Age Groups and Sex, April 1, 2020 to July 1, 2025. Under 18 is everybody minus the people aged 18 and older, and equals the bureau's own three groups (under 5, 5 to 13, 14 to 17).

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the card (needs Pillow). `python3 build/read_census.py cc-est2025-agesex-all.csv OUT.tsv.gz` makes the rows in `sources/` again from the official file. Addresses and checksums: `sources.tsv`.

What speaks against a big reading: `LIMITS.md`.
