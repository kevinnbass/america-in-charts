# California's community colleges: administrators up 45 percent, students down 9 percent

**From 2013-14 to 2023-24, California's 73 community college districts reported 45 percent more administrators, 7 percent more support staff and 3 percent more faculty, while students fell by 9 percent. All are counted in full-time equivalents. The State Auditor, who published the numbers in April 2025, questions how reliable the staff counts are.**

![Change at California's community colleges from 2013-14 to 2023-24 in full-time equivalents: administrators up 45 percent, support staff up 7, faculty up 3, students down 9](CARD.png)

| Group | Change, 2013-14 to 2023-24 |
|---|---|
| Administrators | **+45%** |
| Support staff | +7% |
| Faculty | +3% |
| Students | **-9%** |

Every year that the report prints:

| Fiscal year | Students per administrator | Students per faculty job | Administrators | Faculty | Support staff |
|---|---|---|---|---|---|
| 2012-13 | 354.83 | 33.65 | 3,236 | 34,122 | 23,206 |
| 2013-14 | 356.50 | 32.83 | 3,272 | 35,538 | 23,180 |
| 2014-15 | 350.04 | 33.04 | 3,372 | 35,717 | 23,085 |
| 2015-16 | 326.25 | 31.78 | 3,637 | 37,343 | 23,991 |
| 2016-17 | 300.09 | 30.55 | 3,912 | 38,418 | 24,888 |
| 2017-18 | 283.41 | 32.12 | 4,142 | 36,548 | 25,217 |
| 2018-19 | 266.80 | 30.33 | 4,303 | 37,847 | 25,209 |
| 2019-20 | 257.64 | 29.84 | 4,407 | 38,050 | 25,807 |
| 2020-21 | 234.16 | 29.07 | 4,361 | 35,130 | 24,821 |
| 2021-22 | 214.76 | 26.72 | 4,330 | 34,795 | 23,640 |
| 2022-23 | 204.65 | 27.96 | 4,748 | 34,746 | 24,599 |
| 2023-24 | 224.21 | 29.23 | not printed | not printed | not printed |

Staff in full-time equivalents. The report gives the staff totals up to 2022-23 and the ratios up to 2023-24.

![Students per administrator at California's community colleges, every year from 2012-13 to 2023-24: 357 in 2013-14, 205 in 2022-23, 224 in 2023-24](CARD_2.png)

## What it means in plain words
A full-time equivalent adds up part-time work: two half-time jobs count as one, and so do two half-time students. Administrators are presidents, vice presidents, deans and other managers. Faculty are professors, counselors and librarians. Support staff are clerks, classroom aides, technicians and trades.

In 2013-14 there were 356.50 students for each administrator, in 2023-24 there were 224.21. That is 37 percent fewer. It is a division of statewide totals, not the picture of one college.

The auditor took a closer look at ten districts. At eight the administrators grew, and at seven of them the students fell at the same time:

| District | Administrators | Faculty | Support staff | Students |
|---|---|---|---|---|
| El Camino | +14% | +14% | +5% | -10% |
| Los Rios | +31% | +1% | +5% | -11% |
| Merced | -3% | +20% | +22% | +6% |
| MiraCosta | +86% | +13% | +39% | -15% |
| Mt. San Antonio | +39% | +4% | +35% | +12% |
| Napa | -11% | -5% | -5% | -41% |
| Redwoods | +23% | -13% | +12% | -7% |
| Rio Hondo | +66% | +13% | +16% | -12% |
| San Diego | +86% | +16% | -4% | -10% |
| San Mateo | +45% | +3% | +39% | -20% |

MiraCosta and San Mateo dispute their administrator numbers (see `LIMITS.md`). One of the eight, Los Rios, "was not able to provide" the documents justifying its new positions. Its approvals often take place in committees that aren't always required to keep formal records (pp. 41 and 42).

The auditor recommended that the Legislature consider a yearly report on each new administrator position, its reason and its funding. On April 8, 2026 the Legislature had taken no action on it.

## What the other side says
- **Grants need managers.** Most of the ten districts said that growing grant and restricted programs were a factor; many of them require people to oversee them.
- **Support for students.** Mt. San Antonio named more student support services. MiraCosta named programs that the Legislature expanded.
- **The data are wrong for us.** San Mateo's payroll data show administrators up 17 percent, not 45. MiraCosta claims 29 percent from 2014-15.
- **Faculty follow enrollment.** Some districts said that fewer students and fewer remedial classes after state laws of 2017 and 2022 held faculty numbers down.
- **Results improved.** The report says transfer degrees and completed transfer-level math and English courses rose from 2018-19 to 2023-24.

## What speaks against a big reading
- **The staff counts are shaky.** The auditor calls them "of undetermined reliability". Without the six districts that reported zero or less than one administrator in some year, the growth up to 2022-23 is 47 percent instead of 45, so those gaps don't cause it. Other errors can remain.
- **Administrators are a small group:** 4,748 full-time equivalents in 2022-23, against 34,746 faculty.
- **Students have been coming back.** By the Chancellor's Office's separate count:

| Fiscal year | Full-time equivalent students |
|---|---|
| 2021-22 | 899,301 |
| 2022-23 | 939,318 |
| 2023-24 | 1,045,754 |
| 2024-25 | 1,090,876 |
| 2025-26 | 1,134,044 |

- **No cause and no waste is in these tables.** More in `LIMITS.md`.

## Sources
- California State Auditor, "California Community Colleges: Oversight of the 50 Percent Law Is Ineffective, and the Law Could Be Amended to Better Support Students", report 2023-126, April 8, 2025: https://www.auditor.ca.gov/wp-content/uploads/2025/04/2023-126-Report.pdf
- The same office, follow-up page on the recommendations, updated October 8, 2026: https://www.auditor.ca.gov/reports/responses-2023-126-all/
- California Community Colleges Chancellor's Office, "Full-Time Equivalent Student (FTES) Report", September 24, 2026: https://www.cccco.edu/wp-content/uploads/2026/10/2026-full-time-equivalent-student-ftes-1.3-a11y.pdf

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: the four changes are printed on page 39 of the report, the ratios on page 49.
