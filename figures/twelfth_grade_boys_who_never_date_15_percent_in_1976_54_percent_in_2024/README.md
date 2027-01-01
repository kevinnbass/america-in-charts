# 1 in 7 twelfth-grade boys never went out with a date. In 2024 it was more than half.

**In 1976, 14.8% of American 12th-grade boys said they never go out with a date. In 2024 it was 54.2%. From 1976 to 1991 the share was between 12% and 15% in every year.**

![Share of 12th-grade boys who never go out with a date, 1976 to 2024: 15% in 1976, 54% in 2024](CARD.png)

| 12th grade | 1976 | 1991 | 2007 | 2018 | 2024 |
|---|---|---|---|---|---|
| Boys who never go out with a date | 14.8% | 13.7% | 27.2% | 49.6% | 54.2% |
| Girls who never go out with a date | 15.6% | 14.3% | 27.1% | 49.5% | 53.7% |
| Boys out for fun three or more evenings a week | 56.8% | 54.0% | 51.4% | 37.6% | 29.0% |

The question: "On the average, how often do you go out with a date (or your spouse, if you are married)?" The answers run from "Never" to "Over 3 times a week".

## They go out less for anything
![Share of 12th-grade boys who go out for fun three or more evenings a week, 1976 to 2024: 57% in 1976, 29% in 2024](CARD_2.png)

## Four explanations
- **Phones.** In 2007, the year of the first iPhone, the share was already 27%, twice that of 1991. The steepest years came after 2010.
- **Other words for dating.** A report for the federal health department raised this in 2008. The question on evenings out doesn't use the word, and it fell by half, most of it after 2012.
- **Paper to tablets.** Half of the schools got tablets in 2019, all of them in 2020. In 2018, on paper, the share was 49.6%.
- **Fewer teenage mothers.** True: 61.8 births for every 1,000 girls of 15 to 19 in 1991, 16.7 in 2019.

## Who counted
The survey is Monitoring the Future, by the University of Michigan. The yearly numbers for boys and girls are the count of Vishal Singh, New York University. Three other counts agree:
- **Michigan's own report of 1985:** 12.5% of the boys from the classes of 1976 to 1980 said "Never".
- **A second author's chart, 1995 to 2025:** within half a point in all 30 shared years, for boys and for girls (`tables/3_...tsv`). For 2025 it shows about 53% for boys.
- **A report for the federal health department, 2008:** 14% of all seniors in 1990 and 27% in 2006, the same whole numbers.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).

What speaks against a big reading: `LIMITS.md`.
