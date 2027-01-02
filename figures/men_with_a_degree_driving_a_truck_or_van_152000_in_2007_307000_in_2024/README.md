# American men with a degree who drive a truck or make deliveries: 152,000 in 2007, 307,000 in 2024

**In 2007 about 152,000 American men with a bachelor's degree or more drove a truck or made deliveries for a living. In 2024 it was about 307,000, twice as many. The typical one who worked full time all year made $55,839, and the typical driver without a degree made the same.**

![Men with a bachelor's degree or more who drive a truck or make deliveries for a living, 2007 to 2024: 152,000 in 2007, 307,000 in 2024, next to 118,000 dentists](CARD.png)

Men with a bachelor's degree or more, by the job they work in:

| Year | Truck and van drivers | Margin of error | Of them born American | Electrical engineers | Mechanical engineers | Dentists |
|---|---|---|---|---|---|---|
| 2007 | **151,721** | 7,782 | 112,230 | 161,812 | 157,156 | 127,856 |
| 2008 | 159,339 | 8,210 | 120,376 | 166,875 | 163,130 | 128,161 |
| 2009 | 142,782 | 7,299 | 106,193 | 157,994 | 141,781 | 126,751 |
| 2010 | 126,543 | 7,181 | 96,487 | 166,434 | 141,877 | 121,886 |
| 2011 | 144,494 | 8,544 | 110,703 | 160,459 | 135,972 | 127,872 |
| 2012 | 165,426 | 8,500 | 121,211 | 153,062 | 145,747 | 122,007 |
| 2013 | 171,021 | 8,439 | 131,356 | 149,020 | 161,976 | 117,818 |
| 2014 | 194,652 | 9,193 | 144,055 | 143,892 | 163,362 | 122,646 |
| 2015 | 197,507 | 9,444 | 142,895 | 154,165 | 169,984 | 112,153 |
| 2016 | 207,229 | 10,001 | 152,440 | 147,857 | 192,577 | 116,858 |
| 2017 | 217,465 | 10,681 | 158,535 | 157,198 | 181,134 | 111,098 |
| 2018 | 227,463 | 10,926 | 162,467 | 144,765 | 204,829 | 111,536 |
| 2019 | 247,767 | 11,811 | 178,228 | 197,824 | 242,686 | 122,476 |
| 2021 | 255,852 | 11,959 | 179,840 | 211,292 | 254,540 | 123,231 |
| 2022 | 255,817 | 12,930 | 179,009 | 207,640 | 258,074 | 118,817 |
| 2023 | 283,450 | 11,477 | 187,217 | 210,785 | 272,324 | 114,066 |
| 2024 | **307,145** | 13,040 | 197,109 | 218,167 | 284,918 | 118,123 |

2020 is left out. The margin is the Census Bureau's 90 percent margin.

## What it means in plain words
The group is the Census Bureau's job "Driver/sales workers and truck drivers": truck drivers, van and delivery drivers, and drivers who sell from the truck. In 2024 more men with a degree worked in it than as electrical engineers, and 2.6 for every man who was a dentist.

Of every 1,000 working men with a degree, 6.8 drove in 2007 and 9.6 in 2024. Of all men in the job, 4.8 percent had a degree in 2007 and 8.6 percent in 2024.

![Typical pay of men working full time all year in 2024: $55,839 for truck and delivery drivers with a degree, $55,839 for those without one, $101,525 for all men with a degree](CARD_2.png)

| Typical pay, men, full time all year | 2022 | 2023 | 2024 |
|---|---|---|---|
| Drivers with a degree | $52,116 | $54,034 | $55,839 |
| Drivers without a degree | $52,116 | $54,034 | $55,839 |
| All men with a degree | | | $101,525 |

Typical means the median: half made more, half made less. Each year is in its own dollars.

## Women with a degree
| | 2007 | 2024 |
|---|---|---|
| Of 1,000 women with a degree at work, secretaries | 28.1 | 19.1 |
| Women with a degree: secretaries and administrative assistants | 574,597 | 657,265 |
| Women with a degree: lawyers, judges | 334,878 | 521,795 |

In number there were more secretaries with a degree in 2024 than in 2007, and more than lawyers and judges. As a share of working women with a degree they became fewer.

## What the other side says
Many of these drivers were born abroad, and some may have earned the degree there. 26 percent were immigrants in 2007 and 36 percent in 2024. Without the immigrants it is 112,000 and 197,000, up 76 percent.

There are also more men with a degree. Those at work grew by 43 percent, and the drivers among them by 102 percent.

## What speaks against a big reading
- **It's a small part.** In 2024 about 1 in 100 working men with a degree drove a truck or made deliveries.
- **Most men with a degree make far more.** The typical one working full time all year made $101,525.
- **Mechanical engineers are about as many.** 284,918 against 307,145 in 2024, and in 2007, 2008, 2010 and 2022 there were more of them than drivers.
- **It fell before it rose,** to 127,000 in 2010.
- **No cause is in these files.** More in `LIMITS.md`.

## Sources
- U.S. Census Bureau, American Community Survey, public use person records, one file a year, for example https://www2.census.gov/programs-surveys/acs/data/pums/2024/1-Year/csv_pus.zip
- The same, code books 2007 and 2024: https://www2.census.gov/programs-surveys/acs/tech_docs/pums/data_dict/
- The same, table B24115, men by job, 2024 and 2025: https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b24115.dat

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts again from `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). To begin at the Census files: `build/tally.c` reads one person file and adds up the weights by sex, job and degree. By hand: 307,145 / 151,721 = 2.02.
