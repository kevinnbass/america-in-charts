# About 1 in 10 workers in America was born abroad in 1994. Now it's about 1 in 5.

Foreign-born share of all employed people 16 and older: 9.6% in 1994, 19.2% in 2026 (January to November). It rose in all 50 states and D.C.

![Share of all employed people in America who were born abroad, every year from 1994 to 2026: 9.6 to 19.2 percent](CARD.png)

Two more pictures of the same finding: `card_2_states.png`, `card_3_every_worker.png`.

| | 1994 | 2012 | 2026 |
|---|---|---|---|
| Foreign-born workers | 11.8 million | 22.9 million | 31.2 million |
| Native-born workers | 111.0 million | 119.3 million | 131.5 million |
| Foreign-born share | 9.6% | 16.1% | 19.2% |
| States above 1 in 5 | 1 (California) | | 10 |

Full tables: `tables/years.tsv`, `tables/states.tsv`, `tables/months.tsv`, `tables/months_by_state.tsv`, `tables/second_survey.tsv`.

## Where it comes from
The Current Population Survey, the monthly household survey the Census Bureau runs for the Bureau of Labor Statistics. The public files with each person's answers start in January 1994 with the question on birthplace. BLS's own monthly series by birthplace starts in 2007. "Foreign-born" is used as BLS prints it: not a U.S. citizen at birth. People born in Puerto Rico, or abroad to an American parent, count as native-born.

A year is the average of January to September and November. The Census Bureau has no file for October 2025, and December 2026 isn't published. The same ten months are used in every year. All addresses, days and sha256: `sources.tsv`.

## How to check
```
python3 build/2_cards.py --check
```

1. It rebuilds every table and tests every number on the pictures and in the text. Without `--check` it also draws the pictures (needs Pillow).
2. From the raw files: download the monthly files in `sources.tsv` into one folder, then `python3 build/1_count_months.py FOLDER OUT.tsv 4`.
3. Against BLS in print: Statistical Abstract, table 589, has 21,969 thousand foreign-born and 117,095 thousand native-born workers for 2010. These files give the same two numbers.
4. Against another survey: the American Community Survey 2024 gives 18.4% and names the same ten states above 1 in 5. The Census Bureau's own table 7 gives 14.8% for March 2005 and 19.6% for March 2025.

## What speaks against a big reading
- Just over half (52%) of today's foreign-born workers are naturalized U.S. citizens. In 1994 it was a third.
- Native-born employment rose too, by 20.6 million. The survey counts people, and says nothing on who would have had a job otherwise.
- Since 2012 births alone no longer keep the working-age population growing (San Francisco Fed). About two thirds of the rise came before that, one third after.
- The share has been flat for three years: 19.2% in 2024, 2025 and 2026.

More: `LIMITS.md`.
