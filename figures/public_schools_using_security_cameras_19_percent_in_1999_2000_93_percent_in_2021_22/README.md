# Public schools using security cameras: 19% in 1999–2000, 93% in 2021–22

**In the 1999–2000 school year, 19% of American public schools said they used security cameras to monitor the school. In 2021–22, 93% did.**

![Share of U.S. public schools that said they used security cameras, ten surveys: 19% in 1999–2000, 61% in 2009–10, 93% in 2021–22](CARD.png)

| School year | Schools using cameras | Standard error, points | |
|---|---|---|---|
| 1999–2000 | **19.4%** | 0.88 | |
| 2003–04 | 36.0% | 1.28 | |
| 2005–06 | 42.8% | 1.29 | |
| 2007–08 | 55.0% | 1.37 | |
| 2009–10 | 61.1% | 1.16 | |
| 2013–14 | 75.1% | 1.31 | another, smaller survey |
| 2015–16 | 80.6% | 0.96 | |
| 2017–18 | 83.5% | 1.09 | |
| 2019–20 | 91.1% | 0.79 | collection disrupted by the pandemic |
| 2021–22 | **92.6%** | 0.62 | |

These are all the years in the official table. It has no survey for the years between.

## What it means in plain words
The question in the first and in the last survey: was it a practice of your school to "use one or more security cameras to monitor the school"? The principal, or the person who knew most about school safety, answered yes or no. One camera is enough for a yes. The answers are weighted so that they stand for the country's public schools. In 2021–22 the yes answers stand for about 79,000 schools.

It is a share of schools, not of students.

## The small schools, too
![Share of public schools using security cameras by number of students, 1999–2000 and 2021–22: under 300 students 10% and 92%, 1,000 or more 39% and 95%](CARD_2.png)

| Students in the school | 1999–2000 | 2021–22 |
|---|---|---|
| Under 300 | 10% | 91.9% |
| 300 to 499 | 17% | 92.1% |
| 500 to 999 | 21% | 92.7% |
| 1,000 or more | 39% | 95.4% |

The older table prints whole numbers only.

## Since 2022, from another survey
The same office asks the same question in its School Pulse Panel: 93% in November 2022, 95% in April 2024, 97% in April 2025. It is a different panel of schools, and the office calls its results experimental. So these numbers are not in the chart, and 93% is the number for 2021–22, not for today.

## What speaks against a big reading
- **A yes says little.** It can be one camera or a hundred. The question doesn't ask where they hang, whether anybody watches, or what the software does.
- **Most of the rise is old.** 61% of schools already used cameras in 2009–10. The last step, from 2019–20 to 2021–22, is 1.5 points.
- **Not every measure went up like this.** Random metal detector checks on students: 7.2% of schools in 1999–2000, 6.2% in 2021–22.
- **Two surveys need care.** 2013–14 comes from another, smaller survey. In 2019–20 the pandemic disrupted the collection.
- **About four in ten schools in the sample didn't take part in 2021–22.** The weighted response rate was 60.1%.
- **No cause and no effect is measured here.** More in `LIMITS.md`.

## Sources
- National Center for Education Statistics, Digest of Education Statistics 2023, table 233.50, every survey year: https://nces.ed.gov/programs/digest/d23/tables/dt23_233.50.asp?current=yes
- The same, table 233.60, 2021–22 by kind of school: https://nces.ed.gov/programs/digest/d23/tables/dt23_233.60.asp?current=yes
- The same office, School Survey on Crime and Safety 2000, table 28: https://nces.ed.gov/surveys/ssocs/tables/all_2000_tab_28.asp
- The same survey, 2021–22, public data file and manual: https://ies.ed.gov/use-work/resource-library/data/data-file/2021-22-school-survey-crime-and-safety-ssocs-public-use-data-files-and-users-manual
- School Pulse Panel, national file on crime and safety: https://nces.ed.gov/surveys/spp/docs/release/CrimeSafety.xlsx

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. It also adds up the 2,687 answers of 2021–22 and gets the printed 92.6%. `python3 build/count.py` writes the tables. `python3 build/read_survey.py ZIP OUTFILE` takes the answers out of the official file. `python3 build/draw.py` draws the cards (needs Pillow).
