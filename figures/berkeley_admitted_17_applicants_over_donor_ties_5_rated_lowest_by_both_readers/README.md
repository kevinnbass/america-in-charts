# Berkeley let in 17 low-rated applicants sent by its fundraising office

**For the school years 2016-17 through 2018-19, California's state auditor attributed 17 admissions at the University of California, Berkeley, to ties to donors or potential donors. Five of the 17 had the lowest possible rating from both people who read their applications.**

![The auditor's sentences on the 17 applicants and on the five with the lowest rating from both readers, key words in yellow](CARD.png)

The 17 are part of 42 improper admissions outside of sports that the auditor counted at Berkeley in those years.

| **Why admitted, by the auditor's finding** | **Applicants** | **Page** |
|---|---|---|
| ties to donors or potential donors, referred by the fundraising office | 17 | 23 |
| ties to staff or to acquaintances of staff | 11 | 24 |
| from the waitlist, ties to donors, staff or influential people | 14 | 24 |
| all | 42 | 22 |

| **Group** | **Applicants** | **With the lowest rating** | **Page** |
|---|---|---|---|
| referred by the fundraising office, lowest from both readers | 17 | 5 | 24 |
| all outside sports, "lowest possible application ratings" | 42 | 13 | 25 |

## What it means
Berkeley's readers give a freshman application one of three ratings: Strongly Recommend, Recommend, Do Not Recommend. Admissions staff then decide (page 6). The auditor wrote that the 17 "were unlikely to be admitted to UC Berkeley without the referral they received" from the development office, which raises the university's money (pages 23 and 24).

In one of the years, that office marked some applicants as "priority". The auditor: "UC Berkeley admitted every applicant that the development office indicated was a priority." None had ratings that would have made them competitive on their own merit (page 26).

The auditor also wrote that the 42 "took spots that would otherwise have belonged to applicants who had received higher ratings" (page 23).

## Three applications
![Figure 5 of the report: a staff member's child and a donor's child, each rated Do Not Recommend twice, were admitted; a low-income student rated Recommend twice was denied](CARD_2.png)

| **Applicant** | **Who** | **Reader 1** | **Reader 2** | **Decision** |
|---|---|---|---|---|
| 1 | child of a Berkeley staff member | Do Not Recommend | Do Not Recommend | admitted |
| 2 | child of a donor | Do Not Recommend | Do Not Recommend | admitted |
| 3 | low income, disadvantaged high school, top 9 percent of the class | Recommend | Recommend | denied |

These are three examples. Nothing in the figure shows that Applicant 2 took the place of Applicant 3.

## The whole audit
| **Campus** | **As athletes, 2013-14 to 2018-19** | **Outside sports, 2016-17 to 2018-19** | **All** |
|---|---|---|---|
| Berkeley | 13 | 42 | 55 |
| Los Angeles | 4 | none reported | 4 |
| San Diego | 1 | none reported | 1 |
| Santa Barbara | 4 | not part of the audit | 4 |
| all four | 22 | 42 | 64 |

## What the other side says
- The university's president answered on August 27, 2020: "We hold ourselves to the highest standards and will take prompt action to address issues raised in the State Auditor's draft report." He wrote that many of the recommendations were like those of the university's own audits and largely carried out (page 73). The auditor replied that the university's audit had not detected how the development office influenced admissions at Berkeley (page 75).
- Berkeley's own policy already ruled out preference for relatives of donors, alumni or employees (page 23). The admissions director who came later called the preferential treatment unacceptable (page 28).
- Berkeley has since banned talks between fundraisers and admissions about applicants. The auditor called that ban "absolute and not restricted to a particular period of time", and in the spring of 2021 Berkeley was the only one of nine campuses that met the whole recommendation.
- The university didn't take up the separate oversight of Berkeley. It answered that its people are best used to oversee admissions for all campuses together.

| **Recommendation** | **What the auditor asked** | **Newest status** | **Newest answer of the university** |
|---|---|---|---|
| 1 | Ban talks between fundraisers and admissions about applicants, ties to staff as a reason, and one person deciding alone, at every campus | Fully Implemented | September 2023 |
| 4 | The university's head office should oversee Berkeley's admissions for at least three years | Will Not Implement | September 2021 |
| 10 | Regular audits of admissions at every campus by the head office's own auditors | Partially Implemented | September 2023 |

## What speaks against a big reading
- A tie to a donor or potential donor isn't proof of a payment, a promise or a crime. The report doesn't say that each of the 17 families gave money.
- 17 and 42 are cases the auditor identified, not a share of all admissions and not a random sample.
- A low rating doesn't bar admission. Readers advise, and the second reader could see the first rating (page 46).
- The admissions are from 2016-17 to 2018-19. They say nothing about today.

More in `LIMITS.md`.

## Sources
- **The audit:** California State Auditor, "The University of California: Qualified Students Face an Inconsistent and Unfair Admissions System That Has Been Improperly Influenced by Relationships and Monetary Donations", Report 2019-113, September 22, 2020: https://www.auditor.ca.gov/pdfs/reports/2019-113.pdf
- **Figure 5 in words:** https://information.auditor.ca.gov/reports/2019-113/longdesc.html
- **What happened after:** https://information.auditor.ca.gov/reports/responses/2019-113/1 , https://information.auditor.ca.gov/reports/responses/2019-113/4 , https://information.auditor.ca.gov/reports/responses/2019-113/10

Every address, day and checksum: `sources.tsv`. The sentences behind every number, word for word with the page: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` takes the numbers out of the auditor's sentences again and stops on any changed number. With the report at hand, `python3 build/count.py --pdf 2019-113.pdf` compares every passage with it, word for word (needs pdftotext). `python3 build/draw.py` draws the cards (needs Pillow). By hand: pages 22 to 26 of the report.
