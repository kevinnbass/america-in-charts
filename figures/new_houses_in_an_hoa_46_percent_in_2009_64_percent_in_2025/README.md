# HOAs cover 64% of new houses, up from 46% in 2009

**Of the single-family houses finished in 2009 in the United States, 46% were in a homeowners association (HOA). Of those finished in 2025, 64% were.**

![Share of newly finished single-family houses in a homeowners association, every year: 46% in 2009, 67% in 2021 and 2024, 64% in 2025](CARD.png)

| Year finished | In an HOA | Houses in an HOA | Houses outside | All new houses | Built for sale, in an HOA | By a contractor on the owner's land, in an HOA | By the owner on own land, in an HOA |
|---|---|---|---|---|---|---|---|
| 2009 | 46% | 241,000 | 279,000 | 520,000 | 62% | 20% | 12% |
| 2010 | 50% | 246,000 | 250,000 | 496,000 | 64% | 21% | 16% |
| 2011 | 49% | 219,000 | 228,000 | 447,000 | 64% | 22% | 13% |
| 2012 | 54% | 259,000 | 224,000 | 483,000 | 68% | 22% | 15% |
| 2013 | 58% | 328,000 | 242,000 | 569,000 | 71% | 25% | 12% |
| 2014 | 59% | 367,000 | 253,000 | 620,000 | 73% | 23% | 15% |
| 2015 | 60% | 390,000 | 258,000 | 648,000 | 73% | 24% | 14% |
| 2016 | 59% | 437,000 | 301,000 | 738,000 | 72% | 25% | 14% |
| 2017 | 61% | 487,000 | 308,000 | 795,000 | 73% | 28% | 16% |
| 2018 | 64% | 535,000 | 306,000 | 840,000 | 76% | 28% | 14% |
| 2019 | 62% | 558,000 | 346,000 | 903,000 | 75% | 25% | 15% |
| 2020 | 65% | 593,000 | 318,000 | 912,000 | 78% | 26% | 15% |
| 2021 | 67% | 649,000 | 321,000 | 970,000 | 78% | 28% | 12% |
| 2022 | 66% | 675,000 | 347,000 | 1,022,000 | 79% | 26% | 12% |
| 2023 | 65% | 646,000 | 353,000 | 999,000 | 80% | 26% | 11% |
| 2024 | 67% | 677,000 | 341,000 | 1,019,000 | 81% | 23% | 14% |
| 2025 | 64% | 644,000 | 361,000 | 1,005,000 | 78% | 24% | 14% |

The bureau rounds houses to the nearest thousand and works out the shares before rounding.

## What it means
In 2009 fewer than half of the new houses were in an association. In 2025 it was almost two in three. The Census Bureau describes these associations as legal entities that maintain the common areas of a development and enforce private deed restrictions, usually created when the development is built, and says that "membership is mandatory".

It counts new houses, in the year they were finished. It is not the share of all homes, of households or of sales.

## Is it only that more houses are built for sale?
![Share in a homeowners association in 2009 and 2025: built for sale 62% and 78%, by a contractor on the owner's land 20% and 24%, by the owner on own land 12% and 14%](CARD_2.png)

Partly. Houses built for sale were about 64% of all new houses in 2009 and about 72% in 2025, and they are in an association far more often. But among the houses built for sale, the share rose, too: from 62% to 78%. If the kinds of houses had the weights of 2009, the share in 2025 would be about 58% instead of 64%. (Worked out here from the rounded numbers of houses; the houses that are in none of the three groups, those built for rent among them, are a fourth group.)

## By region
| Region | 2009 | 2025 |
|---|---|---|
| Northeast | 27% | 37% |
| Midwest | 35% | 51% |
| South | 53% | 68% |
| West | 49% | 71% |

Every year: `tables/3_by_region_percent_in_an_hoa_2009_2025.tsv`.

## What speaks against a big reading
- The share was higher before: 67% in 2021 and in 2024. The 64% of 2025 is the same as in 2018.
- It didn't rise every year. It was below the year before in 2011, 2016, 2019, 2022, 2023 and 2025.
- New houses outside an association grew in number as well, from about 279,000 to about 361,000.
- On the owner's own land most new houses are still outside: 76% of those built by a contractor and 86% of those built by the owner in 2025.
- These are estimates from a sample, with a standard error of 3 points. More in `LIMITS.md`.

## Sources
- **The numbers:** Census Bureau, Homeowners' Association for New Single-Family Houses Completed, release of July 1, 2026: https://www.census.gov/construction/chars/xls/association_cust.xls
- **Day of the release:** https://www.census.gov/construction/chars/current.html
- **What the words mean:** https://www.census.gov/construction/soc/definitions.html
- **How the survey works:** https://www.census.gov/construction/soc/methodology.html
- **The question:** form SOC-QI/SF.1, page 1: https://www.census.gov/construction/pdf/socqisf.pdf

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` reads the official workbook in `sources/` again and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: in the workbook, sheet SFTotalAssoc, the shares stand in cells F10 (2009) to F26 (2025).
