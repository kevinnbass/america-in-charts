# Homes raising a child: 49% in 1960, 24% in 2026

**In 1960, the head of the home was raising his or her own child under 18 in 49% of American homes. In 2026 it was 24%, the lowest share since the yearly series began in 1950.**

![The share of American homes whose head is raising his or her own child under 18 fell from 49% in 1960 to 24% in 2026](CARD.png)

| | 1950 | 1960 | 1980 | 2000 | 2026 |
|---|---|---|---|---|---|
| All homes, millions | 43.6 | 52.8 | 80.8 | 104.7 | 137.1 |
| Homes raising a child, millions | 20.3 | 25.7 | 31.0 | 34.6 | 33.5 |
| Share | 46.7% | 48.7% | 38.4% | 33.0% | 24.4% |

All 77 years: `tables/1_homes_raising_a_child.tsv`.

![All American homes went from 53 million in 1960 to 137 million in 2026, homes raising a child from 26 to 34 million](CARD_2.png)

## Is it only that homes are smaller and people live longer?
No. Leave out homes, and leave out everybody 65 and older:

| | 1950 | 1960 | 2025 |
|---|---|---|---|
| Kids under 18, millions | 47.3 | 64.5 | 72.0 |
| Adults 18 to 64, millions | 92.6 | 99.5 | 205.1 |
| Kids for every 100 adults under 65 | 51 | 65 | 35 |

Older householders and people living alone do explain a part of the fall in the share of homes. How large a part isn't counted here.

## Sources
- U.S. Census Bureau, Current Population Survey, historical tables FM-1 (families with own children), HH-1 (homes) and HH-6 (people per home), released November 17, 2026. The newest ones.
- Ages of the whole country: Census Bureau estimates for July 1 of 1950, 1960 and 2025.
- Everybody and everybody 18 and older, July 1, 2026: Census Bureau, released December 2026. It gives 71.2 million kids. The ages from 18 to 64 aren't out for 2026 yet.
- Second count for 2025: American Community Survey, tables B11003 and B11005, 24.8% against 24.9% here. Every child under every roof, grandchildren too: 28.0%.
- With any parent in the home, not only its head, it is 26.2% in 2026: Current Population Survey, public file of March 2026, our count.
- Second count for 1950, 1960 and 1970: "Historical Statistics of the United States" (1975), series A 353-354, read from the scan. It agrees within 0.1 points.
- The Census Bureau's release of November 17, 2026 gives 38% as a share of families (not of homes). The same table gives 38.1%.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` makes the tables again from `sources/`, compares them and tests every number used. It fails when one has changed. `python3 build/draw.py` draws the two cards (needs Pillow).

By hand: divide "Families with own children under 18, total" in table FM-1 by "Total households" in table HH-1.

## What speaks against a big reading
America has more kids than in 1960, 71.2 million in 2026 against 64.5 million. It has far more adults and far more homes. See `LIMITS.md`.
