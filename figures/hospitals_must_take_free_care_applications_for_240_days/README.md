# You have 240 days to ask a nonprofit hospital for free care

**A nonprofit hospital in the United States must accept an application for financial help for at least 240 days after the first bill it sends once you have left, even if a collector already has the bill. Who gets free care is set by each hospital. Mayo Clinic's own check of accounts in collections marked $181 million from 2023 to August 2025 that might have qualified for its aid.**

![The hospital must take your application for 240 days; no lawsuit and no credit report for 120 days; and the IRS passage on refunds](CARD.png)

## The days
| Days after the first bill | What the IRS rule says |
|---|---|
| 120 days | Before then the hospital may not sue, garnish wages, place a lien or report you to a credit bureau |
| 240 days | Until then it must accept and process an application. The time can be longer |

If you qualify and have already paid, the hospital must refund what you paid above the amount you owe, also if you paid a collector, unless it is under $5.

## Income limits for a family of four
![Income limits of five hospital groups for a family of four: free care up to $82,500 at Northwestern Medicine and Cleveland Clinic](CARD_2.png)

The poverty line for a family of four in 2026 is $33,000 (48 States and Washington, D.C.).

| Hospital group | Free care up to, of the poverty line | In dollars | Lower prices up to | In dollars |
|---|---|---|---|---|
| Northwestern Medicine | 250% | $82,500 | 600% | $198,000 |
| Cleveland Clinic | 250% | $82,500 | 400% | $132,000 |
| Mayo Clinic | 200% | $66,000 | 400% | $132,000 |
| Kaiser, Southern California | 200% | $66,000 | 400% | $132,000 |
| Mass General Brigham | 150% | $49,500 | 300% | $99,000 |

These are limits for patients without insurance. Whom else each rule covers stands in `tables/2_income_limits_family_of_four_2026.tsv`.

## The second way in: a big bill
| Hospital group | Share of yearly income | What is counted | What you can get |
|---|---|---|---|
| Kaiser, Northern California | 10% | a year of your own costs for care, dental care and medication | can qualify for aid |
| Mass General Brigham | 40% | a year of medical costs, if income is over six times the poverty line (30% from three to six times) | 60% or 70% off |
| Mayo Clinic | 25% | the balance | cut at least to what the plans of insured patients pay |
| Cleveland Clinic | 25% | the balance of one episode of care | decided case by case; if approved, those charges are covered |
| Northwestern Medicine | 25% | what you pay in twelve months, if income is up to six times the poverty line | you pay no more than that |

## Mayo Clinic's own check
| Tax year | Bad debt | Of it, might have qualified for aid | Share |
|---|---|---|---|
| 2023 | $215,918,268 | $89,929,784 | 41.6% |
| 2024 | $167,237,036 | $66,999,916 | 40.1% |
| 2025 | $242,231,325 | $24,257,179 | 10.0% |
| Three years together | $625,386,629 | $181,186,879 | 29.0% |

Mayo writes in its tax returns that in 2023 it began to presume some patients eligible without a formal application, and checked accounts in collections by the same measure, every month, until August 2025. Accounts of patients at up to twice the poverty line "were adjusted monthly". It wrote the amounts off as bad debt.

## What it means in plain words
A hospital bill from a nonprofit isn't final on the day it comes. Ask the billing office for the "financial assistance policy" and the form. The hospital must give both free, on paper, in the emergency room and the admissions area or by mail. Insurance doesn't shut you out everywhere. A collector doesn't shut you out either.

## What the other side says
- Hospitals must already tell patients: a notice on every bill, a summary at intake or discharge, signs in the emergency room.
- Cleveland Clinic writes that it and its collectors don't report to credit bureaus and don't garnish wages. It also uses databases to find patients who qualify.
- Mayo Clinic writes that it suspends collection when a patient applies, and that it considers aid before it uses a collector.

## What speaks against a big reading
- The $181 million is Mayo's own estimate of what might have qualified. It is no count of patients, of payments or of wrong bills, and the returns name no broken rule.
- The share at Mayo fell from 41.6% of the year's bad debt to 10.0%, and its check ended in August 2025.
- Five groups aren't all American hospitals. Many set lower limits, and the federal rule doesn't say who must get free care.
- The rule binds nonprofit hospitals, not those run for profit.
- More in `LIMITS.md`.

## Sources
- IRS, Billing and Collections, Section 501(r)(6): https://www.irs.gov/charities-non-profits/billing-and-collections-section-501r6
- IRS, Financial Assistance Policy, Section 501(r)(4): https://www.irs.gov/charities-non-profits/financial-assistance-policy-and-emergency-medical-care-policy-section-501r4
- The regulation, 26 CFR 1.501(r)-1: https://www.law.cornell.edu/cfr/text/26/1.501%28r%29-1
- The hospitals' policies, Mayo's three tax returns and the poverty line: every address, day and checksum in `sources.tsv`

## How to check
`python3 build/count.py --check` counts every table again from `sources/` and stops on any changed number, in the tables and on this page. It needs Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: in Mayo's returns, Schedule H, Part III, lines 2 and 3, and the explanation of line 3 in Part VI.
