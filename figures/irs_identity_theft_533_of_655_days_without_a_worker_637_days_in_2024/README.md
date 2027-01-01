# IRS identity theft cases: 533 of 655 days with no worker assigned, 637 days on average in 2024

**In 114 identity theft cases that the IRS closed in fiscal 2023, the average case took 655 days, and for 533 of them no worker had been assigned. In fiscal 2024 the average for all such cases was 637 days. The goal of the IRS is 120. The average has come down since: 580 days in fiscal 2026 through June, and 201 days for the cases that the IRS now puts first.**

![114 closed IRS cases: 533 days with no worker assigned and 122 days after that, against a goal of 120 days](CARD.png)

| 114 cases closed in fiscal 2023 | Days on average |
|---|---|
| Waiting for a worker to be assigned | 533 |
| After a worker was assigned | 122 |
| From claim to closed case | 655 |
| Goal of the IRS | 120 |

The Treasury Inspector General for Tax Administration, the watchdog over the IRS, drew the 114 cases at random. Four of them were closed within 120 days. Three lay unassigned for more than two years and were then finished on the day they got a worker. Of the 82 cases that taxpayers had reported themselves, 54% were closed within 30 days once a worker had them.

## Every year
![Average days by fiscal year: 129 in 2020, 279, 399, 556, 676 in 2024, 630 in 2025, 600 in 2026 through April](CARD_2.png)

| Fiscal year | Days on average |
|---|---|
| 2020 | 129 |
| 2021 | 279 |
| 2022 | 399 |
| 2023 | 556 |
| 2024 | 676 |
| 2025 | 630 |
| 2026 (through April) | 600 |

These are the numbers of the National Taxpayer Advocate, an office inside the IRS that speaks for taxpayers. The 676 days leave out cases that also have a compliance issue, such as an open examination. For all cases it was 637 days in 2024.

## What it means in plain words
- **The case.** Somebody files a tax return with another person's name and number. When the real owner files, there are two returns. The IRS generally holds the refund until it has decided the case.
- **The clock** starts when the unit for identity theft gets the claim and stops when a worker corrects the account.
- **Most of the time was waiting,** not work.

## What the other side says
The chief of the IRS's Taxpayer Services Division answered the auditors on August 21, 2026:
- The IRS puts cases first that taxpayers reported themselves, and cases in which a refund or credit may be waiting. Their average fell to 201 days. The average for all cases in fiscal 2026 through June was 580.
- 256,988 tax-related cases were open on July 25, 2026, fewer than at the end of fiscal 2021.
- The unit lost about 300 employees in 2025, about 20 percent.
- "These results show progress, but processing times remain too long".

The pandemic also brought a flood of cases, and it didn't go back to where it was:

| Fiscal year | Received | Closed | Open at the end |
|---|---|---|---|
| 2020 | 87,734 | 44,710 | 54,690 |
| 2021 | 330,169 | 113,928 | 270,931 |
| 2022 | 231,272 | 156,425 | 345,778 |
| 2023 | 297,563 | 158,028 | 485,313 |
| 2024 | 289,627 | 301,332 | 473,608 |
| 2025 | 267,193 | 425,061 | 315,740 |

## What the IRS told people
- Its page for victims, reviewed on November 17, 2026: "on average it is taking us 550 days to resolve identity theft cases". The page asks people not to contact the IRS about their claim, because "this will cause delays", and points them to its page on processing times.
- Its manual for the workers who answer questions, October 1, 2026: 580 days on average.
- Its page on processing times, reviewed on December 31, 2026: the affidavits being worked on were those received in January 2026.

## What a reader can do
An identity protection PIN is, in the words of the IRS, "a six-digit number that prevents someone else from filing a tax return using your Social Security number (SSN) or individual taxpayer identification number (ITIN)". Anyone who has such a number and can verify their identity may enroll. The online system is offline for maintenance from November 16, 2026 until mid-January 2027. Without it there is Form 15227, below an income limit, or an appointment in person. https://www.irs.gov/identity-theft-fraud-scams/get-an-identity-protection-pin

## What speaks against a big reading
- **The 533 days are about cases closed in fiscal 2023.** They don't describe a case that starts today.
- **The cases that come first now take 201 days,** by the count of the IRS.
- **A case isn't always a theft.** Taxpayers reported 82 of the 114, the IRS flagged 32. Of the cases the IRS flags itself as duplicate returns, close to 70 percent turned out not to be identity theft.
- **Not every case holds up a refund.**
- **The sample is small:** 114 cases.

More in `LIMITS.md`.

## Sources
- Treasury Inspector General for Tax Administration, report 2026-100-050, September 21, 2026: https://www.tigta.gov/sites/default/files/100/2026100050fr.pdf
- National Taxpayer Advocate, 2024 Annual Report to Congress, Most Serious Problem #3: https://www.taxpayeradvocate.irs.gov/wp-content/uploads/2024/12/ARC24_MSP_03_Identity-Theft.pdf
- National Taxpayer Advocate, 2025 Annual Report to Congress, January 28, 2026: https://www.taxpayeradvocate.irs.gov/wp-content/uploads/2026/01/ARC_Publication-2104_2025_Web.pdf
- National Taxpayer Advocate, Fiscal Year 2027 Objectives Report to Congress, June 24, 2026: https://www.taxpayeradvocate.irs.gov/wp-content/uploads/2026/06/JRC27_FullReport.pdf
- Internal Revenue Service, its manual and three of its pages

The passages with their pages: `sources/passages.tsv`. Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` takes every number out of the passages again and stops on any changed digit. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
