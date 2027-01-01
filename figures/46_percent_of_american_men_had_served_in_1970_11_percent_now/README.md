# 46 percent of American men had served in 1970. Now it's 11 percent.

**In 1970, 45.8% of American men aged 18 and over had served in the military. In 2025 it was 10.7%. Among men aged 35 to 54 it went from 71.2% to 7.3%.**

![Share of American men who had served in the military, 1960 to 2025: 46% in 1970, 11% in 2025](CARD.png)

| Had served | 1960 | 1970 | 2025 |
|---|---|---|---|
| All men 18 and over | 42.8% | 45.8% | 10.7% |
| 18 to 34 | 49.2% | 34.2% | 2.7% |
| 35 to 54 | 50.8% | 71.2% | 7.3% |
| 55 to 64 | 25.3% | 29.8% | 12.4% |
| 65 to 74 | 28.4% | 26.4% | 15.6% |
| 75 and over | 8.1% | 25.8% | 39.2% |
| Men who had served | 23.1 million | 28.1 million | 14.0 million |

Between them: 36.1% in 1980, 30.2% in 1990, 24.8% in 2000, 17.9% in 2010. Every year is in `tables/1_men_18_and_over_who_served_1960_2025.tsv`.

![Share of men who had served, by age, 1970 and 2025: at 35 to 54 it was 71% and is 7%](CARD_2.png)

## Before 1960
The Census Bureau's report "Those Who Served" prints 9% of men for 1940 and 37% for 1950. The high shares belong to the years after World War II, Korea and the draft, which ended in 1973.

## Who is counted
Men 18 and over who aren't on active duty now, and among them those who once were. That's how the yearly survey counts, so the census years are counted the same way.

## Sources
- 1960: census reports PC(2)-8C, Veterans, table 1, and PC(2)-6A, Employment Status and Work Experience, table 1.
- 1970: census reports PC(2)-6E, Veterans, table 1, and PC(2)-6A, table 1.
- 1980: census volumes PC80-1-C1, table 85, and PC80-1-B1, table 41. 1990: CP-2-1, table 18, and CP-1-1, table 13. 2000: Summary File 3, table P39.
- 2005 to 2025: American Community Survey, one-year files, table B21001 (2025 released October 29, 2026).
- 1940, the draft, and a check of every census year: report ACS-43, figures 2 and 3.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).

By hand for 1970: 28,090,457 men who served / (63,277,575 men 18 and over - 1,954,721 in the Armed Forces) = 45.8%.

What speaks against a big reading: `LIMITS.md`.
