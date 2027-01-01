# First immigration cases that were terminated: 11% in 2018, 48% in 2022, 10% in 2026

**In fiscal year 2018, 10.6% of the first cases that U.S. immigration courts completed ended in a termination. In fiscal 2022 it was 47.9%, the highest share of the nine years shown here. By fiscal 2026 it was back at 10%.**

![Share of completed first immigration cases that were terminated, every fiscal year from 2018 to 2026: 11% in 2018, 48% in 2022, 10% in 2026](CARD.png)

| Fiscal year | Completed first cases | Terminated | Share | Removal order | Relief | Voluntary departure | Other |
|---|---|---|---|---|---|---|---|
| 2018 | 179,738 | 18,984 | 10.6% | 115,687 | 22,754 | 21,839 | 474 |
| 2019 | 258,321 | 20,579 | 8.0% | 180,622 | 30,355 | 26,265 | 500 |
| 2020 | 218,794 | 19,941 | 9.1% | 159,588 | 23,458 | 15,552 | 255 |
| 2021 | 100,788 | 42,756 | 42.4% | 35,612 | 17,539 | 4,668 | 213 |
| 2022 | 291,963 | 139,971 | 47.9% | 108,180 | 36,178 | 5,886 | 1,748 |
| 2023 | 494,542 | 207,819 | 42.0% | 230,997 | 45,608 | 8,370 | 1,748 |
| 2021 to 2023 | 887,293 | 390,546 | 44.0% | 374,789 | 99,325 | 18,924 | 3,709 |

The Bureau of Justice Statistics' table ends with 2023. Later counts put terminations and dismissals together:

| Fiscal year | First decisions | Terminated or dismissed | Who says so |
|---|---|---|---|
| 2024 | 666,177 | 45% | Congressional Research Service |
| 2025 | 767,398 | 27% | Congressional Research Service |
| 2026 | 945,531 | 94,413, which is 10.0% | Immigration Analytics, copying the courts' year-end table |

For 2023 the Congressional Research Service has 42%, the same as the Bureau. So the two kinds of count can stand side by side.

## What it means in plain words
- **A first case** is the first one that a person has before an immigration court after a Notice to Appear, the document with which Homeland Security starts a removal case.
- **Terminated**, in the Bureau's words: "Proceedings ending by either the government or an immigration judge. The alien does not receive a removal order but is not granted an official status to stay in the United States. The alien may receive a new NTA later." NTA is the Notice to Appear.
- **"No answer"** on the card is our short form for that. The Bureau writes that in 2023 "42% of cases were terminated without a finding".

## How first cases ended, 2021 to 2023
![How 887,293 first cases ended in fiscal 2021 to 2023: 390,546 terminated, 374,789 removal orders, 99,325 relief, 18,924 voluntary departures, 3,709 other](CARD_2.png)

Almost four cases were terminated for each one that ended in relief (3.93).

## What the other side says
**"Many were thrown out because the charges hadn't been filed."** True. TRAC, a nonprofit that works with court records, counted 182,263 dismissals in fiscal 2021 to 2023 because Homeland Security hadn't filed the Notice to Appear by the hearing. With every one of them taken out of the terminations and out of the completed cases, the share is:

| Fiscal year | Dismissed, no notice filed (TRAC) | Share terminated | Share with all of those taken out |
|---|---|---|---|
| 2018 | 708 | 10.6% | 10.2% |
| 2019 | 8,192 | 8.0% | 5.0% |
| 2020 | 6,482 | 9.1% | 6.3% |
| 2021 | 33,802 | 42.4% | 13.4% |
| 2022 | 79,592 | 47.9% | 28.4% |
| 2023 | 68,869 | 42.0% | 32.6% |

So missing notices can account for most of the jump in 2021 and for much of 2022. The share of 2023 is still 3.2 times that of 2018.

**"Some were ended for a good reason."** Also true. A judge can terminate a case when the charge can't be sustained, or when the person has become a citizen or gained a lawful status since (Congressional Research Service).

**"The government chose its priorities."** The same office wrote in February 2024 that the dismissals and terminations of 2023 "likely reflect DHS's use of prosecutorial discretion to dismiss nonpriority cases". DHS is Homeland Security.

## What speaks against a big reading
- **The share has fallen.** It was 27% in 2025 and 10% in 2026.
- **Removal orders grew, too:** from 115,687 in 2018 to 230,997 in 2023, twice as many. In 2023 there were more of them than terminations.
- **Removal orders and voluntary departures together** were 393,713 in 2021 to 2023, slightly more than the 390,546 terminations.
- **A termination also helps the person.** The Bureau calls it "a form of relief to the alien to remain in the country", without any legal status.
- **The report gives no reasons.** It doesn't divide terminations into missing notices, faulty charges, new legal status and dropped cases.

More in `LIMITS.md`.

## Sources
- Bureau of Justice Statistics, Immigration Court Statistics, Fiscal Years 2018–2023: Cases Referred via Notice to Appear, NCJ 311393, September 17, 2026: table 2 (page 9), definitions (page 4), findings (pages 3 and 8). https://bjs.ojp.gov/document/icsfy1823.pdf and its tables, https://bjs.ojp.gov/document/icsfy1823.zip
- Congressional Research Service, case outcomes of fiscal 2023, 2024 and 2025: IN12318, IN12501, IN12638
- TRAC, report 739, March 20, 2024: https://tracreports.org/reports/739/
- Immigration Analytics, December 10, 2026: https://immigration-analytics.com/2026/12/10/immigration-court-removal-orders-fy2026/

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
