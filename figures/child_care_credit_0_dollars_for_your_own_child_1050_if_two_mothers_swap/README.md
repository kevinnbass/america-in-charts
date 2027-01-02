# Keep your own child at home: no credit. Swap children with a neighbor and pay each other: up to $1,050 each

**The child care tax credit is for paying somebody to watch your child while you work, and that somebody can't be the child's own parent. Two mothers who each stay home with their own child can't claim it. If they watch each other's children for real pay, both may. At a family income of $100,000, the credit is worth up to $1,050 for one child in 2026.**

![Two married mothers next door, $100,000 a family: each keeps her own child, credit $0; they swap children and pay each other, up to $1,050 each in 2026. The tax office's rule: you can't make payments to the parent of your qualifying person if your qualifying person is your child and under age 13. Married mothers with a child under five, 2025: 39 percent want a full-time job, 55 percent have one](CARD.png)

| | Tax credit | Federal child care fund |
|---|---|---|
| Day care | yes | yes |
| Licensed family or in-home provider, a neighbor too | yes | yes |
| Grandparent of the child | yes, if not a dependent of the parents | yes |
| Aunt or uncle of the child | yes, if not a dependent of the parents | yes |
| **The child's own parent, at home** | **no** | **no** |

**The tax credit.** The care has to let the parents be "gainfully employed" ([26 U.S.C. 21](https://www.law.cornell.edu/uscode/text/26/21)). Work can be for others or in one's own business, in or out of the home ([IRS, Publication 503](https://www.irs.gov/publications/p503)). Parents can't count what they pay to a parent of that same child, if the child is under 13. The neighbor is the parent of another child. From 2026 on, the credit is 50 percent of the cost at the lowest incomes, 35 percent for married couples from about $43,000 to $150,000, and 20 percent at the highest, of up to $3,000 for one child and $6,000 for more. Every step: `tables/2_credit_for_one_child_2026.tsv`.

**The fund.** The Child Care and Development Fund sends the states more than $12 billion a year. Whom it may pay stands in [42 U.S.C. 9858n](https://www.law.cornell.edu/uscode/text/42/9858n): licensed providers, and grandparents, great-grandparents, aunts, uncles and siblings who live elsewhere. A child qualifies if the parents work or are in training ([45 CFR 98.20](https://www.law.cornell.edu/cfr/text/45/98.20)).

**The proposal.** On December 21, 2026, the Department of Health and Human Services proposed to let the fund pay a married parent who stays home while the other one works at least 35 hours a week ([Associated Press](https://www.pbs.org/newshour/health/trump-administration-wants-to-pay-some-parents-to-stay-at-home-with-their-children)).

## What mothers say
| | Percent |
|---|---:|
| Married mothers with a child under five: full-time work would be ideal, 2025 | 39 |
| the same: part-time work | 40 |
| the same: no work for pay | 20 |
| the same: work full time, 2025 | 55 |
| the same: worked full time, 2000 | 47 |
| All mothers with a child under 18: full-time work would be ideal, 2025 | 47 |
| the same: part-time work | 37 |
| Mothers with a child under 18 who'd rather be homemakers, 2019 | 50 |
| the same: rather have a job | 45 |

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the card (needs Pillow). Addresses and checksums: `sources.tsv`.

What speaks against a big reading: `LIMITS.md`.
