# America went from 19 million more people than bedrooms to 36 million more bedrooms than people

**In 1980, 221 million people lived in homes with 202 million bedrooms. In 2025, 333 million lived in homes with 370 million bedrooms. In 2000, the two numbers were almost the same.**

![People living in homes and the bedrooms in those homes, 1980 to 2025: 221 and 202 million in 1980, 274 and 274 million in 2000, 333 and 370 million in 2025](CARD.png)

| Year | People in lived-in homes | Bedrooms in those homes | Bedrooms minus people |
|---|---|---|---|
| 1980 | 221.0 million | 201.7 million | -19.3 million |
| 1990 | 241.5 million | 235.4 million | -6.1 million |
| 2000 | 273.6 million | 273.6 million | -0.1 million |
| 2010 | 301.4 million | 313.3 million | +12.0 million |
| 2011 | 303.6 million | 314.1 million | +10.5 million |
| 2012 | 305.9 million | 317.2 million | +11.3 million |
| 2013 | 308.1 million | 318.3 million | +10.2 million |
| 2014 | 310.8 million | 321.0 million | +10.2 million |
| 2015 | 313.3 million | 323.3 million | +10.0 million |
| 2016 | 315.0 million | 325.6 million | +10.6 million |
| 2017 | 317.6 million | 330.3 million | +12.7 million |
| 2018 | 319.1 million | 334.0 million | +14.9 million |
| 2019 | 320.2 million | 337.8 million | +17.6 million |
| 2021 | 324.1 million | 352.6 million | +28.5 million |
| 2022 | 325.1 million | 358.2 million | +33.1 million |
| 2023 | 326.7 million | 362.0 million | +35.3 million |
| 2024 | 331.7 million | 366.5 million | +34.8 million |
| 2025 | 333.3 million | 369.7 million | +36.4 million |

Every home with five or more bedrooms counts as five, in every year, because the 1980 census stopped counting there. So the 36 million of 2025 is a little low. The years 1980, 1990 and 2000 are censuses; from 2010 it is the Census Bureau's yearly American Community Survey. The bureau put out no standard tables of it for 2020. Exact numbers: `tables/1_people_and_bedrooms_1980_2025.tsv`.

## What it means
In 1980 there were 91 bedrooms for every 100 people at home. In 2025 there were 111. People had to share rooms in 1980, as couples and as children. In 2025 the country could give every person at home a room and have 36 million left.

Empty homes, vacation homes, dormitories and nursing homes are in none of these numbers.

## Who lives in the big homes
![Homes with four or more bedrooms: 671,000 with one person and 985,000 with four or more children in 1980, 3.3 million and 1.0 million in 2020 to 2024](CARD_2.png)

| | 1980 | 2020 to 2024 |
|---|---|---|
| All homes with four or more bedrooms | 11,385,900 | 30,499,317 |
| One person lives there | 671,000 | 3,333,133 |
| One person, aged 65 or older | 331,800 | 1,641,224 |
| One person, who owns it | 584,100 | 2,931,928 |
| Two people | 1,998,500 | 9,162,596 |
| A parent with own children under 18 | 7,010,100 | 12,075,633 |
| A parent with four or more | 984,900 | 1,035,124 |
| All families with four or more children, in homes of any size | 2,388,300 | 1,994,519 |
| Of these, with two bedrooms or fewer | 385,100 | 225,273 |

The rows from the second to the seventh are parts of the first row, and some overlap: a person who lives alone can be 65 and an owner. The country has 19 million more lived-in homes with four or more bedrooms than in 1980. The families with four or more children living in them went up by about 50,000.

## What the other side says
- **Most people alone in big homes are older, and they raised their children there.** About half are 65 or older, and 88 of 100 own the home. But it was about half in 1980, too (49 of 100 in both). The survey doesn't ask whether somebody raised children in the home.
- **Couples share a room.** They do, so 19 million more people than bedrooms in 1980 doesn't mean that 19 million had no place to sleep, and 36 million more bedrooms in 2025 isn't the number of rooms that stand empty.
- **Big families don't live more crowded than they did.** True. Families with four or more children in homes with two bedrooms or fewer went from about 385,000 to about 225,000.

## What speaks against a big reading
- The number of big families in big homes didn't fall. It is the homes that multiplied, and people alone filled far more of them.
- The question changed. In 1980 it was rooms "used mainly for sleeping", now it is rooms that "would be listed as bedrooms". A bedroom used as an office counts now.
- It didn't rise every year: the gap was smaller in 2015 than in 2010, and smaller in 2024 than in 2023.
- These are estimates from samples. Nothing here says why families got smaller or homes got bigger. More in `LIMITS.md`.

## Sources
- **1980:** Census Bureau, 1980 census, 1 in 100 public sample: https://www2.census.gov/census_1980/pums_1980_b/80PUMS_B.ZIP ; its manual: https://www2.census.gov/prod2/decennial/documents/D1-D80-PUMS-14-TECH.pdf
- **1990:** Census Bureau, 1990 census, 1 in 100 public sample: https://www2.census.gov/census_1990/pums_1990_b/
- **2000:** Census Bureau, Census 2000, Summary File 3, tables H15 and H42: https://www2.census.gov/census_2000/datasets/Summary_File_3/0_National/
- **2010 to 2025:** Census Bureau, American Community Survey, tables B25008 and B25042: https://www2.census.gov/programs-surveys/acs/summary_file/
- **Who lives in the big homes, 2020 to 2024:** Census Bureau, American Community Survey, five-year public sample: https://www2.census.gov/programs-surveys/acs/data/pums/2024/5-Year/csv_hus.zip
- **What a bedroom is now:** https://www2.census.gov/programs-surveys/acs/tech_docs/subject_definitions/2024_ACSSubjectDefinitions.pdf

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts again from the rows in `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). `python3 build/extract.py FOLDER` takes the rows out of the official files. By hand for 2025: in table B25042, multiply the homes with one, two, three, four and five or more bedrooms by 1, 2, 3, 4 and 5, for owners and renters, and add them up; table B25008 has the people.
