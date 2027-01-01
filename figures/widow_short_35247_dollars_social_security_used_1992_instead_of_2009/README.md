# A widow was short $35,247 because Social Security used 1992 instead of 2009

**A Social Security employee put the wrong year into a widow's benefit in December 2016. By January 2025 she had been underpaid $35,247, the agency's inspector general found. Auditors had warned about this kind of mistake in April 2016, and in January 2026 there was still no alert for it.**

![Social Security used the wrong year, and a widow paid for it: $35,247, with the auditors' passage and the two years marked yellow](CARD.png)

![Warned in 2016, Social Security still had no alert in 2026: two passages of the auditors](CARD_2.png)

That widows and children "paid for it" is our opinion. Below is the record behind it. All of it comes from six reports of Social Security's own Office of the Inspector General, except the rule on appeals.

## The cases

| Case | What | Number | Report, page |
|---|---|---|---|
| The widow | Year the employee used: when her husband died | 1992 | 032409, 3 |
| | Year that was right: when she first qualified | 2009 | 032409, 3 |
| | First monthly benefit paid | $1,856 | 032409, 3 |
| | First monthly benefit due | $2,170 | 032409, 3 |
| | Too low at the start by (our subtraction) | $314 | 032409, 3 |
| | Underpaid, December 2016 through January 2025 | $35,247 | 032409, 3 |
| The warning of 2016 | Widows and widowers underpaid, estimate | 25,309 | 032409, 1 |
| | Underpaid, estimate | $224 million | 032409, 1 |
| The Medicare penalty | Age of the woman | 74 | 072402, 4 |
| | Late penalty charged by mistake, percent | 80 | 072402, 4 |
| | Monthly premium in her letter | $314.50 | 072402, 4 |
| | Penalties she paid by July 2025 that weren't due, about | $2,600 | 072402, 4 |
| The child | Back pay missed after the father's death | $3,078 | 052406, 4 |
| The request nobody recorded | Debt set in June 2022, taken in August and September | $2,034 | 072301, 5 |
| The closed file | SSI money owed, not paid as of December 2025 | $1,549 | 062407, 4 |
| The mistake that was undone | Disability benefits held back in 2023, paid that July | $61,000 | 072301, 4 |
| The wrong person | Debts without evidence of a letter to the person who owed, of 126 | 8 | 152407, 6 |

In one of those 8 the letter went to somebody else, and Social Security took the money out of the wrong person's benefits (152407, page 7).

## How often

Each line is its own random sample. They can't be added up.

| Sample | Drawn | Wrong or unpaid | Share | Meaning |
|---|---|---|---|---|
| Widows and widowers without the special calculation | 70 | 11 | 15.7% | underpaid |
| Medicare Part B late penalties, 2023 and 2024 | 200 | 23 | 11.5% | wrong, both directions |
| Back pay of child beneficiaries | 150 | 46 | 30.7% | wrong, both directions |
| Social Security debts over $1,000, 2022 and 2023 | 200 | 37 | 18.5% | handled wrongly or too late, both directions |
| Open SSI sums of living people, September 2024 | 80 | 43 | 53.8% | should have been paid |
| Open SSI sums of people who had died, September 2024 | 80 | 26 | 32.5% | should have been paid to them (24) or their survivors (2) |

## What it means in plain words
When a husband or wife dies before 62, there is a special way to work out the widow's or widower's benefit, and the year that goes into it matters. Here one wrong year made every later check too small. In the other cases somebody had dates, proof or a request on file, and it was not entered, or not acted on.

**What you can ask for in writing**, as far as these reports carry it:
- **Widow's or widower's benefit**, if the husband or wife died before 62: which year was used?
- **Medicare Part B late penalty:** which months of job coverage were counted? A cut can be asked for "at any time" with evidence of qualifying coverage (072402, page 8).
- **A debt to Social Security:** a waiver, which means that the debt is forgiven, can be asked for "at any time", and Social Security "will stop recovery until it makes a determination" (072301, page 1). On what day was the request recorded?
- **Old SSI files:** is there an unpaid amount on a closed one?
- **An appeal is another thing than a question.** Who thinks that a decision is wrong generally has 60 days after getting the notice to ask for a reconsideration in writing, and can ask for more time for a good reason: [20 CFR 404.909](https://www.law.cornell.edu/cfr/text/20/404.909), for SSI [20 CFR 416.1409](https://www.law.cornell.edu/cfr/text/20/416.1409), both read on January 1, 2027.

This is not legal advice.

## What the other side says
Social Security agreed to the recommendations in all six reports. On the Medicare letters, its experts said that employees explain the penalty in person or by telephone, and that people who apply online can click a link (072402, page 10). On SSI, its experts said that limited system notices make unpaid sums hard to track (062407, page 4).

## What speaks against a big reading
- Most cases in four of the six samples were right. In the Medicare sample it was 177 of 200.
- Mistakes went both ways. In the Medicare sample about $19,000 was charged too much and $5,000 too little. Of seven debts worked out wrongly, six were set too low, by over $49,000, and one too high, by about $160.
- The cases are examples that the auditors chose to print. They don't say how large a usual mistake is.
- The reports don't compare how fast Social Security collects with how fast it pays.

[All of it, point by point](LIMITS.md) · [The cards in words](ALT.txt)

## Sources
Social Security Administration, Office of the Inspector General:
- [032409](https://oig.ssa.gov/~assets/uploads/032409.pdf), Widow(er) Beneficiaries Potentially Eligible for Higher Monthly Benefit Amounts, March 31, 2026, corrected December 21, 2026
- [072402](https://oig.ssa.gov/~assets/uploads/072402.pdf), Medicare Part B Premium Penalties, March 31, 2026
- [052406](https://oig.ssa.gov/~assets/uploads/052406.pdf), Retroactive Benefits Paid to Child Beneficiaries, June 24, 2026
- [072301](https://oig.ssa.gov/~assets/uploads/072301.pdf), Processing Old-Age, Survivors, and Disability Insurance Overpayments, September 30, 2025
- [062407](https://oig.ssa.gov/~assets/uploads/062407.pdf), Supplemental Security Income Underpayments, August 28, 2026
- [152407](https://oig.ssa.gov/~assets/uploads/152407.pdf), Old-Age, Survivors, and Disability Insurance Overpayment Notices, September 1, 2026

## How to check
`python3 build/count.py --check` takes every number out of the passages in `sources/passages.tsv` again and fails on one changed digit. With the six reports saved under the names in `sources.tsv`, `python3 build/count.py --check --papers FOLDER` also finds each passage on its page. `python3 build/draw.py` draws the cards.
