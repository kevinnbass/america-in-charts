# Almost 1 in 3 men around 40 has never married

**In 1970, 7.9% of American men aged 35 to 44 had never married (1 in 13). In 2025 it was 31.5% (almost 1 in 3): 7,158,430 men. No census from 1890 to 1990 found more than 17.0% (1900).**

![Share of men aged 35 to 44 who have never been married, 1890 to 2025: 17% in 1900, 7.9% in 1970, 31.5% in 2025](CARD.png)

| Never married | 1970 | 2025 |
|---|---|---|
| Men 35 to 44 | 7.9% | 31.5% |
| Men 45 to 54 | 6.4% | 18.2% |
| Women 35 to 44 | 5.7% | 25.5% |

## Who the never-married men live with (ages 35 to 44, 2024)
| | Men | Share |
|---|---|---|
| With a partner | 1,663,548 | 23.2% |
| Alone | 1,798,768 | 25.1% |
| With parents | 1,665,401 | 23.2% |
| With others | 1,590,367 | 22.2% |
| In institutions and other group quarters | 461,671 | 6.4% |

## Living alone, ages 35 to 64
Men 5.4% in 1970 and 13.0% in 2023. Women 8.5% and 11.5%. Men have been above women in every year since 1995.

![Share of people aged 35 to 64 who live by themselves, men and women, 1967 to 2023](CARD_2.png)

## Sources
- 1890 to 1970: Census Bureau, Historical Statistics of the United States, series A 160-171.
- 1980: 1980 census, United States Summary, table 264. 1990: CP-1-1, table 34. 2000: brief C2KBR-30, table 1.
- 2010 to 2025: American Community Survey, one-year files, table B12002. There is no standard one-year file for 2020.
- Who they live with: American Community Survey 2024, public person file, our sum.
- Living alone: Current Population Survey, table AD-3 for ages 35 to 64.
- Lonely a lot of the day before: Gallup, May 20, 2025.

Addresses, days and checksums: `sources.tsv`. Our rows from each file: `sources/`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).

By hand: open the 2025 file, take the line that starts with 0100000US, and add B12002_E009 and B12002_E010 (never-married men 35 to 39 and 40 to 44).

What speaks against a big reading: `LIMITS.md`.
