# Pfizer, 2019: more than $20 billion of drugs sold in the United States, and a U.S. taxable loss of $1.29 billion

**In 2019 Pfizer sold more than $20 billion of prescription drugs in the United States. Its federal tax return for that year showed a loss of $1.29 billion in the United States, leaving out the income of the foreign companies that it controls. For those the return held $21.28 billion. The figures are in a March 2025 report by the Democratic staff of the Senate Finance Committee, and the tax figures came from Pfizer. The report calls this tax avoidance. It names no broken law.**

![Pfizer, tax year 2019: more than $20 billion of drugs sold in the United States, a U.S. taxable loss of $1.29 billion, $21.28 billion of income of its foreign companies](CARD.png)

| Pfizer, tax year 2019 | Billions of dollars |
|---|---|
| Prescription drugs sold in the United States | more than 20 |
| U.S. taxable income, leaving out the foreign companies it controls | -1.29 |
| Foreign companies: income under the tax called GILTI | 16.94 |
| Foreign companies: Subpart F income | 1.12 |
| Foreign companies: Section 78 gross-up, a tax adjustment | 2.65 |
| Foreign companies: income exempt from tax | 0.57 |
| Foreign companies, the four together | 21.28 |

| Tax year | U.S. taxable income, leaving out the foreign companies, billions of dollars |
|---|---|
| 2018 | -7.97 |
| 2019 | -1.29 |
| 2020 | -0.62 |

The same numbers with their places in the papers: `tables/`.

## What it means in plain words
- **Sales aren't profit.** The $20 billion is what the drugs brought in, before any cost. Taxable income is what is left after the deductions that the tax law allows.
- **The loss is one part of the return.** The return also counted most of the foreign companies' income, under its own rules. So the loss doesn't mean that the whole return was a loss.
- **Two rates.** Under the tax law of 2017, profit at home was taxed at 21 percent. GILTI, short for global intangible low-taxed income, was taxed at 10.5 percent, before credits for foreign taxes. It made up 80 percent of the $21.28 billion.

## The address of a patent
![Merck and AbbVie in their letters to the Senate: the patents for Keytruda and Humira were owned outside the United States](CARD_2.png)

The report on Pfizer doesn't say where Pfizer's patents were. Two other drug companies wrote to the Senate Finance Committee about theirs:
- **Merck**, on its cancer drug Keytruda: it was discovered outside the United States, and its patents have always been owned outside the United States. So the operating profit from those rights is taxed outside the United States.
- **AbbVie**, on its arthritis drug Humira: a company with its legal domicile in Bermuda held the patents and all other rights for sales in the United States. It "did not have a requirement for employees in Bermuda" from 2018 to 2021. It worked through a branch in Puerto Rico, which makes the drug. Companies in Puerto Rico are treated as foreign for this tax.

| AbbVie, tax year | Taxable income, billions | Leaving out the foreign companies, billions |
|---|---|---|
| 2018 | 25.5 | 1.1 |
| 2019 | 6.6 | -1.1 |
| 2020 | 9.5 | 0.1 |
| 2021 (estimate) | 12.7 | 1.6 |

## What the other side says
- **Pfizer** told the committee that its agreements with Singapore "contain certain nondisclosure agreements that prevent Pfizer from disclosing specific information about such agreement". Its annual report does name its tax incentives: in Singapore through 2048, in Puerto Rico through 2053.
- **AbbVie** wrote that its Puerto Rico income "has been subject to U.S. tax on a current basis" under the GILTI rules.
- **Merck** wrote that Keytruda was discovered outside the United States.

## What speaks against a big reading
- **Pfizer did pay tax.** In April 2019 it paid $750 million, the first installment of the tax on its older foreign earnings. That isn't all the tax it paid that year. In 2025 it paid $2.729 billion in U.S. federal income tax, net of refunds.
- **The accounts tell another story than the tax return.** In its accounts for 2019, Pfizer had $7.931 billion of income before taxes in the United States and $9.751 billion abroad. It says that the U.S. income, after a loss in 2018, was mainly related to a joint venture with GSK. Accounts and tax returns follow different rules.
- **The four foreign parts aren't a plain profit.** One is a tax adjustment of $2.65 billion, one is exempt income of $0.57 billion.
- **The report doesn't trace one pill.** It doesn't show how much of the foreign income came from drugs sold in the United States.
- **It is a report of one party's staff.** The full tax return and Pfizer's full letter aren't attached to it.
- **It is older than the law of 2017.** In its accounts for 2017 Pfizer had a loss before taxes of $6.879 billion in the United States and $19.184 billion of income abroad.
- **The law has changed.** The rate for this foreign income went up for tax years that begin after December 31, 2025, because a deduction was cut from 50 to 40 percent.

More in `LIMITS.md`.

## Sources
- Senate Finance Committee, Democratic staff, Pfizer's Colossal Tax Avoidance, March 27, 2025: https://www.finance.senate.gov/download/wyden-pfizer-investigation-report-final-march-2025pdf
- Senate Finance Committee, Interim Report: Big Pharma Tax Avoidance, July 7, 2022: https://www.finance.senate.gov/imo/media/doc/Pharma%20Tax%20Report.pdf
- Pfizer, Form 10-K for 2019, February 27, 2020, and for 2025, February 26, 2026, Tax Matters
- United States Code, title 26, section 250: https://www.law.cornell.edu/uscode/text/26/250

Addresses, days and checksums: `sources.tsv`. The passages used, word for word: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` takes every number out of the passages in `sources/` again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
