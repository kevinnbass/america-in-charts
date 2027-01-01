# Men lived 2 years less than women in 1900. Now it's 5.

**In 1900 American men lived 2.0 years less than women. In 2025 it was 5.0: 76.8 years against 81.8. Men were catching up from 1979 to 2010. Since then they have gained nothing on women.**

![How many years less men live than women, every year from 1900 to 2025: 2 years in 1900, 7.8 in 1979, 5 in 2025](CARD.png)

| Year | Men | Women | Men live less, in years |
|---|---:|---:|---:|
| 1900 | 46.3 | 48.3 | 2.0 |
| 1920 | 53.6 | 54.6 | 1.0 |
| 1933 | 61.7 | 65.1 | 3.4 |
| 1979 | 70.0 | 77.8 | 7.8 |
| 2010 | 76.2 | 81.0 | 4.8 |
| 2021 | 73.5 | 79.3 | 5.8 |
| 2024 | 76.5 | 81.4 | 4.9 |
| 2025 | 76.8 | 81.8 | 5.0 |

Life expectancy at birth. Every year: `tables/1_every_year_1900_2025.tsv`.

## Men were catching up. Then it stopped.

![Life expectancy of men and women, 1979 to 2025: men 7.8 years less in 1979, 4.8 in 2010, 5.8 in 2021, 5.0 in 2025](CARD_2.png)

| | Men gained | Women gained |
|---|---:|---:|
| 1979 to 2010 | 6.2 years | 3.2 years |
| 2010 to 2025 | 0.6 years | 0.8 years |

From 2011 to 2025 men lived between 4.8 and 5.8 years less in every year.

## What speaks against a big reading
- The gap was wider for most of the last 80 years. The widest was 7.8 years, in 1975 and in 1979.
- 2025 is the best year on record for men, and for women.
- Biology has a part. Among more than 11,000 nuns and monks in Bavaria it was at most one year, counted from young adulthood.
- Men take more risks. In 2022, 45.6 of 100,000 men and 19.4 of 100,000 women died of drug overdoses.

More: [LIMITS.md](LIMITS.md).

## The health offices
Federal law orders eight health offices for women and none for men. One law allows an office, for American Indian men, and it says "may." The laws: [federal_law_orders_eight_health_offices_for_women_and_none_for_men](../federal_law_orders_eight_health_offices_for_women_and_none_for_men). Nothing here shows that an office lengthens or shortens a life.

## Sources
- 1900 to 2018: National Center for Health Statistics, "Death rates and life expectancy at birth": https://data.cdc.gov/d/w9j2-ggv5
- 2019 to 2024: CDC life tables, tables 2 and 3 of each year: https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Publications/NVSR/
- 2025: National Center for Health Statistics, "Mortality in the United States, 2025", Data Brief 581, December 17, 2026, as printed in two reports: FOX 5 New York, https://www.fox5ny.com/news/living-longer-us-life-expectancy-hit-another-record-high-last-year (76 years 10 months and 81 years 10 months), and https://que.com/america-just-hit-a-record-79-3-years-and-the-gains-came-from-fewer-overdoses-not-a-longevity-breakthrough/ (76.8 and 81.8). The brief itself: https://www.cdc.gov/nchs/products/databriefs/db581.htm
- Overdoses: https://data.cdc.gov/d/rdjz-vn2n
- Nuns and monks: https://ideas.repec.org/a/bla/popdev/v29y2003i4p647-676.html

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
