# 38 percent of boys took shop class. In 2019 it was 22 percent.

**Of the boys who graduated from high school in 1990, 38% had at least one full credit in construction, manufacturing or transportation classes. In the class of 2019 it was 22%. Each of the five years counted here is lower than the one before.**

![Share of male graduates with a shop class credit: 38% in 1990, 35% in 2000, 29% in 2005, 26% in 2009, 22% in 2019](CARD.png)

| Graduates with at least one shop credit | 1990 | 2000 | 2005 | 2009 | 2019 |
|---|---|---|---|---|---|
| Boys | 38% | 35% | 29% | 26% | 22% |
| Girls | 5% | 7% | 4% | 4% | 3% |

At the share of 1990, about 300,000 more boys of the class of 2019 would have had one.

"Shop" is our short word for three fields of the study: architecture and construction (carpentry, woodworking, electricity, plumbing), manufacturing (industrial arts, metalwork, welding, machining) and transportation, distribution, and logistics (auto mechanics, body repair, small engines). A full credit is a class taken every day for one school year. A boy with credits in two of the fields is counted once.

## What boys took instead
| Average credits of male graduates | 1990 | 2019 |
|---|---|---|
| All classes | 23.4 | 27.9 |
| Math and science | 6.1 | 7.8 |
| All career and technical classes | 3.8 | 3.5 |
| Construction, manufacturing and transportation | 1.2 | 0.7 |

![Average credits of boys, 1990 and 2019: all classes, math and science, career classes, shop](CARD_2.png)

## Sources
- National Center for Education Statistics, NAEP High School Transcript Study 1990, 2000, 2005, 2009 and 2019, through the NAEP Data Service. The 2019 report prints the single fields by sex; our figures agree with it.
- The 1998 High School Transcript Study Tabulations (NCES 2001-498), table 93: 1982 to 1998, public and private graduates, an older course list.
- Career and technical education table H181: 1992, 2004 and 2013, public schools, from other surveys.
- Digest of Education Statistics 2024, table 219.10: number of graduates.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).

By hand for 2019: 92.3% of boys have no transportation credit, 93.1% of those have no manufacturing credit either, and 90.9% of those have no construction credit. Multiplied, 78.1% have none of the three. The exact steps are in `sources/naep_transcript_study_shares.tsv`.

What speaks against a big reading: `LIMITS.md`.
