# A Chicago high school with 47 classrooms and 29 students, fall 2026

**In the fall of 2026, Frederick A. Douglass Academy High School on Chicago's West Side had 29 students in a building with 47 classrooms and room for 1,128. In the fall of 2007, its first with grades 9 to 12 only, it had 561. Births to mothers living in Chicago fell from 46,254 in 2007 to 26,950 in 2023, 42 percent.**

![47 boxes for the classrooms of Douglass Academy, each with 24 dots for seats. 29 dots are dark, one for each student](CARD.png)

| Fall | Students | Freshmen | | Fall | Students | Freshmen |
|---|---|---|---|---|---|---|
| 2005 (grades 7 to 11) | 737 | 215 | | 2016 | 175 | 24 |
| 2006 (grades 8 to 12) | 642 | 199 | | 2017 | 101 | 11 |
| 2007 | **561** | 164 | | 2018 | 62 | 9 |
| 2008 | 556 | 204 | | 2019 | 58 | 15 |
| 2009 | 498 | 82 | | 2020 | 50 | 9 |
| 2010 | 383 | 84 | | 2021 | 44 | 15 |
| 2011 | 354 | 95 | | 2022 | 34 | 6 |
| 2012 | 316 | 66 | | 2023 | 35 | 8 |
| 2013 | 291 | 60 | | 2024 | 28 | 5 |
| 2014 | 243 | 50 | | 2025 | 27 | 8 |
| 2015 | 234 | 38 | | 2026 | **29** | 7 |

Each fall comes from the district's own file for that year, counted on the 20th day of school.

| The building | 2024-25 | 2025-26 | 2026-27 |
|---|---|---|---|
| Students | 28 | 27 | 29 |
| Classrooms | 47 | 47 | 47 |
| Room for, whole building | 1,128 | 1,128 | 1,128 |
| Room for, after special, small and other rooms are taken out | 912 | 1,008 | 1,056 |

| The staff | People on the list | Open jobs | Yearly pay and benefits |
|---|---|---|---|
| September 30, 2024 | 26 | 6 | $2,818,771 |
| June 30, 2025 | 28 | 3 | $3,014,213 |
| September 30, 2026 | 24 | 3 | $2,953,590 |

The last line divided by 29 students is $101,848 a student. It is the staff list only, without the building, heating or central services.

## What it means in plain words
The district counts 24 seats for each of the 47 classrooms: 30 a room, at 80 percent. By that measure the whole school would fit into two rooms.

Of the 483 schools in the district's list for 2026-27, Douglass is the only one with more classrooms than students. It isn't the only emptying one: 285 of the 483 are classed "Underutilized", under 70 percent of what the district considers ideal.

![Births to mothers living in Chicago, every year from 2007 to 2023: 46,254 down to 26,950](CARD_2.png)

| Year | Births | Year | Births | Year | Births |
|---|---|---|---|---|---|
| 2007 | **46,254** | 2013 | 39,612 | 2019 | 32,880 |
| 2008 | 45,389 | 2014 | 40,137 | 2020 | 31,087 |
| 2009 | 44,449 | 2015 | 39,269 | 2021 | 28,909 |
| 2010 | 42,805 | 2016 | 37,999 | 2022 | 27,627 |
| 2011 | 41,532 | 2017 | 36,321 | 2023 | **26,950** |
| 2012 | 40,985 | 2018 | 34,857 | | |

## What the other side says
The teachers union and many community groups say that closing schools disrupts the learning of the children who are moved and harms mostly Black and Latino neighborhoods, and that the schools need support first. Chalkbeat Chicago and ProPublica report that University of Chicago research showed the closings of 2013 set students back, though a small number who went to high-performing schools fared better. The district says that its formula is "just one measure" and could overestimate the space.

On September 26, 2024 the Board of Education placed "a moratorium on closures, consolidations, and phase-outs for district-managed schools through school year 2026-2027". A new, fully elected board takes its seats in January 2027 and can decide otherwise.

## What speaks against a big reading
- **Fewer births didn't empty this school.** Its students of 2026 were born around 2008 to 2012, when births had only begun to fall. Families left the city, and the district lets teenagers choose among magnet, charter, selective and neighborhood schools. The births say what is coming for the whole city.
- **It is the extreme case,** not the typical school.
- **The start year matters.** 561 is the first fall with grades 9 to 12 only. Before that the school also had grades 7 and 8.
- **Small schools cost more a student everywhere,** and about half of the students here have special education needs (14 of 30 in the district's profile for 2024-25).
- More in `LIMITS.md`.

## Sources
- Chicago Public Schools, space utilization, 2024-25, 2025-26 and 2026-27 (last updated December 18, 2026)
- Chicago Public Schools, 20th-day membership, one file for each school year, 2005-06 to 2026-27: https://www.cps.edu/about/district-data/demographics/
- Chicago Public Schools, employee position rosters: https://www.cps.edu/about/finance/employee-position-files/
- Chicago Board of Education, Resolution 24-0926-RS1: https://www.cpsboe.org/content/actions/2024_09/24-0926-RS1.pdf
- Illinois Department of Public Health, births by place of residence, 2007 to 2023: https://dph.illinois.gov/data-statistics/vital-statistics/birth-statistics/more-statistics.html
- Chalkbeat Chicago and ProPublica, June 13, 2025: https://www.chalkbeat.org/chicago/2025/06/13/chicago-public-schools-declining-enrollment-causes-small-schools-high-costs/

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: 26,950 / 46,254 = 0.583, and 47 x 24 = 1,128.
