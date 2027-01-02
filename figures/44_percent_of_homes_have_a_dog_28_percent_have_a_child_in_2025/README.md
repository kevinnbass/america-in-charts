# More American homes have a dog than a child

**In 2025, 44 percent of American homes had a dog, and 28 percent had anybody under 18 living there.**

![Two squares of 100 homes each: 44 of 100 American homes had a dog in 2025, 28 of 100 had a child under 18](CARD.png)

| American homes | 2018 | 2025 |
|---|---:|---:|
| With a dog | 43.2% | 43.6% |
| Homes asked about their pets, margin in points | 1,147, 3.1 | 1,043, 4.4 |
| With somebody under 18 | 30.2% | 28.0% |

The General Social Survey asks one adult in each home. To count homes and not people, each answer is weighted by the survey's weight divided by the number of adults in the home.

Of the 634 people with a pet of any kind in 2025, 81 percent said that they "almost always" consider it a member of the family.

## Sources
Dogs: General Social Survey 2018, and its follow-up of 2025, which stands in the file under the year 2024. Children in 2018: Census Bureau, Current Population Survey, table H2, 38,529,000 of 127,586,000 homes. Children in 2025: Census Bureau, American Community Survey, table B11005, 37,491,003 of 134,063,422 homes.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the card (needs Pillow). `python3 build/read_survey.py gss7224_r3a.dta OUTFILE pets` makes the rows in `sources/` again from the official file. Addresses and checksums: `sources.tsv`.

What speaks against a big reading: `LIMITS.md`.
