# In 1970, 1 in 21 people in America was born in another country. In 2025 it was 1 in 7.

**In 1970 the share was 4.7%, the lowest in any census since 1850. In 2025 it was 14.7%. In 2024 it was 14.8%, the same as in 1890, the highest census.**

![Share of people in the United States born in another country, 1850 to 2025: 14.8% in 1890, 4.7% in 1970, 14.7% in 2025](CARD.png)

| | 1890 | 1910 | 1970 | 2000 | 2024 | 2025 |
|---|---|---|---|---|---|---|
| Born in another country, percent of all people | 14.8 | 14.7 | 4.7 | 11.1 | 14.8 | 14.7 |

More than half of them, 54%, were citizens in 2025.

## What Americans told Gallup
Gallup asks whether immigration should be increased, decreased or kept at its present level. In 41 polls from 1965 to 2026, "increased" never got more than 34%. In all 34 polls from 1965 to 2019, "decreased" got more than "increased". In June 2026 it was 35% present level, 31% increased, 29% decreased.

![Increase or decrease immigration, 41 Gallup polls, 1965 to 2026](CARD_2.png)

Every year and every poll: `tables/`.

## Sources
- U.S. Census Bureau, nativity table 1, February 2, 2006: every census from 1850 to 2000.
- U.S. Census Bureau, American Community Survey, one-year table B05003, 2006 to 2025. The numbers for 2025 came out on October 29, 2026.
- Gallup, "Immigration", read on December 31, 2026.
- Second count: two reports of the Congressional Research Service print the same number of people and the same share for 2024 and 2025.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).

By hand: in table B05003 for 2025, row 0100000US, add the cells E005, E010, E016 and E021 and divide by E001.

What speaks against a big reading: `LIMITS.md`.
