# A month without missing school at 13: 53% in 2004, 42% in 2025

**In 2004, 53% of American students aged 13 said they had missed no day of school in the last month. In the 2025 survey it was 42%. The lowest of the six surveys is 2023, with 38%.**

![Share of students aged 13 who said they missed no school day in the last month: 53% in 2004, 56% in 2008, 54% in 2012, 49% in 2020, 38% in 2023, 42% in 2025](CARD.png)

| Survey | No day missed | 1 or 2 days | 3 days or more | of these, 5 days or more |
|---|---|---|---|---|
| 2004 | 53.3% | 31.7% | 15.0% | 5.1% |
| 2008 | 55.6% | 31.3% | 13.1% | 4.4% |
| 2012 | 53.8% | 33.2% | 13.0% | 4.3% |
| 2020 | 48.6% | 35.9% | 15.6% | 4.7% |
| 2023 | 38.1% | 36.7% | 25.1% | 10.1% |
| 2025 | 41.7% | 36.7% | 21.7% | 7.6% |

These are all the surveys of this series that asked the question at age 13. 2004 was the first. The years between have no number.

## What it means in plain words
The students take a national reading test and answer a question: "How many days were you absent from school in the last month?" In 2004 more than half answered "none." In 2025 about four in ten did.

## The other end: three days or more
![Share of students aged 13 who said they missed three school days or more in the last month: 15% in 2004, 13% in 2008 and 2012, 16% in 2020, 25% in 2023, 22% in 2025](CARD_2.png)

15% said three days or more in 2004, 22% in 2025. It was 25% in 2023.

At age 9 the same question went the same way: 58% with no day missed in 2004, 44% in 2022, 48% in 2025.

## What speaks against a big reading
- **The last step is up.** From 2023 to 2025 the share with no day missed rose by 3.5 points, and the share with three days or more fell.
- **It is what students say about one month.** It is not a school's attendance record, and it doesn't say how many days they miss in a year.
- **No reason is given.** A day sick in bed and a day skipped count the same.
- **The start year matters for the size.** From 2020 the drop is 6.9 points, from 2004 it is 11.6.

More in `LIMITS.md`.

## Sources
All from the National Center for Education Statistics, National Assessment of Educational Progress (NAEP), long-term trend, 2025 results, published June 10, 2026:
- Days absent from school in the last month, age 13, reading, all six surveys (data service)
- Reading, student experiences: the words of the question and the numbers for age 9
- Results and "About" pages: when and whom the survey asked
- Technical appendix tables: schools and students who took part

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
