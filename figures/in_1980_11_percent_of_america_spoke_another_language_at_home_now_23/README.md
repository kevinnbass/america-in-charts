# In 1980, 11% of people in America spoke another language than English at home. In 2025 it was 23%.

**In 1980, 23.1 million of 210.2 million people aged 5 and over spoke a language other than English at home, 11.0%. In 2025 it was 74.2 million of 323.6 million, 22.9%.**

**Most of them speak English, too: 46.8 million of the 74.2 million (63%) speak it very well. 32.8 million (44%) were American citizens at birth.**

![Share of people aged 5 and over who speak another language at home, 1980 to 2025: 11%, then 14% in 1990, 18% in 2000, 21% in 2010 and 23% in 2025](CARD.png)

| Another language at home, people aged 5 and over | 1980 | 2025 |
|---|---|---|
| San Jose | 24.7% | 59.4% |
| Los Angeles | 35.1% | 56.9% |
| California | 22.6% | 44.9% |
| Nevada | 9.7% | 30.2% |
| Florida | 13.2% | 31.4% |
| United States | 11.0% | 22.9% |
| New Mexico | 37.8% | 30.6% |

People aged 5 and over who don't speak English very well: 10.2 million in 1980 (4.8%, 1 in 21) and 27.4 million in 2025 (8.5%, 1 in 12).

California, Nevada and Florida rose by the most points. The share was higher in 2025 than in 1980 in 40 of the 50 states. All years, all states: `tables/`.

![Another language at home in 1980 and 2025: San Jose 25% and 59%, Los Angeles 35% and 57%, California 23% and 45%, Nevada 10% and 30%, United States 11% and 23%](CARD_2.png)

## Sources
- U.S. Census Bureau, 1980 Census of Population, General Social and Economic Characteristics, December 1983: United States Summary, tables 236 (states) and 246 (cities); California, table 116 (cities).
- U.S. Census Bureau, "Language Use in the United States: 2011", August 2013, table 2: the country in 1980, 1990, 2000 and 2010.
- U.S. Census Bureau, "Language Use and English-Speaking Ability: 2000", October 2003, table 2: the second count for 1990 and 2000.
- U.S. Census Bureau, American Community Survey, one-year tables B16005 and C16001, 2006 to 2025. The 2025 numbers came out on October 29, 2026.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` makes the tables again from `sources/`, compares them and tests every number used. It fails when one has changed. `python3 build/draw.py` draws the two cards (needs Pillow).

By hand: in table B16005 for 2025, row 0100000US, take E001 and subtract E003 and E025 (the people who speak only English). Divide by E001.

## What speaks against a big reading
Speaking another language at home doesn't mean speaking no English: most of these people speak it very well, and that part grew from 56% in 1980 to 63% in 2025. The share who don't speak English very well has moved between 8.2% and 9.0% of people aged 5 and over since 2006. See `LIMITS.md`.
