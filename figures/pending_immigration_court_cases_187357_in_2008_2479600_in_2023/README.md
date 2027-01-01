# Pending immigration court cases: 187,357 in 2008, 2,479,600 in 2023

**At the end of fiscal year 2008, 187,357 cases were pending in U.S. immigration courts. At the end of fiscal year 2023 it was 2,479,600, about 13 times as many. The number rose in every one of the 15 years between. The official table ends there; it says nothing about the years after 2023.**

![Pending cases in U.S. immigration courts at the end of every fiscal year from 2008 to 2023: 187,357 in 2008, 2,479,600 in 2023](CARD.png)

| Fiscal year | Pending on September 30 | Change | Received in the year | Completed in the year |
|---|---|---|---|---|
| 2008 | 187,357 |  | 250,723 | 229,998 |
| 2009 | 225,267 | +37,910 | 279,425 | 232,950 |
| 2010 | 264,271 | +39,004 | 272,606 | 223,983 |
| 2011 | 299,703 | +35,432 | 263,081 | 220,658 |
| 2012 | 329,261 | +29,558 | 235,864 | 187,701 |
| 2013 | 358,215 | +28,954 | 220,974 | 158,997 |
| 2014 | 432,437 | +74,222 | 258,917 | 149,911 |
| 2015 | 461,760 | +29,323 | 228,592 | 153,008 |
| 2016 | 521,664 | +59,904 | 267,128 | 153,585 |
| 2017 | 654,484 | +132,820 | 337,351 | 172,088 |
| 2018 | 799,159 | +144,675 | 359,947 | 204,169 |
| 2019 | 1,096,237 | +297,078 | 593,061 | 290,244 |
| 2020 | 1,267,494 | +171,257 | 423,038 | 248,054 |
| 2021 | 1,416,291 | +148,797 | 281,363 | 126,897 |
| 2022 | 1,800,947 | +384,656 | 753,759 | 334,302 |
| 2023 | 2,479,600 | +678,653 | 1,280,145 | 564,481 |

All case types. The same with its parts: `tables/1_pending_cases_every_year.tsv` and `tables/2_received_and_completed_every_year.tsv`.

## What it means in plain words
- **Pending** means that the case was still open on September 30, the last day of the fiscal year. A case that stays open for three years is in three of the yearly numbers, once in each.
- **Cases, not people.** One person can have more than one case.
- **Nearly all of them** (99% in 2023) began with a Notice to Appear, the paper with which Homeland Security starts removal proceedings. Asylum is one of the forms of relief a person can ask for there. The number isn't a count of asylum claims, of border crossings or of deportations.

## In and out
![Cases received and finished by U.S. immigration courts in every fiscal year from 2008 to 2023: 250,723 and 229,998 in 2008, 1,280,145 and 564,481 in 2023](CARD_2.png)

In each of the 16 years the courts received more cases than they completed. In 2023 they received about 5 times as many as in 2008 and completed about 2.5 times as many.

## Judges
Only cases that began with a Notice to Appear, and only judges who completed at least five of them in the year:

| Fiscal year | Judges | Completed per judge | Pending per judge |
|---|---|---|---|
| 2018 | 478 | 400 | 1,652 |
| 2019 | 502 | 539 | 2,153 |
| 2020 | 563 | 405 | 2,223 |
| 2021 | 569 | 202 | 2,456 |
| 2022 | 648 | 483 | 2,748 |
| 2023 | 748 | 697 | 3,289 |

From 2018 to 2023 the number of judges rose 56%, the number of these pending cases 211%. The numbers per judge are national averages.

## What speaks against a big reading
- **The table ends on September 30, 2023.** TRAC (Transactional Records Access Clearinghouse), which publishes its own counts of the courts, had 2,979,301 pending cases at the end of October 2026. In that month it counted 45,888 new cases and 97,874 completed ones, so more went out than came in. That is another publisher with its own count, so the two numbers don't belong on one line.
- **The country grew, too,** by 10.7% from 2008 to 2023. Per million residents it was 616 pending cases in 2008 and 7,363 in 2023, about 12 times as many.
- **The courts also completed more:** 229,998 cases in 2008, 564,481 in 2023. Per judge it was 400 in 2018 and 697 in 2023 (Notice to Appear cases).
- **A pending case isn't a measure of the wait.** For people who weren't detained, the median first case completed in 2023 had taken 979 days. In 2021 it was 1,126, in 2018 it was 615. That covers completed cases only.
- **No cause is shown here.** The tables count cases. They don't say why the number rose.

More in `LIMITS.md`.

## Sources
- Bureau of Justice Statistics, Immigration Court Statistics, Fiscal Years 2018–2023: Cases Referred via Notice to Appear, NCJ 311393, September 17, 2026: table 1 (page 2), table 3 (page 10), appendix table 4 (page 18). https://bjs.ojp.gov/document/icsfy1823.pdf
- Its data tables: https://bjs.ojp.gov/document/icsfy1823.zip
- Census Bureau, residents in July 2008 and July 2023
- TRAC, Immigration Court Quick Facts, October 2026: https://tracreports.org/immigration/quickfacts/eoir.html

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again from the Bureau's own workbooks and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
