# Washington lent to parents it rated at $0, and 39% of the 2007 group defaulted

**The federal aid formula expected $0 for college from some parents, and the federal government still lent to them. Of the $0 parents in the 2007 group, 39% had ever defaulted by year 14, by New America's reading of Education Department data. In the best-off group it was 6%. The Department says that the law would have to be changed before it may consider whether a parent can repay.**

![Share of the 2007 group of parents with federal college loans that had ever defaulted by year 14: rated at $0, 39%; above $0 with a Pell Grant, 21%; no Pell Grant, 13%, 9% and 6%](CARD.png)

| Parents with a Parent PLUS loan, group of 2007 | Year 1 | Year 5 | Year 10 | Year 14 |
|---|---|---|---|---|
| Rated at $0 | 2% | 24% | 36% | 39% |
| Above $0, poor enough for a Pell Grant | 1% | 10% | 19% | 21% |
| No Pell Grant, below the 50th percentile | 0% | 6% | 11% | 13% |
| No Pell Grant, 50th to 75th percentile | 0% | 3% | 7% | 9% |
| No Pell Grant, above the 75th percentile | 0% | 2% | 5% | 6% |
| No rating on file | 1% | 7% | 12% | 13% |

Every year: `tables/1_share_ever_defaulted_2007_group_by_year.tsv`.

## The other numbers
| Number | What it counts |
|---|---|
| 17% in 2018, 5% in 2000 | parents with a Parent PLUS loan who were rated at $0, survey estimates (Century Foundation) |
| 400,000 | parents refused at first since the change of late 2011, as of earlier in 2013 (Inside Higher Ed) |
| $155 million | Parent PLUS revenue lost by historically black colleges, school year 2012-13 (UNCF) |
| 1,123,617 of 2,424,603 | credit checks refused in 2012-13, graduate students included: 46.3% |
| 371,508 | of those refusals, the ones that would pass under the rule proposed in 2014: 33.1%. The final rule says "approximately 370,000" |
| $116.9 billion | owed on Parent PLUS loans on September 30, 2026, with interest: 6.7% of $1,747.8 billion on all five loan types |
| $20,000 and $65,000 | the limits for one child, for a year and in all, both parents together, since July 1, 2026 |

## What it means
Until 2024 the formula for federal student aid worked out what a family was expected to pay, and the result was called the expected family contribution. It is called the Student Aid Index now and can go down to -1,500 ([handbook for 2026-27, chapter 3](https://fsapartners.ed.gov/knowledge-center/fsa-handbook/2026-2027/application-and-verification-guide/ch3-student-aid-index-sai-and-pell-grant-eligibility)). For some families it was $0. A parent in such a family could still take a Parent PLUS loan, up to the full cost of college minus other aid, if the credit check for bad debts was passed.

- **1992.** The House committee's report says that "all parents regardless of income with no adverse credit history" will be able to borrow that much.
- **November 2011.** The Department had been passing applicants with debts in collection or charged off. It began to refuse them.
- **September 26, 2013.** Education Secretary Arne Duncan apologized to black college leaders for how the change was handled and for its impact.
- **2014.** The Department loosened the check. Commenters asked it to weigh the ability to repay, and one asked it to stop lending to parents below the poverty line. It answered that the law does not support that.
- **2025.** Congress set a limit, which began on July 1, 2026.
- **May 1, 2026.** Asked for limits based on parents' actual income, the Department answered that Congress "did not authorize" it to change how eligibility is decided.

![Two answers of the Education Department, August 2014 and May 2026, on considering whether a parent can repay](CARD_2.png)

## What the other side says
- **There is a check.** It covers bad debts: more than $2,085 that is 90 days late, in collection or charged off.
- **Colleges may refuse.** Under 34 CFR 685.301(a)(8) a college may refuse or reduce a loan case by case, with the reason in writing. It may have no pattern or practice of refusing because of income. Since July 1, 2026 it may also set a lower limit for a whole program.
- **The loan opens doors.** Colleges said in 2013 that refusals forced some students to leave. UNCF also asked for counseling, so that parents "borrow only what they need".
- **The change of 2011 was a correction.** The Department brought its practice in line with its own older rule. It was no test of income.
- **Commenters disagreed with the Department in 2014** and held that no change of the law was needed.
- **Johnny Taylor** said in the same answer of 2025 that the Thurgood Marshall College Fund had been "talking about this work a long time".

## What speaks against a big reading
- The 39% is one group, 2007, and it went through the Great Recession. New America writes that later groups follow a similar path, with too few years before the payment pause of 2020 to know.
- Parents as a whole default less than students. Of parents whose children started college in 2003-04, 7% had defaulted by 2015, against 21% of the students (Urban Institute).
- $0 ratings grew among everybody, from about 10% of dependent undergraduates in 1999-2000 (read off a chart) to 24.2% in 2015-16, partly because the formula's rules changed. $0 families are not more common among the parents who borrow than among all dependent students.
- A $0 rating is the result of a formula. It doesn't prove that a family has no money at all.

More in `LIMITS.md`.

## Sources
- **Default by group:** New America, November 17, 2026, figure 1: https://www.newamerica.org/insights/capped-but-not-fixed-new-data-reveal-the-ongoing-risks-of-parent-plus/
- **The $0 parents:** The Century Foundation, May 31, 2022: https://tcf.org/content/commentary/student-loan-cancellation-should-include-federal-parent-plus-loans-to-low-income-parents/
- **The rules:** Federal Register, 79 FR 46640, 79 FR 63317 and 91 FR 23768
- **The loans owed:** Federal Student Aid: https://studentaid.gov/sites/default/files/fsawg/datacenter/library/PortfoliobyLoanType.xls

Every address, day and checksum: `sources.tsv`. The passages word for word: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` counts again from `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow).
