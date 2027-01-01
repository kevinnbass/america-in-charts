# In 1976, 1 in 7 twelfth-grade boys said they never go out on a date. In 2024 it was more than half.

**In 1976, 14.8% of American 12th-grade boys said they never go out with a date. In 2024 it was 54.2%. From 1976 to 1991 the share was between 12% and 15% in every year.**

![Share of 12th-grade boys who never go out with a date, 1976 to 2024: 15% in 1976, 54% in 2024](CARD.png)

**The same share, every fourth year:**

![Thirteen bars, the share of American twelfth-grade boys who say they never go out on a date, every fourth year. 1976: 15%, 1980: 12%, 1984: 14%, 1988: 14%, 1992: 15%, 1996: 18%, 2000: 21%, 2004: 27%, 2008: 28%, 2012: 34%, 2016: 45%, 2020: 51%, 2024: 54%. The foot adds girls, 16% in 1976 and 54% in 2024, and the highest year for boys, 58% in 2021. Source: Monitoring the Future, University of Michigan; yearly numbers by Vishal Singh, New York University.](CARD__v2.png)

[This card in words](ALT__v2.txt) · [its 13 bars as a table](tables/4_boys_who_never_date_every_fourth_year.tsv) · [all 49 years, boys and girls](tables/1_seniors_who_never_date_1976_2024.tsv) · [what this page does not show](LIMITS.md)

Girls say the same: 53.7% in 2024. The highest year for boys falls between two bars: 57.8% in 2021.

| 12th grade | 1976 | 1991 | 2007 | 2018 | 2024 |
|---|---|---|---|---|---|
| Boys who never go out with a date | 14.8% | 13.7% | 27.2% | 49.6% | 54.2% |
| Girls who never go out with a date | 15.6% | 14.3% | 27.1% | 49.5% | 53.7% |
| Boys out for fun three or more evenings a week | 56.8% | 54.0% | 51.4% | 37.6% | 29.0% |

The question: "On the average, how often do you go out with a date (or your spouse, if you are married)?" The answers run from "Never" to "Over 3 times a week".

## They go out less for anything
![Share of 12th-grade boys who go out for fun three or more evenings a week, 1976 to 2024: 57% in 1976, 29% in 2024](CARD_2.png)

## Four explanations
- **Phones.** In 2007, the year of the [first iPhone](https://www.apple.com/newsroom/2007/06/28iPhone-Premieres-This-Friday-Night-at-Apple-Retail-Stores/), the share was already 27%, twice that of 1991. The steepest years came after 2010.
- **Other words for dating.** A report for the federal health department raised this in 2008. The question on evenings out doesn't use the word, and it fell by half, most of it after 2012.
- **Paper to tablets.** Half of the schools got tablets in 2019, all of them in 2020. In 2018, on paper, the share was 49.6%.
- **Fewer teenage mothers.** True: 61.8 births for every 1,000 girls of 15 to 19 in 1991, 16.7 in 2019 ([National Center for Health Statistics](https://data.cdc.gov/d/y268-sna3)).

## Who counted
The survey is Monitoring the Future, by the University of Michigan. The yearly numbers for boys and girls are the count of Vishal Singh, New York University: ["The Great Withdrawal"](https://content.vishalsingh.org/articles/08-the-great-withdrawal.html), September 15, 2026. They stand in the data behind its charts. Three other counts agree:
- **[Michigan's own report of 1985](https://files.eric.ed.gov/fulltext/ED288143.pdf), page 92:** 12.5% of the boys from the classes of 1976 to 1980 said "Never". The question stands there, too.
- **[A second author's chart](https://nuancepill.substack.com/p/teen-data-and-the-sex-recession), November 21, 2026, for 1995 to 2025:** within half a point in all 30 shared years, for boys and for girls ([side by side](tables/3_two_authors_side_by_side_1995_2025.tsv)). For 2025 it shows about 53% for boys.
- **[A report for the federal health department](https://aspe.hhs.gov/sites/default/files/private/pdf/75546/report.pdf), October 2008, page 20:** 14% of all seniors in 1990 and 27% in 2006, the same whole numbers.

How the survey was taken, on paper, on tablets and in March 2020: [Michigan's annual report of 2026](https://files.eric.ed.gov/fulltext/ED679635.pdf).

All pages were opened on December 31, 2026. Every address with its checksum: [sources.tsv](sources.tsv).

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the two line charts, `python3 -IB build/draw_v2.py OUT.png` draws the bars and compares them with the card here (both need Pillow).

What this page does not show, and what speaks against a big reading: [LIMITS.md](LIMITS.md).
