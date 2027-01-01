# Child support cost $6.6 billion to run in 2024, and visitation grants got $10 million

**In fiscal 2024 the American child support system cost about $6.6 billion to run. The federal grants that help parents see the children they live apart from got $10 million. In the same year Washington and the states kept about $808 million of the child support that was collected, to pay back cash welfare.**

![Two bars from zero on one scale: running the child support system $6.6 billion, visitation grants $10 million, fiscal 2024](CARD.png)

| Fiscal 2024 | Estimate |
|---|---|
| Running the child support system, all governments | $6.6 billion |
| of it federal money | $4.0 billion |
| of it state money | $2.6 billion |
| Federal access and visitation grants | $10 million |
| Child support kept by the federal government | $452 million |
| Child support kept by the states | $356 million |
| Child support kept, together (our sum) | $808 million |

For every $1 of the visitation grants, running the system cost $660. Against the federal share alone it is $400 (our divisions).

## What it means
**The money that is kept.** A family that gets cash welfare has to sign its right to child support over to the state. The state and Washington can keep what is collected until the welfare is paid back.

![Child support kept in fiscal 2024: $452 million by the federal government, $356 million by the states](CARD_2.png)

**The visits.** In 1996 Congress created grants "to support and facilitate noncustodial parents’ access to and visitation of their children", through mediation, counseling, parenting plans and supervised visits. The law sets $10,000,000 a year, and the Congressional Research Service still gave $10 million for each fiscal year in June 2026. The sum does not rise with prices.

**The rule of 2016.** The Department of Health and Human Services wrote on December 20, 2016 that the child support program's costs for parenting time "must continue to be minimal and incidental to IV-D child support order establishment activities and not have any impact on the Federal budget". (IV-D is the part of the law on child support.) It added that paying for new parenting time work is something "which Congress must authorize".

**Jail.** In January 2008 a family court in South Carolina sentenced a father to twelve months for contempt. He was $5,728.76 behind. Neither he nor the mother had a lawyer. The order had a printed line on whether he was able to pay, and the judge left it unmarked. On June 20, 2011 the Supreme Court ruled in *Turner v. Rogers* that his jailing violated the Constitution. He had finished the sentence in 2009. The Court also ruled that the Constitution does not automatically require a lawyer for a poor parent in such a hearing, even with up to a year in jail at stake.

**Prison.** The same rule of 2016 says that one-quarter of the states still treated time in prison as "voluntary unemployment", which in effect blocked a parent from having the payments reviewed. It cites studies in which parents left prison with an average of $15,000 to $30,000 or more in unpaid child support. The rule told the states to stop.

## Fathers and mothers
The laws say "parent". Mothers can owe child support, too, lose it to the government and go to jail over it. In 2022 about four in five of the 13.9 million parents who had the children while the other parent lived elsewhere were mothers (78.2 percent), says the Census Bureau, so most of those on the other side are fathers.

Mothers fare badly here as well: money that is kept doesn't reach the mother who raises the child, and many parents are owed support that never comes.

## What the other side says
- The money kept pays back welfare that the family received. Families that never had cash welfare get all of their child support, and they stand for 72 percent of the collections.
- The system brings in $4.24 of support for every dollar it costs. It also finds parents, establishes who the father is and sets the orders.
- Visits are decided by state family courts, which spend money of their own.
- A hearing without a lawyer on either side keeps the two parents equal, said the Supreme Court, and support is meant for a child who needs it.
- Three-quarters of the states had dropped the prison rule by the time Washington told the rest to.

## What speaks against a big reading
- The $10 million is one grant program, not all that is spent on fathers. A separate federal law set aside $75 million a year (its text names 2017 and 2018) for "activities promoting responsible fatherhood", such as job help, parenting classes and mediation.
- The $6.6 billion is federal and state money together, and an estimate.
- The South Carolina case is one case. The father had been held in contempt before and told the judge that he had used drugs. More in `LIMITS.md`.

## Sources
- **The money:** Congressional Research Service, "PRWORA at 30: Child Support Enforcement", R49014, June 30, 2026: https://www.everycrsreport.com/reports/R49014.html
- **The visitation grants:** 42 U.S.C. 669b: https://www.law.cornell.edu/uscode/text/42/669b
- **What governments may keep:** 42 U.S.C. 657: https://www.law.cornell.edu/uscode/text/42/657
- **The rule of 2016:** 81 Fed. Reg. 93492, pp. 93526-93527 (prison) and 93529 (parenting time): https://www.govinfo.gov/content/pkg/FR-2016-12-20/html/2016-29598.htm
- **The case:** Turner v. Rogers, No. 10-10, June 20, 2011: https://www.law.cornell.edu/supct/html/10-10.ZO.html
- **The fatherhood grants:** 42 U.S.C. 603(a)(2): https://www.law.cornell.edu/uscode/text/42/603
- **Who has the children:** Census Bureau, P60-285, August 2025: https://www2.census.gov/library/publications/2025/demo/p60-285.pdf

The passages, word for word: `sources/passages.tsv`. Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` takes every number out of the passages again and stops on any changed digit in the tables or in the table above. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow).
