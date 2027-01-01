# Half of teenage boys had a job. Now it's 3 in 10.

**In 1979, 51.7% of American boys aged 16 to 19 had a job. In January to November 2026 it was 29.8%. In every year from 1950 to 2001 the share was at least 42%.**

![Share of boys aged 16 to 19 who have a job, 1950 to 2026: 52% in 1979, 30% in 2026](CARD.png)

| With a job | 1979 | 2026 (January to November) |
|---|---|---|
| Boys 16 to 19 | 51.7% | 29.8% |
| Girls 16 to 19 | 45.3% | 32.1% |
| Boys at work | 4.30 million | 2.66 million |

At the share of 1979, 2.0 million more boys would have a job in 2026.

## The summer job
In July 1994, the first July in the public files we used, 48% of boys aged 16 and 17 had a job. In July 2026 it was 24%.

![Share of boys aged 16 and 17 who had a job in July, 1994 to 2026](CARD_2.png)

## Is it school?
Among boys who are still in high school, 36.9% had a job in October 1980 and 22.0% in October 2022 (Digest of Education Statistics, table 503.10). In the October survey files, 43.9% of boys 16 to 19 worked in 1994 and 30.8% in 2026. With as many boys in school in 1994 as in 2026 it would have been 44.3% (`tables/4_does_school_explain_it_october.tsv`).

## Sources
- Teenagers at work and out of work by sex, 1950 to 1999: Economic Report of the President 2000, tables B-34 and B-37. To 2012: the 2013 report, table B-36.
- Labor force of boys 16 to 19, 1950 to 1970: Historical Statistics of the United States, series D 29-41.
- Share of each age in the civilian labor force: Statistical Abstract 1982-83 (table 626), 1991 (table 632), 1995 (table 627).
- 1994 to November 2026: Current Population Survey, basic monthly public files, our count of 394 months.
- High school students with a job: Digest of Education Statistics 2023, table 503.10.

Addresses, days and checksums: `sources.tsv` and `sources/monthly_files.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). `build/read_monthly_files.py FOLDER` counts the monthly files again after you have downloaded them.

By hand for 1979: 61.5 (share of boys in the labor force) x 4,300 / (4,300 + 811) = 51.7.

What speaks against a big reading: `LIMITS.md`.
