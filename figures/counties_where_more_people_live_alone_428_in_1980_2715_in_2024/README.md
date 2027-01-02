# Counties where more people live alone than there are homes with four or more people: 428 in 1980, 2,715 in 2020 to 2024

**In 1980, 428 of 3,137 American counties (one in seven) had more people living alone than homes with four or more people. In the newest survey that covers every county, for 2020 to 2024, it is 2,715 of 3,144 (six in seven).**

![Two maps of American counties. In 1980 most are gray, more homes with four or more people. In 2020 to 2024 most are orange, more people living alone](CARD.png)

| Count | Kind | Counties | More people living alone | Share of counties | Share of all homes that stand in them | People living alone | Homes with four or more |
|---|---|---|---|---|---|---|---|
| 1980 | full census | 3,137 | **428** | 13.6% | 24.5% | 18,247,536 | 22,994,047 |
| 1990 | full census | 3,141 | **1,217** | 38.7% | 43.1% | 22,580,420 | 23,943,128 |
| 2000 | full census | 3,141 | **2,054** | 65.4% | 55.9% | 27,230,075 | 26,392,953 |
| 2010 | full census | 3,143 | **2,446** | 77.8% | 61.5% | 31,204,909 | 28,510,770 |
| 2020 | full census | 3,143 | **2,578** | 82.0% | 65.2% | 35,016,835 | 30,364,345 |
| 2020 to 2024 | survey | 3,144 | **2,715** | 86.4% | 75.3% | 37,140,836 | 28,586,341 |

A person living alone is a home with one person in it, so the two numbers can be set side by side. Homes with two or three people are in neither. The 50 states and Washington, D.C.; Puerto Rico isn't in it. Every county: `tables/3_every_county_1980_and_now.tsv`.

## Places
People living alone / homes with four or more people:

| Place | 1980 | 2020 census | 2020 to 2024 survey | 2025 survey |
|---|---|---|---|---|
| Pittsburgh (Allegheny County) | 136,533 / 140,220 | 196,626 / 91,612 | 200,796 / 84,059 | 216,261 / 78,700 |
| Chicago (Cook County) | 502,522 / 539,108 | 678,279 / 486,755 | 727,904 / 443,667 | 752,782 / 424,270 |
| Detroit (Wayne County) | 200,831 / 245,462 | 230,085 / 163,756 | 246,089 / 145,786 | 250,949 / 142,617 |
| Dallas (Dallas County) | 145,815 / 152,838 | 278,902 / 266,345 | 301,277 / 244,886 | 323,420 / 250,765 |
| Houston (Harris County) | 211,299 / 251,139 | 433,934 / 503,704 | 486,685 / 467,670 | 505,552 / 470,399 |
| Phoenix (Maricopa County) | 114,539 / 149,310 | 419,935 / 423,994 | 458,472 / 413,297 | 500,091 / 421,625 |
| Los Angeles (Los Angeles County) | 747,614 / 733,227 | 847,158 / 1,064,263 | 906,129 / 958,776 | 978,429 / 903,689 |
| Long Island, east (Suffolk County) | 52,754 / 164,078 | 113,040 / 164,818 | 114,090 / 151,482 | 110,629 / 154,364 |
| Long Island, west (Nassau County) | 59,813 / 156,756 | 89,729 / 163,332 | 87,683 / 155,384 | 90,165 / 161,982 |
| Orange County, California (Orange County) | 144,054 / 198,675 | 222,131 / 345,462 | 235,585 / 320,729 | 236,361 / 315,781 |
| Provo (Utah County) | 6,774 / 26,480 | 23,748 / 82,033 | 25,960 / 86,237 | 29,156 / 93,547 |

- **Turned:** the counties of Pittsburgh, Chicago, Detroit, Dallas, Houston and Phoenix. Houston and Phoenix were still on the old side in the 2020 census.
- **Still on the old side:** Nassau and Suffolk counties on Long Island, Orange County in California, and Utah County, where Provo is (3.3 homes with four or more for each person living alone).
- **Los Angeles went back and forth.** In 1980 it had more people living alone, from 1990 to 2020 more homes with four or more, and in the survey of 2025 more people living alone again.
- From 1980 to now 2,281 counties turned and 13 turned back.

## Every census in between
![Bars: counties with more people living alone, in every 100: 14 in 1980, 39 in 1990, 65 in 2000, 78 in 2010, 82 in 2020, 86 in 2020 to 2024](CARD_2.png)

## Who lives alone
Of the 37.1 million adults living alone in 2020 to 2024, 6.6 million were 18 to 34, 15.2 million were 35 to 64 and 15.3 million were 65 and over. So 59 of 100 were younger than 65. Of everybody aged 65 and over in a home, 27 of 100 lived alone (`tables/4_living_alone_by_age_2020_2024.tsv`).

## What speaks against a big reading
- **The newest number is a survey.** With each county's margin of error, 2,329 counties clearly have more people living alone, 242 clearly have more homes with four or more, and 573 are too close to call. The full census of 2020 has 2,578 of 3,143 (82%).
- **Counties aren't people.** Many of them are small. The counties that turned hold 75% of all homes now and held 25% in 1980.
- **People live longer.** 41 of 100 people living alone are 65 or older.
- **A home with four or more isn't always parents with children.** 98 of 100 are families, but grandparents and grown children count, too.
- **No cause is shown here.** The tables count homes. They don't say why.

More in `LIMITS.md`.

## Sources
Census Bureau: 1980 census, Summary Tape File 1A, table 33; 1990 census, Summary Tape File 1C, table H17; 2000 census, Summary File 1, table H13; 2010 census, Summary File 1, table H13; 2020 census, Demographic and Housing Characteristics File, table H9; American Community Survey, tables B11016 and B09021. Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again from the county rows in `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). `build/outlines.py` shows how the county borders were made.
