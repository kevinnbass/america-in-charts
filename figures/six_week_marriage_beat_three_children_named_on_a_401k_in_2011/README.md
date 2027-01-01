# A six-week marriage beat three children named on a 401(k)

**A father named his three children on his 401(k) form, married again and died about six weeks later. In 2011 a federal court in Louisiana ruled for the new wife, because she had never signed a waiver, and an appeals court affirmed it. Under federal law a 401(k) generally goes to the surviving spouse, unless the spouse consented in writing before a notary or a plan representative.**

![The plan's rule as the court quoted it: the participant's spouse will be the Beneficiary, unless an election is made to waive the spouse. Beside it: about 6 weeks of marriage](CARD.png)

| Case | Who was named | The last marriage lasted | What the children's side had | Who won | Decided |
|---|---|---|---|---|---|
| Louisiana, a 401(k) | three children | approximately six weeks | the form | the new wife | 2011 |
| New York, a company profit-sharing plan | a son | nine months | the form, the will and a prenup | the widow | 1992 |

## What it means
A will says who gets what you leave behind. A workplace retirement account generally follows the plan and the federal law on such plans instead, and that law puts the spouse first.

- **The Louisiana ruling.** The father's wife died, and he changed the form to name his three children. He then remarried and "passed away approximately six weeks later". The plan's own rule said: "the participant's spouse will be the Beneficiary of the Participant's entire Vested Interest in the Plan unless an election is made to waive the spouse as a beneficiary." There was no waiver. The plan refused the children, and the court agreed with the plan.
- **The consent.** It has to be in writing, name who gets the money instead (or allow later changes), and the law adds: "the spouse's consent acknowledges the effect of such election and is witnessed by a plan representative or a notary public".
- **A prenup.** The Treasury's rule says that an agreement entered into before the marriage doesn't satisfy the consent requirements.
- **What a reader can look up:** the beneficiary form in the plan's file, and what the plan's summary says about a spouse and about one year of marriage.

This is general information on a law and two rulings, not advice for one person's case.

## And after a divorce?
The Supreme Court decided a case like that in 2009 (555 U.S. 285). A man had named his wife on the form of his employer's savings plan. They divorced, and the divorce decree took away her claim to his retirement plans. He didn't change that form. When he died, the plan paid her some $400,000. The Court held that the plan was right to follow its own documents. It left open whether the estate could have sued her for the money afterward.

## How much money is in such accounts
![Retirement accounts were 40% of all financial assets of American families in 2025, the largest of ten kinds](CARD_2.png)

| Kind of financial asset, 2025 | Share of all financial assets |
|---|---|
| Retirement accounts | 39.5% |
| Pooled investment funds (excluding money market funds) | 20.3% |
| Stocks | 15.8% |
| Transaction accounts | 9.9% |
| Other managed assets | 8.0% |
| Certificates of deposit | 1.9% |
| Bonds | 1.7% |
| Cash value life insurance | 1.5% |
| Other | 1.1% |
| Savings bonds | 0.2% |

| 2025 | Families that have them | Median, families that have them | Mean, families that have them |
|---|---|---|---|
| Any financial asset | 98.9% | $44,200 | $637,600 |
| Transaction accounts | 98.7% | $8,200 | $62,900 |
| Retirement accounts | 54.9% | $106,000 | $451,100 |

Retirement accounts here include IRAs, which the spouse rule doesn't cover. Transaction accounts are checking, savings and money market accounts and prepaid cards. On the card, "Trusts, annuities" stands for the survey's "Other managed assets".

## What the other side says
The law protects widows and widowers. Congress changed it in 1984 so that a husband or wife who stayed home wouldn't be left without the retirement money. That is a real purpose, and in a long marriage many people would call the result fair. The law also lets a plan leave out a spouse "unless the participant and such spouse had been married throughout the 1-year period" before the death or the start of the payments. But it doesn't require that. The Louisiana plan had no such clause, and the court wrote: "ERISA specifically contemplates that some plans may vest rights in spouses of participants immediately upon marriage."

## What speaks against a big reading
- These are two cases, not a count. Nothing here says how often children lose an account this way.
- IRAs aren't under this law. Neither are government plans, nor church plans unless they chose to be.
- A plan may ask for one year of marriage, and then a six-week marriage wouldn't be enough.
- Pensions, and accounts paid as an annuity, work differently: the spouse's part can be half instead of all.
- With no spouse and nobody named, a plan may pay the estate, and there the will can matter.
- In the New York case the prenup also named no beneficiary and didn't acknowledge what was given up. The court wrote: "We reserve judgment on whether the antenuptial agreement might have operated as an effective waiver if its only deficiency were that it had been entered into before marriage."

More in `LIMITS.md`.

## Sources
- **The Louisiana ruling:** U.S. District Court, Middle District of Louisiana, No. 09-267, April 26, 2011: https://www.govinfo.gov/content/pkg/USCOURTS-lamd-3_09-cv-00267/pdf/USCOURTS-lamd-3_09-cv-00267-1.pdf
- **The appeal:** Fifth Circuit, No. 11-30492, December 8, 2011, unpublished: https://www.ca5.uscourts.gov/opinions/unpub/11/11-30492.0.wpd.pdf
- **The New York case:** Second Circuit, 982 F.2d 778, December 28, 1992: https://www.courtlistener.com/c/F.2d/982/778/
- **The law:** 29 U.S.C. 1055, 2024 edition: https://www.govinfo.gov/content/pkg/USCODE-2024-title29/html/USCODE-2024-title29-chap18-subchapI-subtitleB-part2-sec1055.htm
- **The Treasury's rule:** 26 CFR 1.401(a)-20, questions 28 and 33: https://www.law.cornell.edu/cfr/text/26/1.401(a)-20
- **The same in the tax office's words:** IRS Publication 560 for 2025, "Survivor benefits": https://www.irs.gov/publications/p560
- **The divorce case:** U.S. Supreme Court, 555 U.S. 285 (2009): https://tile.loc.gov/storage-services/service/ll/usrep/usrep555/usrep555285/usrep555285.pdf
- **The money:** Federal Reserve Board, Changes in U.S. Family Finances from 2022 to 2025, October 2026, table 3, p. 15: https://www.federalreserve.gov/publications/files/scf26.pdf

Every address, day and checksum: `sources.tsv`. The passages used, word for word: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` builds the tables again from `sources/`, compares them with `tables/` and with this page, and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: the facts of the Louisiana case are on pages 1 to 3 of the ruling, the plan's rule on pages 3 and 7, the result on page 9.
