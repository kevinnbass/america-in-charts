# The IRS refuses a refund: two years to sue, and an appeal took 337 days

**When the IRS refuses a refund claim, the taxpayer has two years from the mailing of the letter to be paid or to sue. An appeal inside the IRS doesn't stop that clock. Once the two years are over without a lawsuit or a signed extension, the law bars the refund, even if the IRS's own appeals office has already decided for the taxpayer. In fiscal year 2025 an appeal took 337 days on average, in all kinds of cases and not refunds alone.**

![Two passages from the IRS: an appeal does not extend the two-year period, and after it the refund is lost even with a favorable decision. Below, a bar with 337 of 730 days filled](CARD.png)

| What | Number | Period |
|---|---|---|
| Time to sue or be paid, from the mailing of the letter | **2 years** | in the law |
| Average time from the request for an appeal to the decision, all kinds of cases outside court | **337 days** | October 2024 to August 2025 |
| The same as a share of two years (337 / 730) | 46.2% | |
| Letters refusing all or part of a refund claim | about 637,000 | fiscal year 2025 |
| Letters in a random sample that lacked the right to appeal, the right to sue or the form for more time | **30 of 100** | October 2024 to July 2025 |
| Protests over one pandemic business credit rejected because the two years were over | 316 | IRS answer of December 1, 2025 |
| Visits by auditors to IRS offices | 91 visits, 82 offices | February 5 to May 1, 2025 |
| Visits without full assistance | 30 | the same |
| Visits with full assistance | 61 | the same |
| Of these, visits with a wrong answer | **28** (46%) | the same |

## What it means in plain words
A refund claim is turned down in whole or in part, and the letter arrives. The taxpayer can write back, ask for an appeal and wait. The appeal and the two years run side by side. If the appeal is still open when the two years end, and there is no lawsuit and no signed extension, the refund can't be paid anymore, right or wrong.

The law says it in two places. Section 6532(a)(4) of the tax code: a second look by the IRS "shall not operate to extend the period within which suit may be begun." Section 6514(a)(2): a refund paid after that period counts as erroneous, unless a lawsuit was begun in time.

![100 squares, one for each letter in the sample, 30 of them dark](CARD_2.png)

## What the IRS says to do
1. **The date.** The two years generally run from the date of the letter.
2. **Form 907.** It extends the two years. "This agreement will not be effective until an authorized IRS employee signs this form on behalf of the Commissioner of Internal Revenue."
3. **The court.** "To protect your interests, you may need to bring suit before this agreement is signed." That means a U.S. district court or the U.S. Court of Federal Claims.

For one pandemic business credit, the Employee Retention Credit, the form can be sent through the IRS Document Upload Tool when six months or less are left. This page is not tax advice.

## What the other side says
- The IRS says that its letters already explain the two years, the appeal and Form 907. Its answer to the wish for a warning six months ahead: "Taxpayers may independently monitor this statutory deadline or consult with authorized representatives."
- On April 27, 2026, it announced reminders and an easier extension for the Employee Retention Credit. The Taxpayer Advocate calls that a positive step and says that the new procedures are "only for ERC cases".
- The IRS also promised a web page on Form 907 by September 30, 2026, and said that it would consider adding to its letters where the form goes.
- On the wrong answers at its offices: since December 2025 its scheduling software reminds employees to use the required question tool.

## What speaks against a big reading
- **337 days is not a number for refunds alone.** It covers all appeals outside court that were decided in eleven months.
- **An average appeal fits into two years.** The danger lies in long cases, late requests and the time before a case reaches the appeals office.
- **Nobody is counted here who lost a valid refund.** The 637,000 letters and the 316 rejected protests don't say whose claim was right.
- **The 100 letters were an informal review,** and one missing item was enough to be among the 30.
- **The 61 visits are not a national error rate.** The auditors chose offices near them, and none of their three questions was about this deadline.

More in `LIMITS.md`.

## Sources
- National Taxpayer Advocate, Fiscal Year 2027 Objectives Report to Congress, June 24, 2026, pp. 40-42: https://www.taxpayeradvocate.irs.gov/wp-content/uploads/2026/06/JRC27_FullReport.pdf
- National Taxpayer Advocate, 2025 Annual Report to Congress, January 28, 2026, pp. 13-16: https://www.taxpayeradvocate.irs.gov/wp-content/uploads/2026/01/ARC_Publication-2104_2025_Web.pdf
- Taxpayer Advocate Service, recommendations and IRS answers, 2025 MSP #01: https://www.taxpayeradvocate.irs.gov/news/directory-entry/2025-msp-01-amended-returns/
- National Taxpayer Advocate Blog, last updated May 1, 2026: https://www.taxpayeradvocate.irs.gov/news/nta-blog/protect-your-employee-retention-credit-claim/2026/04/
- IRS, Understanding Letter 105-C, July 21, 2026: https://www.irs.gov/coronavirus/understanding-letter-105-c-disallowance-of-the-employee-retention-credit
- IRS, Form 907, July 2026: https://www.irs.gov/pub/irs-pdf/f907.pdf
- 26 U.S. Code 6532 and 6514: https://www.law.cornell.edu/uscode/text/26/6532 and https://www.law.cornell.edu/uscode/text/26/6514
- Treasury Inspector General for Tax Administration, report 2026-108-034, June 29, 2026, pp. 3-6: https://www.tigta.gov/sites/default/files/reports/2026-06/2026108034fr.pdf

Addresses, days and checksums: `sources.tsv`. The exact words: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` takes every number out of the quoted passages again and stops on any change. With `form=FILE` or another key of `sources.tsv` it also compares the passages with a text that you saved yourself. `python3 build/draw.py` draws the cards (needs Pillow). By hand: 337 / 730 = 46.2%, and 28 / 61 = 46%.
