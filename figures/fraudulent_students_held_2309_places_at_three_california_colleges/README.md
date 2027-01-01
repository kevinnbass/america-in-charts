# Students marked as fraudulent held 2,309 class places at three California colleges while others waited

**In the school year 2024-25, students whom three California community colleges had marked as suspected or confirmed fraud held a place in a class 2,309 times while another student was on that class's waitlist. The year before it was 581. The California State Auditor published the counts of each college on December 17, 2026; the three are added up here.**

![Places held by students marked as fraudulent while another student was on the waitlist, three California community colleges: 44 in 2019-20 (part of the year), 147, 225, 499, 581, 2,309 in 2024-25, 688 in 2025-26 (part of the year)](CARD.png)

| School year | Small college | Medium college | Large college | All three |
|---|---|---|---|---|
| 2019-20 | 0 | 39 | 5 | 44 |
| 2020-21 | 5 | 129 | 13 | 147 |
| 2021-22 | 1 | 194 | 30 | 225 |
| 2022-23 | 11 | 467 | 21 | 499 |
| 2023-24 | 8 | 482 | 91 | 581 |
| 2024-25 | 129 | 1,792 | 388 | 2,309 |
| 2025-26 | 41 | 499 | 148 | 688 |

The first and the last row are parts of a year: 2019-20 is without summer and fall 2019, and 2025-26 has summer and fall 2025 only. The report doesn't name the three colleges, so that fraudsters can't use its findings.

## What it means in plain words
- **One place** is one registration for one class. A student with four classes can be in the count four times.
- **Held** means: still registered on the census day, which falls near the end of the first fifth of a course.
- **Marked as fraudulent** means that the college suspected or had confirmed fraud. The mark could come after the class had begun. It is no verdict of a court.
- **While another student was on its waitlist** means that at least one student without such a mark was still waiting for that class. Several places can go with one waiting student.
- **Displaced** is the Auditor's own word: "The enrollment of students identified as fraudulent displaced legitimate students from classes at all three of the colleges we reviewed" (page 25).

Two of the three colleges canceled a class because of fraud. At one of them too few students were left after the fraudulent ones had been removed, and the college said that it would pay the part-time teacher for the first day only (page 27).

## Why anybody does this
The report says that most of these people want student aid. Community colleges must admit any Californian with a high school diploma or the equivalent. Tuition is low, and a state grant can waive it, so more of a federal Pell Grant is paid out to the student. In the report's made-up example a grant of $3,697 leaves $3,667 after the college's charges (pages 5 to 9).

## The money at the three colleges
Aid paid to students marked as fraudulent:

| School year | Small college | Medium college and its district | Large college | All three |
|---|---|---|---|---|
| 2019-20 | $3,096 | $3,092 | $2,999 | $9,187 |
| 2020-21 | $3,173 | $15,380 | $6,404 | $24,957 |
| 2021-22 | $2,000 | $55,109 | $19,466 | $76,575 |
| 2022-23 | $29,469 | $32,863 | $30,724 | $93,056 |
| 2023-24 | $57,414 | $113,165 | $50,663 | $221,242 |
| 2024-25 | $401,103 | $133,415 | $93,790 | $628,308 |
| 2025-26 | $59,088 | $97,044 | $14,377 | $170,509 |

That is $1,223,834 of $721,546,704, or 0.17% of all aid at the three. It covers all students with a fraud mark who were paid, not only those in the waitlist count.

## Statewide
![Fraud losses reported by all California community colleges: $0.4 million in 2021-22, $3.7 million, $7.1 million, $16.4 million in 2024-25, $5.7 million in 2025-26](CARD_2.png)

| School year | Losses reported by the colleges |
|---|---|
| 2021-22 | $372,000 |
| 2022-23 | $3,671,000 |
| 2023-24 | $7,132,000 |
| 2024-25 | $16,407,000 |
| 2025-26 | $5,668,000 |

Together $33,250,000. The Auditor says that this may be too low. It is a count of its own and can't be added to the aid at the three colleges.

## What the other side says
- **The Chancellor's Office**, which leads the colleges statewide, wrote on November 10, 2026 that its system's efforts "have likely prevented the potential loss of hundreds of millions of dollars" in aid, and that it will work to carry out the recommendations (page 49). The Auditor answered that the report nowhere concludes that (page 51).
- **The small college** is "fully committed" to written procedures by June 30, 2027. **The medium college** is "in general agreement" with the findings. **The large college** says that the recommendations "align with the redesign work this college has conducted to date" (pages 53 to 57).
- **Since October 2026** every applicant to the system must verify their identity. The medium and the large college changed during the audit how they stop aid to marked students (pages 10 and 16).

## What speaks against a big reading
- **Three colleges of 116**, picked by size and other factors. The report says that its findings on them shouldn't be projected to the others.
- **One college makes up most of it:** the medium college had 1,792 of the 2,309, or 77.6%.
- **It's a very small percentage of students,** the Auditor writes. The Auditor also writes that the count is likely too low, because some students pick another class or college instead of joining a waitlist (page 26).
- **Part of the rise can be better detection.** The colleges changed how they look for fraud during these years.
- **The data are "of undetermined reliability"** for finding fraudulent students (page 47). The Auditor still judged the evidence sufficient for the findings.
- **Real students get marked, too.** Among applications statewide, more than 10% of the fraud marks regularly turned out to be wrong, and often more than 20% (page 27). That is a rate for applications, not for the students in this count.
- **The reported losses fell** from $16,407,000 in 2024-25 to $5,668,000 in 2025-26.

More in `LIMITS.md`.

## Sources
- California State Auditor, California Community Colleges, report 2025-119, December 17, 2026: table 2 (page 21), table 4 (page 27), table 5 (page 34). https://www.auditor.ca.gov/wp-content/uploads/2026/12/2025-119-Report.pdf

The three pages with the tables are in `sources/`, and the sentences used here are in `sources/passages.tsv`. Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number; where `pdftotext` is installed it also compares the rows with the Auditor's own pages. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
