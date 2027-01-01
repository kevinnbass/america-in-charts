# In 1970, 1 in 178 people in North Carolina was born abroad. In 2025 it was 1 in 10.

**In 1970, 28,620 of North Carolina's 5.08 million people were born abroad, 0.6%. In 2025 it was 1,105,839 of 11.20 million, 9.9%.**

**From 1850 to 1970, thirteen censuses in a row were under 1%. North Carolina is the only state where that's true.**

![Share of North Carolina's people born abroad, 1850 to 2025: under 1% in every census to 1970, then 5% in 2000 and 10% in 2025](CARD.png)

The five states where the share multiplied most:

| Born abroad | 1970 | 2025 | Times as high |
|---|---|---|---|
| North Carolina | 0.56% | 9.88% | 17.5 |
| Georgia | 0.72% | 11.73% | 16.3 |
| Tennessee | 0.48% | 6.76% | 13.9 |
| Arkansas | 0.43% | 5.69% | 13.2 |
| South Carolina | 0.55% | 6.62% | 11.9 |
| United States | 4.73% | 14.75% | 3.1 |

In 49 of the 50 states the share was higher in 2025 than in 1970. Montana is the other one (2.83% and 2.80%).

All years, all states, the country: `tables/`.

![1,000 people in North Carolina in 1970 and in 2025: 6 and then 99 born abroad](CARD_2.png)

## Sources
- U.S. Census Bureau, nativity table 14 (states and the country), February 2, 2006: every census from 1850 to 2000.
- U.S. Census Bureau, American Community Survey, one-year tables B05003 and B05011, 2006 to 2025. The 2025 numbers came out on October 29, 2026.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` makes the tables again from `sources/`, compares them and tests every number used. It fails when one has changed. `python3 build/draw.py` draws the two cards (needs Pillow).

By hand: open `sources/census_table_14_states.xls`, block 1970, row North Carolina. For 2025 add the cells E005, E010, E016 and E021 of North Carolina (0400000US37) and divide by E001.

## What speaks against a big reading
North Carolina started from the bottom and is still under the national share of 14.7%. People born abroad were 18% of the state's growth since 1970. No table here says why the share rose. See `LIMITS.md`.
