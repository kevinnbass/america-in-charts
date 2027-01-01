# Girls got their teams, and boys kept theirs

**In 1971-72, boys filled 3,666,917 places on high school teams. In 2025-26 it was 4,761,095, the highest number in the table.**

![Boys' places on high school teams, 1971-72 to 2025-26: 3.7 million, then 4.8 million](CARD.png)

| Places on teams | 1971-72 | 1977-78 | 1983-84 | 2007-08 | 2025-26 |
|---|---|---|---|---|---|
| Boys | 3,666,917 | 4,367,442 | 3,303,599 | 4,372,115 | 4,761,095 |
| Girls | 294,015 | 2,083,040 | 1,747,346 | 3,057,266 | 3,654,589 |

A place is not a person: a boy who plays two sports counts twice, one who plays three counts three times.

## Boys and girls
![Places of boys and girls on high school teams, 1971-72 to 2025-26](CARD_2.png)

## Three objections
- **Title IX.** The law is from 1972. Boys' places rose until 1977-78, fell by 24% until 1983-84 and passed the old top in 2007-08. In the years of the fall girls' places went down by 16%, and high schools had 1.9 million fewer students.
- **More students.** From 1971-72 to 2024-25 boys' places grew by 29%, students in public high schools by 13%.
- **Two sports, two places.** True. Surveys that count each boy once look worse:

| Share of boys who play | | | |
|---|---|---|---|
| 12th grade, school teams (University of Michigan survey) | 65% in 2013 | 57% in 2019 | 53% to 55% since the pandemic |
| High school, any team, school or community (CDC survey) | 62% in 1999 | 64% in 2011 | 56% in 2023 |
| 12th grade, sports at school (Education Department) | 58% in 1972 | 64% in 1980 | 51% in 2004 |

The three surveys ask different questions and can't be joined into one line.

## Sources
- National Federation of State High School Associations, High School Athletics Participation Survey 2025-26, page 58, and its release of December 21, 2026. The editions of 2016-17 and 2023-24 print the same numbers for every year they share with it.
- National Center for Education Statistics: Digest 2022, table 201.20; Digest 2025, table 203.10; Trends Among High School Seniors, 1972-2004, table 8.
- Aspen Institute, Boys in Sports, September 2026, page 9, with a count by the American Institute for Boys and Men.
- Centers for Disease Control and Prevention, Youth Risk Behavior Survey, 1999 to 2017.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).

What speaks against a big reading: `LIMITS.md`.
