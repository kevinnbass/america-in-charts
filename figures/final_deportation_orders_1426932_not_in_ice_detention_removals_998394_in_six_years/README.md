# Final deportation orders: 1,426,932 people not in ICE detention, more than six years of removals

**On September 30, 2024, 1,426,932 people had a final order of removal and were not in ICE detention. 13,193 people with a final order were in detention, so about 99 of 100 were outside it. In the six fiscal years that ended that day, ICE made 998,394 removals.**

![1,426,932 people with a final deportation order outside ICE detention on September 30, 2024, beside 998,394 ICE removals in fiscal years 2019 to 2024](CARD.png)

## The final orders on September 30, 2024
|  | People | Percent |
|---|---|---|
| not in ICE detention | 1,426,932 | 99.08 |
| in ICE detention | 13,193 | 0.92 |
| together | 1,440,125 | 100.00 |

ICE also counted 6,257,773 people outside detention who had no final order. They are not in the number above.

## A newer number

The Congressional Research Service gives a later one, for February 26, 2026: of the 7.3 million people on ICE's list of cases outside detention, "an estimated 1.6 million with final orders of removal" ([ICE and the Non-Detained Docket, April 24, 2026](https://www.everycrsreport.com/files/2026-04-24_IF13208_e7d1c11064e06915a6082d36ce2a73e905669a96.pdf)). It is an estimate, and ICE's own report for 2024 is an exact count, so the two aren't drawn on one chart. The same paper says that the list leaves out people "with a confirmed departure or death".

## ICE removals
| Fiscal year | Removals |
|---|---|
| 2016 | 240,255 |
| 2017 | 226,119 |
| 2018 | 256,085 |
| 2019 | 267,258 |
| 2020 | 185,884 |
| 2021 | 59,011 |
| 2022 | 72,177 |
| 2023 | 142,580 |
| 2024 | 271,484 |
| 2019 to 2024 together | 998,394 |

Fiscal years run from October to September. Donald Trump was president until January 20, 2021, in fiscal 2021, and Joe Biden after that.

## Orders that began at the southwest border
![Removal orders not carried out by December 31, 2023, by the fiscal year of the border stop, 2014 to 2023, 662,670 together](CARD_2.png)

| Fiscal year of the stop | Stops | Orders not carried out by December 31, 2023 | Of these, ordered in the person's absence |
|---|---|---|---|
| 2014 | 544,670 | 56,300 | 37,260 |
| 2015 | 403,470 | 39,080 | 22,310 |
| 2016 | 505,090 | 67,890 | 37,390 |
| 2017 | 385,190 | 50,860 | 32,360 |
| 2018 | 497,700 | 71,010 | 50,520 |
| 2019 | 957,160 | 162,990 | 128,920 |
| 2020 | 448,730 | 13,340 | 9,710 |
| 2021 | 1,725,240 | 79,500 | 53,710 |
| 2022 | 2,339,010 | 82,750 | 62,370 |
| 2023 | 2,188,600 | 38,950 | 28,510 |
| total printed by DHS | 9,994,850 | 662,670 | 463,060 |

## What it means in plain words
- **A final order** means that the decision to remove a person has been made inside the immigration system: for example, the appeals board has turned down the appeal.
- **Not in ICE detention** says where the person was not. ICE follows people outside detention in other ways, such as reporting dates.
- **A removal** is a confirmed departure that ICE carried out. ICE's figure includes returns.
- **90 days** is the time the law gives the government to remove a person after a final order. The law also names exceptions.

## What the other side says
- **Some countries do not take their people back.** ICE wrote in its fiscal 2019 report that "a small number of countries fail to honor such requests or take a longer time to do so", and that most countries cooperate.
- **The law bars some returns.** Nobody may be sent to a country where their life or freedom would be threatened for reasons such as religion or political opinion. The law has exceptions, among them for people convicted of a particularly serious crime.
- **Detention has limits, too.** ICE explains that under a Supreme Court ruling of 2001 it may, with narrow exceptions, not hold a person beyond about six months when removal is not likely in the foreseeable future.
- **Removals rose.** The 271,484 removals of fiscal 2024 were the most of the six years.

## What speaks against a big reading
- **The number is one day, September 30, 2024.** It is not a count of today.
- **It does not show that all these people were still in the country.** It does not show that they were hiding, either, or that they had committed crimes.
- **The report does not say why they had not been removed.** It prints one bar for all of them.
- **The two bars of the card are two different things.** One is people on a day, the other is removals over six years, and many removals were of people who never stood in the first bar. The card compares sizes. With fiscal 2018 added, the removals are still fewer (1,254,479). With 2017 as well, they are more (1,480,598).
- **The border table counts stops, not people,** and later years had less time to end in an order.

More in `LIMITS.md`.

## Sources
- ICE Annual Report, Fiscal Year 2024, December 19, 2024: figure 14 (page 23), figure 20 (page 27), figure 23 (page 31). https://www.ice.gov/doclib/eoy/iceAnnualReportFY2024.pdf
- ICE, Fiscal Year 2019 Enforcement and Removal Operations Report: page 10 and figure 13. https://www.ice.gov/sites/default/files/documents/Document/2019/eroReportFY2019.pdf
- Homeland Security, FY23 Enforcement Lifecycle Report, January 17, 2025, and its appendix tables. https://ohss.dhs.gov/topics/immigration/immigration-enforcement/enforcement-lifecycle-reports/fy23-enforcement-lifecycle
- United States Code, title 8, section 1231

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again from `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
