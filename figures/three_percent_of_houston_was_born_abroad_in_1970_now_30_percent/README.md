# 3% of Houston was foreign-born in 1970. Now it's 30%.

**In 1970, 37,501 of Houston's 1.23 million people were foreign-born, 3%. In 2025 it was 718,529 of 2.40 million, 30%.**

**In 48 of the 50 biggest cities of 1970, the share was higher in 2025.**

![Share of Houston's people who were foreign-born, 1920 to 2025: 9% in 1920, 3% in 1970, 30% in 2025, with President Johnson's words of 1965](CARD.png)

| Foreign-born | 1970 | 2000 | 2025 |
|---|---|---|---|
| Houston | 3.0% | 26.4% | 30.0% |
| Texas | 2.8% | 13.9% | 18.5% |
| United States | 4.7% | 11.1% | 14.7% |

President Lyndon Johnson signed the immigration law of October 3, 1965 with these words: "This bill that we will sign today is not a revolutionary bill. It does not affect the lives of millions. It will not reshape the structure of our daily lives, or really add importantly to either our wealth or our power."

All years, all 50 cities, Texas and the country: `tables/`.

![100 people in Houston in 1970 and in 2025: 3 and then 30 foreign-born](CARD_2.png)

## Sources
- U.S. Census Bureau, nativity tables 23 (cities) and 14 (states and the country), February 2, 2006: every census to 2000.
- U.S. Census Bureau, American Community Survey, one-year table B05003, 2006 to 2025. The 2025 numbers came out on October 29, 2026.
- LBJ Presidential Library, the speech of October 3, 1965.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` makes the tables again from `sources/`, compares them and tests every number used. It fails when one has changed. `python3 build/draw.py` draws the two cards (needs Pillow).

By hand: open `sources/census_table_23_cities.xls`, block 1970, row Houston. For 2025 add the cells E005, E010, E016 and E021 of Houston (1600000US4835000) and divide by E001.

## What speaks against a big reading
Most of the rise came before 2000. The law of 1965 is one cause among several. Houston's city limits grew. See `LIMITS.md`.
