# In 1970, 7% of children in America were born in another country or had a parent who was. In 2025 it was 26%.

**17.7 million children lived with a parent born in another country in 2025. 85% of them were American citizens at birth.**

![Share of children with a parent born in another country (1970: or born there themselves), 1970 to 2025: 7% in 1970, 13% in 1990, 19% in 2000, 26% in 2025](CARD.png)

| | 1970 | 1990 | 2000 | 2006 | 2018 | 2025 |
|---|---|---|---|---|---|---|
| Children with a parent born in another country (1970: or born there themselves), percent | 7 | 13 | 19 | 23 | 26 | 26 |

## By state
In 1990 there were 3 states where at least 1 in 5 children lived with a parent born in another country: California, Hawaii and New York. In 2000 there were 9. In 2025 there were 21.

![The states where at least 1 in 5 children live with a parent born in another country: 3 in 1990, 21 in 2025](CARD_2.png)

Every year and every state: `tables/`.

## Sources
- U.S. Census Bureau, "1970 Census of Population, National Origin and Language", table 1.
- U.S. Census Bureau, "Changes in the Lives of U.S. Children: 1990-2000", November 2005, table 2 and table P2.
- U.S. Census Bureau, American Community Survey, one-year table B05009, 2006 to 2025, and B09001 for 2025. The numbers for 2025 came out on October 29, 2026.
- Donald J. Hernandez, "Demographic Change and the Life Circumstances of Immigrant Families", 2004, note 4: 28% in 1910, 6% in 1960.
- Second count: the public file of the March 2026 survey.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). `python3 build/count_march_2026.py asecpub26csv.zip` repeats the second count from the public file.

By hand: in table B05009 for 2025, row 0100000US, add the cells E007, E010, E017, E025, E028 and E035 and divide by E001.

What speaks against a big reading: `LIMITS.md`.
