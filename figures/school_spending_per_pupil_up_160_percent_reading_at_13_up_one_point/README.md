# School spending per pupil is up 160 percent since 1971. 13-year-olds read no better.

After inflation, U.S. public schools spent $6,741 per pupil in 1970-71 and $17,553 in 2022-23. The average reading score of 13-year-olds on the national long-term test was 255 in 1971 and 256 in 2025. The National Center for Education Statistics (NCES) calls that "not significantly different".

![The finding](PICTURE_1_two_panels.png)

| Test year | Spending per pupil, 2024-25 dollars | Reading at 13 |
|---|---|---|
| 1971 | $6,741 | 255 |
| 1980 | $8,550 | 258 |
| 1988 | $10,771 | 257 |
| 1999 | $12,567 | 259 |
| 2012 | $14,864 | 263 |
| 2020 | $16,667 | 260 |
| 2023 | $17,553 | 256 |
| 2025 | not yet published | 256 |

All 16 test years: `tables/money_and_reading_at_13.tsv`.

## What else the tables show
- Pupils per staff member: 13.6 in 1969-70, 7.3 in fall 2022 (`tables/staff.tsv`).
- Average teacher salary in 2021-22 dollars: $65,798 in 1970-71, $66,397 in 2021-22 (`tables/teacher_pay.tsv`).
- The other national test, main NAEP, reading, 1992 to 2024: grade 4 from 217 to 215 and grade 8 from 260 to 258, neither significant; grade 12 from 292 to 283, a significant fall.
- States: spending in 2022-23 and scores in 2024 are nearly unrelated (correlations from -0.08 to +0.20 over 50 states and D.C.; `tables/states.tsv`). New York spent $29,588 per pupil, Mississippi $12,238. New York scored significantly higher in none of the four tests.

## Sources
Addresses, day of download and sha256 of every saved file: `sources.tsv`. The saved files are in `build/sources/`.
- Spending: Digest of Education Statistics 2025, table 236.55, current spending per pupil in fall enrollment, constant 2024-25 dollars.
- Reading: NAEP long-term trend, technical appendix tables 2025, and the NAEP Data Service.
- Staff, pay, special education: Digest tables 213.10, 211.50, 208.20, 204.30. States: Digest table 236.75 and main NAEP 2024. Census: school finances, fiscal year 2024.

## How to check
```
python3 build/make_tables.py --check
```

It rebuilds the tables from the saved files, compares them and counts each headline number a second way. `python3 build/draw_cards.py OUTDIR` draws the three cards (needs Pillow).

## What speaks against a big reading
9-year-olds gained 11 points in reading, and math scores rose. The mix of pupils changed. A chart of two lines doesn't show what would have happened with less money. See [LIMITS.md](LIMITS.md).
