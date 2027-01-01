# Small houses built for sale got rare: 14% in 1999, 5% in 2025

**In 1999, 14% of new single-family houses built for sale in the United States measured under 1,400 square feet. In 2025, 5% did. In numbers: about 124,000 of 885,000 houses then, 33,000 of 721,000 now.**

![Share of new single-family houses built for sale with less than 1,400 square feet, every year from 1999 to 2025: 14% in 1999, 5% in 2025](CARD.png)

The lowest share was 3%, in 2015 to 2018 and again in 2022 and 2023. Since then it has gone up to 4% and 5%.

![Number of new single-family houses built for sale with less than 1,400 square feet, every year: 124,000 in 1999, 33,000 in 2025](CARD_2.png)

## Every year

| Year finished | Share under 1,400 sq ft, built for sale | Houses under 1,400 sq ft, built for sale | All houses built for sale | Share under 1,400 sq ft, all new single-family houses |
|---|---|---|---|---|
| 1999 | 14% | 124,000 | 885,000 | 15% |
| 2000 | 13% | 114,000 | 883,000 | 14% |
| 2001 | 11% | 103,000 | 906,000 | 13% |
| 2002 | 11% | 111,000 | 967,000 | 13% |
| 2003 | 11% | 117,000 | 1,038,000 | 13% |
| 2004 | 11% | 124,000 | 1,170,000 | 12% |
| 2005 | 9% | 111,000 | 1,288,000 | 10% |
| 2006 | 8% | 105,000 | 1,293,000 | 10% |
| 2007 | 8% | 69,000 | 900,000 | 10% |
| 2008 | 8% | 45,000 | 550,000 | 13% |
| 2009 | 8% | 26,000 | 331,000 | 13% |
| 2010 | 8% | 26,000 | 330,000 | 13% |
| 2011 | 7% | 20,000 | 291,000 | 13% |
| 2012 | 5% | 17,000 | 327,000 | 11% |
| 2013 | 4% | 16,000 | 414,000 | 8% |
| 2014 | 4% | 16,000 | 450,000 | 8% |
| 2015 | 3% | 16,000 | 477,000 | 8% |
| 2016 | 3% | 17,000 | 552,000 | 7% |
| 2017 | 3% | 19,000 | 597,000 | 7% |
| 2018 | 3% | 22,000 | 638,000 | 7% |
| 2019 | 4% | 24,000 | 675,000 | 7% |
| 2020 | 4% | 26,000 | 691,000 | 7% |
| 2021 | 4% | 29,000 | 762,000 | 7% |
| 2022 | 3% | 25,000 | 774,000 | 7% |
| 2023 | 3% | 24,000 | 705,000 | 9% |
| 2024 | 4% | 32,000 | 736,000 | 10% |
| 2025 | 5% | 33,000 | 721,000 | 11% |

From 2005 on the survey uses a new sample of the offices that issue building permits. The Census Bureau asks for caution when 2004 is compared with 2005. The last column also counts houses built for rent and houses built for owners on their own land.

## What it means in plain words
- In 1999 about one in seven new houses built for sale was this small. In 2025 it was one in twenty.
- All houses built for sale went from 885,000 to 721,000, about a fifth fewer. The small ones went from 124,000 to 33,000, about three quarters fewer.
- The share is lower in every region: Northeast 11% to 2%, Midwest 18% to 8%, South 13% to 4%, West 14% to 5%.
- The house in the middle of the list, sorted by size, had 2,012 square feet in 1999, 2,540 in 2015 and 2,216 in 2025.

"Built for sale" means the builder owned the land and meant to sell the house. A townhouse counts if it has its own wall from ground to roof and its own heating and utilities. Square feet are finished space, with finished attics and basements and without garages and porches. A house of exactly 1,400 square feet isn't in the small group.

## What speaks against a big reading
- **Counting every new single-family house, the fall is much smaller: 15% to 11%.** That count adds houses built for rent and houses built for owners on their own land.
- **Where owners build for themselves, small houses gained:** 15% in 1999, 27% in 2025.
- **The start year matters.** From 2010 it is 8% to 5%. From 2019 it is 4% to 5%, and the small houses went from 24,000 to 33,000.
- These are estimates from a survey. The bureau gives a standard error of 1 percentage point for the share.
- Size isn't price. No table here says what these houses cost or who bought them, or why fewer were built. More in `LIMITS.md`.

## Sources
- **The numbers:** U.S. Census Bureau, Square Feet of Floor Area in New Single-Family Houses Completed, release of July 1, 2026: https://www.census.gov/construction/chars/xls/squarefeet_cust.xls
- **The release:** https://www.census.gov/construction/chars/current.html
- **What the words mean:** https://www.census.gov/construction/soc/definitions.html
- **How the survey works, and the new sample of 2005:** https://www.census.gov/construction/soc/methodology.html

Days and checksums: `sources.tsv`.

## How to check
The bureau's own workbook is in `sources/`. `python3 build/count.py --check` takes every number out of it again and stops on any changed digit in the tables or in the table above. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
