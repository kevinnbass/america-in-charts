# 12th-grade boys below the lowest reading level: 25% in 1992, 37% in 2024

**In 1992, 25% of American 12th-grade boys were below the lowest level on the national reading test. In 2024 it was 37%, the largest share of any test. Over about the same years their grades went up.**

![12th graders below the lowest reading level, 1992 to 2024: boys from 25% to 37%, girls from 16% to 27%](CARD.png)

| | Boys then | Boys now | Girls then | Girls now |
|---|---|---|---|---|
| Below the lowest reading level, 12th grade, 1992 and 2024 | 25% | 37% | 16% | 27% |
| The same, with a parent who finished college | 16% | 28% | 9% | 19% |
| Average grade of graduates, 1990 and 2019 (an A is 4) | 2.59 | 3.00 | 2.77 | 3.23 |

Public school pupils with a diploma within four years, boys and girls together: about 74% in 1992, 87% in 2023. Public schools gave 1,712,277 boys a diploma in the school year 2022-23.

![Boys' average grade rose from 2.59 in 1990 to 3.00 in 2019; boys who reach the lowest reading level fell from 75% in 1992 to 63% in 2024](CARD_2.png)

## What "below the lowest level" means
The test has three levels: Basic, Proficient and Advanced. Basic starts at 265 of 500 points.

- The National Assessment Governing Board, which oversees the test, on the students below Basic in 2024: they "likely cannot draw general conclusions based on concepts presented explicitly in a text".
- The Education Department on students at Basic: when reading literary text they can likely "locate and identify relevant details in the text in order to support literal comprehension".

It doesn't mean that a pupil can't read at all.

## Sources
- U.S. Department of Education, NAEP reading, grade 12, 1992 to 2024: results workbook and public data service. Released September 9, 2025.
- National Assessment Governing Board, five takeaways from the 12th-grade results of 2024.
- U.S. Department of Education, NAEP High School Transcript Study 2019.
- Digest of Education Statistics 2024, table 219.10.
- Census Bureau, table A-5b, men aged 18 and 19 who dropped out (for `LIMITS.md`).

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` makes the tables again from `sources/`, compares them and tests every number used. It fails when one has changed. `python3 build/draw.py` draws the two cards (needs Pillow).

By hand: open the results workbook, sheet "Ach Level G12", row "Male", columns "Below NAEP Basic".

## What speaks against a big reading
Girls fell too. Half of the boys' rise came between 1992 and 1994. Fewer boys drop out now, so more weak readers are there to be tested. See `LIMITS.md`.
