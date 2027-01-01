# Teachers per district official: 51 in 2000, 36 in 2022

**In fall 2000, American public schools had 51 teachers for each school district official or administrator. In fall 2022 they had 36. Both are counted in full-time equivalents. The line went up and down in between and was highest in 2006, at 59.**

![Teachers per school district official or administrator in U.S. public schools, every fall from 2000 to 2022: 51 in 2000, 59 in 2006, 36 in 2022](CARD.png)

| Fall | Teachers | District officials and administrators | Teachers per official |
|---|---|---|---|
| 2000 | 2,941,461 | 57,837 | **50.86** |
| 2001 | 2,999,528 | 63,517 | 47.22 |
| 2002 | 3,034,123 | 62,781 | 48.33 |
| 2003 | 3,048,652 | 63,418 | 48.07 |
| 2004 | 3,090,925 | 64,101 | 48.22 |
| 2005 | 3,143,003 | 62,464 | 50.32 |
| 2006 | 3,166,391 | 53,722 | 58.94 |
| 2007 | 3,199,995 | 59,361 | 53.91 |
| 2008 | 3,222,154 | 62,153 | 51.84 |
| 2009 | 3,209,672 | 63,969 | 50.18 |
| 2010 | 3,099,095 | 64,597 | 47.98 |
| 2011 | 3,103,263 | 62,884 | 49.35 |
| 2012 | 3,109,101 | 65,420 | 47.53 |
| 2013 | 3,113,764 | 66,732 | 46.66 |
| 2014 | 3,132,351 | 68,962 | 45.42 |
| 2015 | 3,151,497 | 67,778 | 46.50 |
| 2016 | 3,169,499 | 70,357 | 45.05 |
| 2017 | 3,169,750 | 74,411 | 42.60 |
| 2018 | 3,169,762 | 74,366 | 42.62 |
| 2019 | 3,198,170 | 77,875 | 41.07 |
| 2020 | 3,195,800 | 83,821 | 38.13 |
| 2021 | 3,214,242 | 85,114 | 37.76 |
| 2022 | 3,228,895 | 88,623 | **36.43** |

Staff in full-time equivalents, 50 states and D.C. 2001 comes from an older edition of the table, because the newer one leaves that fall out. From 2020 on, missing counts of some states are estimated.

## What it means in plain words
Two half-time jobs count as one full-time equivalent. The number divides all teachers in the country by all district officials and administrators. It doesn't say how many teachers one official is in charge of, or what a typical district looks like.

There are more teachers than in 2000, not fewer. The officials grew faster.

![Growth from fall 2000 to fall 2022: pupils 5 percent, teachers 10 percent, district officials and administrators 53 percent](CARD_2.png)

| | Fall 2000 | Fall 2022 | Change |
|---|---|---|---|
| Pupils | 47,203,539 | 49,618,464 | +5.1% |
| Teachers | 2,941,461 | 3,228,895 | +9.8% |
| Principals and assistant principals | 141,792 | 196,788 | +38.8% |
| District officials and administrators | 57,837 | 88,623 | +53.2% |
| District instruction coordinators | 39,433 | 100,715 | +155.4% |

Only the fourth line is in the finding. Principals, instruction coordinators, aides and support staff are counted apart. With the coordinators added to the officials, it is 30 teachers in 2000 and 17 in 2022.

## What speaks against a big reading
- **1980 looks like 2022.** In fall 1980 there were 37.5 teachers per official. Kinds of staff were sorted differently then, so the two are only roughly comparable.
- **It didn't fall every year.** It rose in 2002, 2004, 2005, 2006, 2011, 2015 and 2018.
- **The officials are a small group:** 1.0% of all staff in 2000, 1.3% in 2022.
- **Pupils didn't lose teachers by it.** There were 16.0 pupils per teacher in 2000 and 15.4 in 2022.
- **Part of the last three years is estimated.** For 2022 that is all of Utah's staff and California's prekindergarten teachers.
- **No cause and no cost is in these tables.** More in `LIMITS.md`.

## Sources
- National Center for Education Statistics, Digest of Education Statistics 2023, table 213.10, staff by type of assignment, to fall 2022: https://nces.ed.gov/programs/digest/d23/tables/dt23_213.10.asp?current=yes
- The same, Digest 2012, table 92, for fall 2001 and 1995 to 1999: https://nces.ed.gov/programs/digest/d12/tables/dt12_092.asp
- The same, Digest 2025, table 203.20, pupils: https://nces.ed.gov/programs/digest/d25/tables/dt25_203.20.asp?current=yes
- The same, Digest 2023, table 213.20, staff by state, fall 2022: https://nces.ed.gov/programs/digest/d23/tables/dt23_213.20.asp?current=yes

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: 2,941,461 / 57,837 = 50.86 and 3,228,895 / 88,623 = 36.43.
