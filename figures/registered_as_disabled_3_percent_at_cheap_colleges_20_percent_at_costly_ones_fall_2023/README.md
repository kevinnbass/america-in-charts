# Registered as disabled: 3% at cheap four-year colleges, 20% at the costliest (fall 2023)

**At the middle four-year college that charges under $8,000 a year, about 3 in 100 undergraduates were registered as disabled in fall 2023. At the middle one that charges $65,000 and more, it was 20 in 100.**

![Eight bars, share of undergraduates registered as disabled at the middle college of each price group: 3.2% under $8,000 a year, 20.3% at $65,000 and more](CARD.png)

| Tuition and fees, 2023-24 | Colleges | Middle college, percent registered | Middle half of the colleges | Colleges at 3 percent or less | All students of the group, percent |
|---|---|---|---|---|---|
| under $8,000 | 393 | **3.2** | 3.0 to 5.8 | 191 | 4.6 |
| $8,000 to $12,000 | 319 | **4.8** | 3.0 to 8.8 | 124 | 6.5 |
| $12,000 to $20,000 | 270 | **5.8** | 3.0 to 9.7 | 100 | 7.4 |
| $20,000 to $35,000 | 288 | **6.1** | 3.0 to 10.2 | 104 | 8.6 |
| $35,000 to $50,000 | 313 | **10.0** | 6.0 to 14.7 | 51 | 10.7 |
| $50,000 to $60,000 | 116 | **14.3** | 9.4 to 19.7 | 12 | 15.2 |
| $60,000 to $65,000 | 66 | **16.5** | 12.3 to 23.7 | 3 | 15.2 |
| $65,000 and more | 32 | **20.3** | 13.2 to 26.3 | 3 | 15.8 |

1,797 public and private nonprofit four-year colleges with 500 undergraduates or more. In-state price. A college at 3 percent or less gives no number and is counted as 3. The first middle value is 3.25.

## What it means
"Registered" means registered with the college's office of disability services. That is the door to help: a quiet room, notes, a different test, a place to live. What a student gets behind it isn't in the file.

## What students say themselves
| Kind of college | Colleges | Middle college, percent registered, fall 2023 | Colleges at 3 percent or less | Students who said they had a disability, 2015-16, percent |
|---|---|---|---|---|
| Public two-year | 793 | 3.0 | 435 | 20.8 |
| Public four-year | 810 | 4.9 | 287 | 17.7 |
| Private nonprofit four-year | 997 | 8.0 | 311 | 17.5 |

The two columns are of different years and count differently: one is a register, the other a survey. Among students who depend on their parents, 17.7% of those with a family income under $20,000 said they had a disability, and 16.7% of those at $100,000 or more.

## The same turn in school: Oregon, 2009 to 2019
![Two pairs of bars: special education 24.8% of the poorest and 6.8% of the richest children, 504 plan 1.5% near the bottom and 2.9% near the top](CARD_2.png)

| Support | Poorer children | Richer children |
|---|---|---|
| Special education | 24.8% (lowest of 100 income steps) | 6.8% (highest step) |
| 504 plan, all grades | 1.5% (5th step) | 2.9% (95th step) |
| 504 plan, grades 9 to 12 | 2.0% (5th step) | 4.5% (95th step) |

Twelve researchers, one of them at the Census Bureau, linked the records of Oregon's public schools with the families' tax records. Special education brings specialized teachers, in the regular classroom or in a separate one. A 504 plan, named after a section of a disability law, gives accommodations "such as extended time on tests". The study says that children from richer and poorer families "receive very different supports even within the same school", and that its findings "suggest that either low-income students, high-income students, or both are not being classified on disability-related needs alone".

## What the other side says
- **Poor children may need more.** The study itself finds it unlikely that children of all incomes have the same disabilities, because poverty harms health. It adds that if need explained the pattern, one might expect poorer children to get more of both kinds of support.
- **Special education is the larger help.** It comes with teachers and money. A 504 plan brings neither as a rule.
- **Richer colleges may simply serve disabled students better,** and students who need that may choose them.

## What speaks against a big reading
- The school study covers one State and can't say how much of the gap is need and how much is bias.
- 504 plans are rare at both ends, and the very poorest step has more of them (about 2%) than the steps just above it.
- Most children in special education spend most of the day in a regular classroom, and most get extra time on tests, too: 72% of youth in special education in the whole country, by their parents. So the gap in 504 plans is a gap in the kind of plan and not in extra time.
- It is the middle college of each group, not each college: 3 of the 32 costliest report 3 percent or less.
- Counted by students instead of colleges, the three costliest groups are level, at about 15% to 16%.
- The pattern by price was described before, in a paper of 2020. More in `LIMITS.md`.

## Sources
- **Registered students:** Education Department, IPEDS, file IC2024: https://nces.ed.gov/ipeds/datacenter/data/IC2024.zip and its dictionary: https://nces.ed.gov/ipeds/datacenter/data/IC2024_Dict.zip
- **Prices:** file IC2023_AY: https://nces.ed.gov/ipeds/datacenter/data/IC2023_AY.zip
- **Kind and size of the college:** files HD2024 and EFFY2024: https://nces.ed.gov/ipeds/datacenter/data/HD2024.zip and https://nces.ed.gov/ipeds/datacenter/data/EFFY2024.zip
- **Oregon:** Ainsworth and others, "School-Based Disability Identification Varies by Student Family Income", CES 25-74, December 2025, pages 3, 4, 6, 8, 11, 13 and 36: https://www2.census.gov/library/working-papers/2025/adrm/ces/CES-WP-25-74.pdf
- **Extra time in special education:** Education Department, National Longitudinal Transition Study 2012, Volume 2, March 2017, printed page 76: https://files.eric.ed.gov/fulltext/ED573334.pdf
- **What students say:** NCES 2019-467, table 3.12, pages 132 and 133: https://nces.ed.gov/pubs2019/2019467.pdf
- **The paper of 2020:** Cohen, Ray, Audette and Weis, abstract: https://doi.org/10.22158/jecs.v4n3p130

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts again from `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/extract.py FOLDER` takes the rows in `sources/colleges.tsv` out of the four official zip files. All three need Python alone. `python3 build/draw.py` draws the cards (needs Pillow).
