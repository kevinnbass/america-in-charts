# ICE got 3,145,375 overstay leads and investigated 496, fiscal 2021 to 2024

**From fiscal year 2021 to 2024, Immigration and Customs Enforcement (ICE) received 3,145,375 leads on foreign nationals suspected of overstaying or breaking the terms of their entry. It judged 21,885 of them viable, investigated 496 and arrested eight people from those investigations. Of the 1,769 leads with its highest threat rating it investigated 84 and arrested two people. Another 263 arrests came from lead investigations opened in earlier years, and 16,641 arrests of overstays from other ICE work.**

![ICE got 3,145,375 overstay leads in fiscal 2021 to 2024, judged 21,885 fit to pursue, investigated 496 and made 8 arrests from those investigations](CARD.png)

| Fiscal year | Leads received | Judged viable | Investigated | Arrests from those investigations |
|---|---|---|---|---|
| 2021 | 589,294 | 20,648 | 414 | 4 |
| 2022 | 791,723 | 415 | 29 | 0 |
| 2023 | 897,702 | 615 | 40 | 2 |
| 2024 | 866,656 | 207 | 13 | 2 |
| **Four years** | **3,145,375** | **21,885** | **496** | **8** |

## The leads with the highest threat rating
![Each of 1,769 squares is one lead with ICE's highest threat rating; 84 were investigated, with 2 arrests](CARD_2.png)

| Fiscal year | Leads rated Priority 1 | Investigated | Arrests from those investigations |
|---|---|---|---|
| 2021 | 545 | 15 | 0 |
| 2022 | 409 | 23 | 0 |
| 2023 | 610 | 35 | 1 |
| 2024 | 205 | 11 | 1 |
| **Four years** | **1,769** | **84** | **2** |

## All arrests of overstays in the report
| Where the arrest came from | 2021 | 2022 | 2023 | 2024 | Four years |
|---|---|---|---|---|---|
| Investigations of these leads | 4 | 0 | 2 | 2 | 8 |
| Lead investigations opened in earlier years | 196 | 8 | 29 | 30 | 263 |
| **Began with a lead (our sum)** | 200 | 8 | 31 | 32 | **271** |
| Other investigations of Homeland Security Investigations | 60 | 15 | 47 | 61 | 183 |
| Other operations of Enforcement and Removal Operations | 3,110 | 2,565 | 5,338 | 5,445 | 16,458 |
| **Didn't begin with a lead (our sum)** | 3,170 | 2,580 | 5,385 | 5,506 | **16,641** |

All ratings by year: `tables/4_leads_by_rating.tsv`.

## What it means in plain words
- **A lead** is a record that Customs and Border Protection sends to ICE every day: somebody let in for a limited time seems to have stayed too long or broken the terms of entry. Tourists, students, temporary workers and visitors without a visa (Visa Waiver Program) are among them.
- **Viable** means that ICE had checked the record and held enforcement to be justified and feasible. The lead also had to fit ICE's priorities of that time.
- **Priority 1** is ICE's rating for the highest potential threat to national security or public safety. The report says that such a person "may be a known or suspected terrorist on a terrorist watchlist".
- **Two offices of ICE** worked on the leads. Homeland Security Investigations rated them all and investigated 491. Enforcement and Removal Operations got 2,837,188 leads without a priority rating, investigated 5 and arrested two people.
- **A fiscal year** runs from October to September. The four years run from October 2020 to September 2024.

## What the other side says
- ICE wrote on August 26, 2026: "However, the utility of this audit is affected by the timing and scope of the OIG’s work." It pointed out that the audit ends with fiscal 2024 and that its priorities have changed.
- ICE officials said that they lacked the resources to investigate all leads. They couldn't say how much they needed, because ICE didn't track what it spent on them.
- ICE agreed with the report's one recommendation, a plan for more investigations and enforcement on Priority 1 leads. Its own estimate for completion is September 30, 2027.

## What speaks against a big reading
- **Eight isn't the number of overstays arrested.** With lead investigations from earlier years it is 271, and other ICE work led to 16,641 more arrests.
- **A lead isn't a proven danger,** and the rating isn't either. It uses age, country of origin, gender and government databases.
- **Most leads weren't judged viable.** ICE held 21,885 of them, 0.7 percent, fit for a case. That test asks whether the person has left or changed status, whether there is a current address, and whether the case fits ICE's priorities.
- **An order narrowed the work.** A Homeland Security memo of September 30, 2021 limited enforcement to threats to national security, public safety and border security. Viable leads fell from 20,648 in fiscal 2021 to 415 in fiscal 2022. The memo was cancelled on January 20, 2025.
- **Addresses were missing.** At the end of fiscal 2024, 194 of the 205 Priority 1 leads couldn't be referred, partly for that reason.
- **The report ends with September 2024.** It says nothing about the years after that.

More in `LIMITS.md`.

## Source
Department of Homeland Security, Office of Inspector General, "In FY 2021 - FY 2024, ICE Took Limited Action on Nonimmigrant Overstays, Including Those Deemed High Risk to National Security", OIG-26-38, September 29, 2026: tables 2 to 8 on PDF pages 9 to 14. https://www.oig.dhs.gov/sites/default/files/assets/2026-10/OIG-26-38-Sep26.pdf

Address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again from the rows of the report in `sources/` and stops on any changed number. `python3 build/count.py --pdf FILE` compares those rows and the quoted passages with the official PDF (needs pdftotext). `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
