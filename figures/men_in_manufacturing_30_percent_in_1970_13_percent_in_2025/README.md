# 30% of working men were in manufacturing. In 2025: 13%.

**In 1970, 29.8% of American men with a job worked in manufacturing. In 2025 it was 13.1%.**

![Share of men with a job who work in manufacturing, 1940 to 2025: 24% in 1940, 30% in 1970, 13% in 2025](CARD.png)

| | 1940 | 1950 | 1960 | 1970 | 1980 | 1990 | 2000 | 2025 |
|---|---|---|---|---|---|---|---|---|
| Men, share in manufacturing | 24.4% | 27.0% | 30.2% | 29.8% | 26.6% | 21.8% | 18.1% | 13.1% |
| Women, share in manufacturing | 20.9% | 23.2% | 20.8% | 19.6% | 16.8% | 12.8% | 9.5% | 5.9% |
| Men in manufacturing, millions | 8.2 | 10.9 | 13.1 | 14.2 | 14.9 | 13.7 | 12.5 | 11.3 |
| Men with a job, millions | 33.7 | 40.5 | 43.5 | 47.6 | 56.0 | 62.7 | 69.1 | 86.4 |

1940 to 1960 count from age 14, the later years from age 16. All years: `tables/1_men_in_manufacturing_1940_2025.tsv`.

![Men with a job and men in manufacturing, 1970 and 2025](CARD_2.png)

## Was it the machines?
From 1980 to 2000 the output of American factories doubled. From 2000 to 2025 it rose 0.6%, and the share of working men in manufacturing went from 18.1% to 13.1%. Most of that fall came by 2009, when it was 14.2% (`tables/2_factory_output_1980_2025.tsv`).

## Sources
- U.S. Census Bureau: censuses of 1950 (with 1940), 1960, 1980 (with 1970), 1990 and 2000; American Community Survey, table C24030, yearly.
- Federal Reserve Board: Industrial Production and Capacity Utilization, G.17, December 16, 2026.
- Current Population Survey, January to November 2026 (a check, see `LIMITS.md`).

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). `build/read_monthly_files.py` makes the counts of 2026 again from the official files.

What speaks against a big reading: `LIMITS.md`.
