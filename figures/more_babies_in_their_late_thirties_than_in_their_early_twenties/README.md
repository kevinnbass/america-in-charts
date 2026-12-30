# Women in America now have more babies in their late thirties than in their early twenties

In 2025, women aged 35 to 39 had 641,300 babies and women aged 20 to 24 had 586,771. Per 1,000 women that is 55.2 births against 52.3. In 1977 the early twenties led by nine babies to one. They led in every year from 1933, when the count by age begins for the whole country, to 2023.

![Births a year per 1,000 women, 1940 to 2025: ages 20 to 24 fall from 261 in 1957 to 52.3, ages 35 to 39 stand at 55.2](CARD.png)

| Year | Births per 1,000 women, 20 to 24 | Births per 1,000 women, 35 to 39 | Babies at 20 to 24 for each baby at 35 to 39 |
|---|---|---|---|
| 1957 | 260.6 | 59.9 | 3.7 |
| 1977 | 112.9 | 19.2 | 9.5 |
| 2007 | 105.4 | 47.6 | 2.2 |
| 2024 | 55.8 | 54.3 | 0.98 |
| 2025 | 52.3 | 55.2 | 0.91 |

In 20 states and the District of Columbia the late thirties already had the higher rate in 2024. Massachusetts: 68.9 against 24.6. Mississippi stands at the other end: 35.9 against 87.0.

`card_2_every_year.png` has one bar for each year from 1933. `card_3_every_state.png` has every state. `card_4_spare_two_hills.png` sets 1970 beside 2025 at every single age.

## Tables
| File | What it holds |
|---|---|
| tables/1_rates_by_age_1940_2025.tsv | births per 1,000 women in eight age groups, and children per woman (sum of the rates times five years) |
| tables/2_rank_of_each_age_1940_2025.tsv | place of each age group by its rate: the early twenties are first from 1940 to 1982 and fourth in 2025 |
| tables/3_rates_by_single_year_1970_2025.tsv | births, women and rate at each age from 15 to 49 |
| tables/4_babies_20_24_and_35_39.tsv | share of all babies, and how many at 20 to 24 for each one at 35 to 39, 1933 to 2025 |
| tables/5_first_babies_1970_2025.tsv | mean age of first-time mothers, and how many were under 25 or 30 and older |
| tables/6_second_count_2020_2025.tsv | the rates divided again: birth records by the Census Bureau's newest counts of women |
| tables/7_children_per_woman_lost_and_gained_1970_2025.tsv | what each age group lost or gained since 1970 |
| tables/8_states_2024.tsv | both rates in every state, sorted by the lead of the late thirties |
| tables/9_birthplace_of_mother_2024_2025.tsv | babies in the two age groups by where the mother was born |

## Sources
| Source | Address |
|---|---|
| CDC, birth rates by age of mother, 1940 to 2018 | https://data.cdc.gov/d/yt7u-eiyg |
| CDC, birth rates by age of mother, 2016 to 2024 | https://data.cdc.gov/d/daba-4vfq |
| CDC, Vital Statistics Early Release, the 2025 rates and the months to October 2026 | https://data.cdc.gov/d/uy5v-d493 |
| CDC, share of births by age of mother, 1933 to 2018 | https://data.cdc.gov/d/isx2-c2ii |
| CDC, User Guide to the 2025 Natality Public Use File, final 2025 births and rates | https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/DVS/natality/UserGuide2025.pdf |
| CDC, Births in the United States, 2025, Data Brief 571, October 2026 | https://www.cdc.gov/nchs/products/databriefs/db571.htm |
| CDC, Births: Final Data for 2024, June 9, 2026, Table 6: rates by age in every state | https://www.cdc.gov/nchs/data/nvsr/nvsr75/nvsr75-02.pdf |
| CDC, Data Brief 556, state rates at 30 to 34 and 35 to 39 (used to check Table 6) | https://www.cdc.gov/nchs/products/databriefs/db556.htm |
| CDC, birth records of 1970 and 2019 to 2025 | https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/DVS/natality/ |
| Census Bureau, women by single year of age, 2020 to 2025 | https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/national/asrh/ |
| Census Bureau, women by single year of age, 1957, 1970, 1977 | https://www2.census.gov/programs-surveys/popest/tables/1900-1980/national/asrh/ |
| Census Bureau, table MS-2, median age at first marriage | https://www2.census.gov/programs-surveys/demo/tables/families/time-series/marital/ms2.xls |

`sources.tsv` has each saved file with its day and its sha256.

## How to check
```
python3 build/make.py --check
```

It computes every table again from the saved files and tests each number of the cards and the text. `python3 build/make.py` draws the cards (needs matplotlib). `build/count_records.sh` counts the births in CDC's own record files again.

These numbers were reached a second way. CDC's 3,612,012 birth records of 2025, divided by the Census Bureau's women, give the published rate at every age group from 20 to 44. The 1970 records give the published shares and the published mean age at first birth, 21.4. For 1957 and 1977, births times share divided by Census women comes within 3 percent of the published rates. The state rates at 35 to 39 are the same in two CDC reports, for all 50 states and the District of Columbia.

## What speaks against a big reading
- **The late thirties are no boom.** Their rate was 59.9 in 1957. It fell to 19.0 in 1978 and came back to 55.2.
- **First babies still come more often in the early twenties:** 345,373 against 158,154 at 35 to 39 in 2025. The late thirties lead because of second, third and later children.
- **Among mothers born in the 50 states the early twenties still lead:** 472,940 babies against 439,071 in 2025. Mothers born elsewhere, U.S. territories included, had 104,912 and 188,219. For 22,929 babies in the two age groups the birthplace isn't stated. [The table](tables/9_birthplace_of_mother_2024_2025.tsv), counted in CDC's birth records with `build/count_birthplace.sh`.
- **It isn't so in every group.** In 2025 the early twenties still lead among Black women (60.2 against 50.0) and Hispanic women (70.1 against 55.7).
- **The baby boom explains a part of the nine to one.** In 1977 there were 10.2 million women aged 20 to 24 and 6.3 million aged 35 to 39. By rates the lead was 5.9 to one.
- **Women have fewer children in all.** At the rates of 1977 a woman would have 1.79 children, at the rates of 2025 1.58. The late thirties rose, but the early twenties fell by more.
- See LIMITS.md for the year in which the lines cross.
