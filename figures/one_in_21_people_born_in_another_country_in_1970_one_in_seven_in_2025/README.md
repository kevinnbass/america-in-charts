# In 1970, 1 in 21 people in America was born in another country. In 2025 it was 1 in 7.

**In 1970 the share was 4.7%, the lowest in any census since 1850. In 2025 it was 14.7%. In 2024 it was 14.8%, the same as in 1890, the highest census.**

**No climb since the census first asked, in 1850, was as big: 10.0 points from 1970 to 2025. The biggest before it was 5.1 points, from 1850 to 1890.**

![Share of people in the United States born in another country, 1850 to 2025: 14.8% in 1890, 4.7% in 1970, 14.7% in 2025](CARD.png)

| | 1890 | 1910 | 1970 | 2000 | 2024 | 2025 |
|---|---|---|---|---|---|---|
| Born in another country, percent of all people | 14.8 | 14.7 | 4.7 | 11.1 | 14.8 | 14.7 |

More than half of them, 54%, were citizens in 2025. [Every census and every survey as a table](tables/1_born_in_another_country_1850_to_2025.tsv).

## The whole country now, and the states of 1970
In 2025 the share for all of America was 14.7%. In 1970 the highest state was New York, with 11.6%.

![Bar chart: America is now more foreign-born than any state was in 1970. Share of people born abroad: all of America in 2025, 14.7 percent. The ten highest states in 1970: New York 11.6, Hawaii 9.8, New Jersey 8.9, California 8.8, Massachusetts 8.7, Connecticut 8.6, Florida 8.0, Rhode Island 7.8, Illinois 5.7, New Hampshire 5.0. The other 40 states and Washington, D.C., were lower. Source: U.S. Census Bureau.](CARD__v2.png)

[All 50 states and Washington, D.C., in 1970](tables/3_the_country_in_2025_and_every_state_in_1970.tsv) · [the card in words](ALT__v2.txt) · [what this page does not show](LIMITS.md)

A [working paper of the Census Bureau](https://www.census.gov/library/working-papers/2006/demo/POP-twps0081.html), February 2006, gives the reason for the rise up to 2000:

> Since 1970, the foreign-born population of the United States has increased rapidly due to large-scale immigration, primarily from Latin America and Asia.

The paper gives the views of its two authors, "not necessarily those of the U.S. Census Bureau".

## What Americans told Gallup
Gallup asks whether immigration should be increased, decreased or kept at its present level. In 41 polls from 1965 to 2026, "increased" never got more than 34%. In all 34 polls from 1965 to 2019, "decreased" got more than "increased". In June 2026 it was 35% present level, 31% increased, 29% decreased.

![Increase or decrease immigration, 41 Gallup polls, 1965 to 2026](CARD_2.png)

Every year and every poll: `tables/`.

## Sources
- U.S. Census Bureau, [nativity table 1](https://www2.census.gov/library/working-papers/2006/demo/pop-twps0081/tab01.xls), February 2, 2006: every census from 1850 to 2000. Opened December 31, 2026.
- U.S. Census Bureau, [Table 14](https://www2.census.gov/library/working-papers/2006/demo/pop-twps0081/tab14.xls) of Working Paper No. 81, February 2006: every state in every census. Opened December 31, 2026.
- U.S. Census Bureau, American Community Survey, [table B05002 for 2025](https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b05002.dat), and the census of 1970, [New York, Table 45](https://www2.census.gov/library/publications/decennial/1970/population-volume-1/1970a_ny1-04.pdf), page 34-290: the wider count in `LIMITS.md`. Opened December 31, 2026.
- U.S. Census Bureau, American Community Survey, one-year table B05003, 2006 to 2025 ([the file for 2025](https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b05003.dat), opened December 31, 2026). The numbers for 2025 came out on October 29, 2026.
- Gallup, ["Immigration"](https://news.gallup.com/poll/1660/immigration.aspx), read on December 31, 2026.
- Second count: two reports of the Congressional Research Service, [IF11806](https://www.everycrsreport.com/files/2026-09-22_IF11806_9db4af3e783578cbfad9023ef1471273d2652819.pdf) for 2024 and [R48940](https://www.everycrsreport.com/reports/R48940.html) for 2025, opened December 31, 2026, print the same number of people and the same share for 2024 and 2025.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the first card and the Gallup card, `python3 -IB build/card_v2/draw.py OUT.png` the card with the states (both need Pillow).

By hand: in table B05003 for 2025, row 0100000US, add the cells E005, E010, E016 and E021 and divide by E001. In Table 14, the columns of 1970, New York: 2,109,776 of 18,236,882 people.

What speaks against a big reading: `LIMITS.md`.
