# The IRS forgave penalties, but you had to know to ask

**In fiscal 2025 nearly 220,000 taxpayers got a penalty for filing or paying late waived under the IRS's first-time rule. Had the waiver been automatic, over 1.5 million would have gotten relief, the National Taxpayer Advocate estimates.**

![Two bars: nearly 220,000 taxpayers got the waiver, over 1.5 million would have gotten it if it had been automatic](CARD.png)

| What | Number | Unit | Year |
|---|---|---|---|
| Got the waiver through the manual process | 220,000 | taxpayers, "nearly" | fiscal 2025 |
| Would have gotten relief if it had been automatic | 1,500,000 | taxpayers, "over", estimate | fiscal 2025 |
| Waived a year before automation | 350,000 | penalties, estimate | memorandum of 2017 |
| Waived a year with automation | 1,700,000 | penalties, estimate | memorandum of 2017 |

## What it means
The IRS may waive a first penalty for filing or paying late when the three years before were clean. Until 2026 a taxpayer generally had to ask for it. An IRS legal memorandum of September 28, 2017 already carried the agency's estimate that automatic waivers would raise the number from 350,000 to 1.7 million penalties a year. On July 8, 2026 the IRS announced that it would begin to phase in automatic waivers for returns of tax year 2025.

The Advocate, an independent office inside the IRS, writes that eligible taxpayers missed out because they "did not know it was available, did not understand how to request it, could not get through to the IRS, or did not have a tax professional advising them".

## Six rules of the tax code in plain words
| Rule | The number | Who can use it | The catch |
|---|---|---|---|
| Rent out your own home | fewer than 15 days a year: the rent isn't reported | whoever also uses the home as a residence | more than 14 days of own use that year; no rental costs deducted; from day 15 all the rent counts |
| Zero federal tax on long-term gains | 2027: taxable income up to $102,100 (couple) or $51,050 (single) | whoever held the stock for more than a year | the gain is part of the taxable income; with the standard deduction of $33,200 a couple comes to about $135,300 before it |
| Tax debts run out | generally 10 years from the assessment | whoever owes assessed federal tax | bankruptcy, a request for a payment plan or an offer to settle, life abroad and more stop or lengthen the clock |
| Late penalty waived | three clean years before | taxpayers with a record of filing and paying on time | generally on request until 2026; automatic waivers announced in July 2026, to be phased in; tax and interest remain due |
| Saver's Match | from 2027: 50% of the first $2,000, at most $1,000 a person a year | full match up to $41,000 (couple) or $20,500 (single) | on request, with the 2027 return filed in 2028; no full-time students, no dependents; partial above these lines, none from $71,000 and $35,500 |
| Earned Income Tax Credit | 2026: up to $8,231 with three or more children | workers with low or moderate pay | on request, with a tax return; income limits; less with fewer children |

![The IRS's sentence on minimal rental use, with the words "don't report any of the rental income" marked](CARD_2.png)

This is general information on federal tax, as the IRS's papers stood on January 1, 2027. It isn't advice to one person.

## How many miss the Earned Income Tax Credit
| Tax year | Eligible people who got it | Who didn't |
|---|---|---|
| 2023 | 82.2% | 17.8% |
| 2022 | 80.8% | 19.2% |
| 2021 | 80.8% | 19.2% |
| 2020 | 76.3% | 23.7% |
| 2019 | 79.3% | 20.7% |
| 2018 | 78.1% | 21.9% |
| 2017 | 77.8% | 22.2% |
| 2016 | 78.6% | 21.4% |
| 2015 | 79.2% | 20.8% |
| 2014 | 79.4% | 20.6% |

The Census Bureau estimates these shares together with the IRS. The years 2020 and 2023 use another method of weighting and can't be compared with the others. For 2023 the official national estimate comes from another survey: 79.7% got it, so 20.3% didn't. The IRS sums it up as "about one in five".

## What the other side says
- All of these rules are public, and the IRS explains each on its own website, free of charge.
- The IRS holds an awareness day for the Earned Income Tax Credit every year and offers an online assistant for it.
- In July 2026 the IRS announced automatic penalty waivers. The Advocate called it "a major taxpayer win".
- A penalty rewards those who pay on time. A waiver that everybody expects could weaken it.

## What speaks against a big reading
- The 1.5 million is an estimate, and the taxpayers in it are people and businesses.
- The 350,000 and 1.7 million of 2017 count penalties, the numbers of 2025 count taxpayers. They can't be subtracted from each other.
- The papers don't say how many people miss the rental rule, the zero rate on gains or the ten-year limit.
- The zero rate and the rental rule help only those who own stock or a home. The credit and the match go to people with low pay.

More in `LIMITS.md`.

## Sources
- **The waiver in 2025:** https://www.taxpayeradvocate.irs.gov/news/nta-blog/long-awaited-taxpayer-win-irs-implements-automatic-penalty-relief/2026/07
- **The memorandum of 2017, page 2:** https://www.irs.gov/pub/lanoa/PMTA-2018-2.pdf
- **The waiver's rules:** https://www.irs.gov/payments/administrative-penalty-relief
- **Renting out a home:** https://www.irs.gov/taxtopics/tc415 and https://www.irs.gov/publications/p527
- **Zero rate on gains in 2027, page 7:** https://www.irs.gov/pub/irs-drop/rp-26-35.pdf
- **Ten years to collect:** https://www.irs.gov/filing/time-irs-can-collect-tax
- **Saver's Match:** https://www.irs.gov/credits-deductions/savers-match
- **Earned Income Tax Credit:** https://www.irs.gov/tax-professionals/eitc-central/eitc-participation-rate-by-state

Every address, day and checksum: `sources.tsv`. Every passage word for word: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` takes each number out of the official passages again and stops on any changed digit. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow).
