# University of California: $48 million of its own aid to undocumented students in 2023-24

**In the school year 2023-24, undocumented students at the University of California (UC) received $48 million in aid that the university funded itself, and about $29 million in Cal Grants, the state's college grant. Federal law bars them from Pell Grants. UC writes that its grants include "backfilling" for those. Over seven school years UC's own part came to about $440 million in 2023 dollars. It fell every year after 2019-20.**

![A passage from UC's budget: in 2023-24, undocumented students received $48 million in UC-funded need-based financial aid](CARD.png)

| School year | UC's own aid, as printed | Cal Grants, as printed | Both | UC's own aid in 2023 dollars | UC budget, page |
|---|---|---|---|---|---|
| 2017-18 | $56 million | $44 million | $100 million | $69.6 million | 2020-21, p. 134 |
| 2018-19 | $61 million | $53 million | $114 million | $74.0 million | 2021-22, p. 136 |
| 2019-20 | $61 million | $45 million | $106 million | $72.7 million | 2022-23, p. 148 |
| 2020-21 | $57 million | $41 million | $98 million | $67.1 million | 2023-24, p. 139 |
| 2021-22 | $54 million | $36 million | $90 million | $60.7 million | 2024-25, p. 145 |
| 2022-23 | $49 million | $30 million | $79 million | $51.0 million | 2025-26, p. 148 |
| 2023-24 | **$48 million** | about $29 million | $77 million | $48.0 million | 2026-27, p. 144 |
| Seven years | $386 million | $278 million | $664 million | **$443.2 million** | |

The sentence of every budget, word for word: `sources/budget_sentences.tsv`.

![UC's own aid to undocumented students in every school year from 2017-18 to 2023-24, in 2023 dollars: 70, 74, 73, 67, 61, 51 and 48 million](CARD_2.png)

## What it means in plain words
- **Who got it.** Students without legal status who qualify under AB 540, a California law of 2001. It asks for three years at California schools, or the credits for them, and a degree or comparable credits. Whoever doesn't qualify gets no aid from UC.
- **Who pays.** UC writes: "The University has funded its systemwide aid programs largely by setting aside a portion of revenue from Tuition and fee increases" (2026-27 budget, p. 143). The same page names tuition and fees, UC General Funds and State General Funds as the sources of about $1.44 billion in student aid. From fall 2022, 45% of the new revenue from undergraduate tuition increases was set aside for aid; for students who start from fall 2026 it is 40%.
- **Which law.** Federal student aid is for citizens, permanent residents and some others who are here to stay (20 U.S.C. 1091). A federal law of 1996 lets a state give its own benefits to people without legal status if the state passes a law for it (8 U.S.C. 1621). California passed AB 131 in 2011. UC dates its aid and the state's to 2013.

| School year | Undocumented students with Cal Grants or UC grants |
|---|---|
| 2016-17 | about 4,100 |
| 2017-18 | about 4,400 |
| 2018-19 | about 4,500 |
| 2019-20 | about 4,500 |
| 2020-21 | about 4,200 |

These counts are from UC's Accountability Reports of 2018 to 2022. The budget gives no number of students for 2023-24.

## What the other side says
- Many of these students were brought here as children. About 76% of undocumented students in the United States came as children or adolescents (California Senate Judiciary Committee, citing the American Immigration Council).
- They went to school in California, and the rule requires it.
- UC's aid goes by need, to every low-income Californian who qualifies, and not to this group alone. Citizens can also get Pell Grants.
- They pay tuition, too.

## What speaks against a big reading
- **It is a small part of UC's grants.** UC's grants to all undergraduates were $1,025.3 million in 2023-24. $48 million is 4.7% of that.
- **It has been falling.** In 2023 dollars it went from $72.7 million in 2019-20 to $48.0 million in 2023-24.
- **The $48 million isn't all a replacement for Pell Grants.** It is all need-based aid that UC funded for these students. UC gives no separate number for the part that fills in for Pell Grants.
- **The budget doesn't split the $48 million by source.** How much of it came from tuition and how much from state money isn't in it.
- **UC's two reports differ.** For the four school years that both cover, the Accountability Report gives a lower total than the budget.

More in `LIMITS.md`.

## Sources
- University of California, Budget Detail, editions 2020-21 to 2026-27: https://www.ucop.edu/operating-budget/budgets-and-reports/current-operations-budgets/index.html
- University of California, Annual Report on Student Financial Support 2024-25, March 2026, p. 9
- University of California, Institutional Financial Aid Programs, March 31, 2026
- University of California, Accountability Reports 2018 to 2022, chapter 2
- U.S. Code, 20 U.S.C. 1091(a)(5) and 8 U.S.C. 1621(d)
- California Senate Judiciary Committee, analysis of AB 713, June 16, 2026, pp. 4 and 5
- Federal Reserve Bank of Minneapolis, consumer price index

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` takes the dollars out of UC's sentences again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
