# 37% of men said they hunt in 1977. In 2024, 21%.

**In 1977, 37.4% of American men said that they go hunting. In 2024 it was 21.1%. Among men under 35 it fell from 45.0% to 19.6%.**

![Share of men and women who say they go hunting, 1977 to 2024: men 37% and 21%, women 8% and 7%](CARD.png)

| Go hunting | 1977 | 1996 | 1998 | 2010 | 2018 | 2024 |
|---|---|---|---|---|---|---|
| Men | 37.4% | 31.0% | 23.5% | 25.5% | 21.6% | 21.1% |
| Men under 35 | 45.0% | 33.1% | 22.3% | 22.8% | 19.5% | 19.6% |
| Men 55 and older | 20.4% | 25.7% | 22.8% | 24.1% | 22.4% | 23.1% |
| Women | 8.1% | 5.4% | 5.4% | 3.7% | 5.2% | 7.0% |

- From 1977 to 1996, between 27% and 37% of men said yes in every survey. Since 1998 it has been between 17% and 25%.
- Among men aged 55 and older it didn't fall.

All 27 surveys: `tables/1_every_survey_1977_2024.tsv`.

![Share of men who say they go hunting: men under 35 45% in 1977 and 20% in 2024, men 55 and older 20% and 23%](CARD_2.png)

## Country and city
| Where men lived at 16 | 1977 to 1989 | 2022 and 2024 |
|---|---|---|
| Open country or farm | 45.8% | 41.8% |
| Town under 50,000 | 33.4% | 24.2% |
| City of 50,000 or more, or suburb | 20.8% | 12.9% |

Men who grew up in open country or on a farm went from 31% to 15% of all men (`tables/2_men_by_the_place_they_grew_up_in.tsv`).

## Licenses
The states together counted 16.7 million holders of a paid hunting license at the top, in the early 1980s, and 15.8 million for 2024 (`tables/3_license_holders.tsv`). A hunter with a license in two states counts in both. America grew by more than 100 million people in that time.

## School money for hunting classes
In 2022 Congress banned federal school money for training with dangerous weapons. The Education Department read that to cover archery and hunting classes. On September 26, 2023 the House voted 424 to 1 to allow them (216 Republicans and 208 Democrats for it), and on October 6, 2023 it was law.

## Sources
- General Social Survey, NORC at the University of Chicago: 1972-2024 cumulative file, Release 3a, July 2026, question HUNT, weight WTSSPS. Our count.
- U.S. Fish and Wildlife Service and Census Bureau, 2016 National Survey of Fishing, Hunting, and Wildlife-Associated Recreation.
- Fully Drawn Research and LandTrust, both for the federal numbers of license holders.
- House Report 118-207, roll call 407 of 2023, Public Law 118-17.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). `build/read_sources.py gss7224_r3a.dta` makes the counts in `sources/` again from the official file (needs numpy).

What speaks against a big reading: `LIMITS.md`.
