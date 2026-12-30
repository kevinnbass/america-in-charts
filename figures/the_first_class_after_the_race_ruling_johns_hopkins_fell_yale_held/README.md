# The first class after the court ended race in admissions: Johns Hopkins fell. Yale held.

In the first class picked after the ruling of June 2023, the black share of freshmen at Johns Hopkins fell from 9.8% to 3.5%. At Yale it went from 9.5% to 9.6%. Yale's share fell later: 8.4% in fall 2025, 7% in fall 2026, with another 8% of unknown race.

![Black share of freshmen at Yale and Johns Hopkins, 1980 to 2024: in the first class after the ruling Hopkins fell from 9.8 to 3.5 percent, Yale went from 9.5 to 9.6](CARD.png)

| Freshmen, federal count | Fall 2023 | Fall 2024 |
|---|---:|---:|
| Johns Hopkins, black | 9.8% (139 of 1,418) | 3.5% (48 of 1,389) |
| Johns Hopkins, Asian | 25.6% | 40.8% |
| Johns Hopkins, race unknown | 1.6% | 3.0% |
| Yale, black | 9.5% (156 of 1,641) | 9.6% (149 of 1,554) |
| Yale, Asian | 24.8% | 20.6% |
| Yale, race unknown | 3.4% | 3.5% |

If every extra student of unknown race at Johns Hopkins were black, its share would be 4.9%.

## After 2024
Yale's own counts in the federal categories:

| Yale freshmen | Fall 2025 | Fall 2026 |
|---|---:|---:|
| Black | 8.4% (137 of 1,633) | 7% |
| Asian | 25.8% (422 of 1,633) | 27% |
| Race unknown | 3.2% (53 of 1,633) | 8% |

In fall 2022 the Asian share was 22.5%, so the 20.6% of 2024 is a low between higher years (`tables/7_yale_2022_to_2026.tsv`).

## The 44 colleges
The 50 four-year colleges with the lowest admission rates in fall 2022 and at least 500 freshmen, without three military academies and three public universities in states that had already banned the use of race. All 44 together: 7.7% to 5.8%.

| Black share of freshmen, 2023 to 2024 | Colleges |
|---|---:|
| Down a quarter or more as reported | 21 |
| Down a quarter or more, even with every extra unknown counted as black | 9 |
| Held (lost no more than a tenth) or rose | 15 |
| Between, or too many unknown to say | 20 |

The last three rows add up to 44. The first row counts another way and overlaps them. The rule with the unknowns finds 0 to 3 falls in every year from 2012 to 2023 (`tables/4_the_same_rule_in_every_year.tsv`).

## What the colleges had told the court
Johns Hopkins, Yale and 13 other universities, August 1, 2022, page 25: "no race-neutral alternative presently can fully replace race-conscious individualized and holistic review to obtain the diverse student body Amici have found essential to fulfilling their missions." The sentence is about the whole student body. It gives no forecast of the black share. All 15: `tables/3_the_15_that_signed_the_brief.tsv`.

## What Yale said it changed
In September 2023 Yale announced more outreach, a hidden race box and new data on how well people in an applicant's neighborhood move up in life. Whether these steps held the share isn't shown.

## Sources
- National Center for Education Statistics, IPEDS Fall Enrollment, fall 2023: https://nces.ed.gov/ipeds/complete-data-files/EF2023A.zip
- The same, fall 2024, provisional, January 6, 2026: https://nces.ed.gov/ipeds/complete-data-files/EF2024A.zip
- Yale, Common Data Set 2025-26, table B2: https://oir.yale.edu/sites/default/files/yale_cds_2025-26_md_20260616.pdf
- Yale, class of 2030 in the federal categories: https://admissions.yale.edu/IPEDS
- Supreme Court, "Students for Fair Admissions v. Harvard", June 29, 2023: https://www.supremecourt.gov/opinions/22pdf/20-1199_hgdj.pdf
- Brief of Brown University and 14 others, August 1, 2022: https://www.supremecourt.gov/DocketPDF/20/20-1199/232422/20220801150520881_20-1199%20%2021-707%20bsac%20Universities.pdf
- BestColleges, September 11, 2023, on Yale's agreement with Students for Fair Admissions: https://www.bestcolleges.com/news/yale-changes-admissions-policies-following-affirmative-action-decision/
- Yale Alumni Magazine, November/December 2024: https://www.yalealumnimagazine.com/articles/5960-yales-first-post-affirmative-action-class

Every file, the older years too, with address, day and sha256: `sources.tsv`.

## How to check
```
python3 -I build/build.py --check
sha256sum -c MANIFEST.sha256
```

It makes tables and card again from the saved files, compares the main shares with a second federal survey and looks for the quotation in the brief. It needs Python 3, pdftotext and Pillow. The older years were cut from the federal files by `build/cut_rows.py`. The two press articles aren't kept here, only their addresses and hashes.

To see it yourself, open EF2024A.zip, UNITID 162928 (Johns Hopkins) and 130794 (Yale), levels 24 and 44, columns EFBKAAT and EFTOTLT.

## What speaks against a big reading
- Yale's share fell in the next two classes. By fall 2026 it was 7%, though the unknown share had more than doubled to 8%, so how far it really fell can't be told.
- Yale said what it changed, and nothing here shows that it broke the ruling. The files show who enrolled, not who applied, who was admitted or why.
- The brief said "presently" and "fully", and spoke of the whole student body. One steady number at one college in one year doesn't refute it.
- It is one class. By chance alone, Yale's change of +0.1 points could be off by 2.0 either way, so a small fall could hide. Johns Hopkins's fall of 6.3 points could be off by 1.8.
- These are two colleges out of 44, picked for the contrast. Boston University fell just as far (9.0% to 3.1%). Ten of the 44, Yale among them, didn't fall at all.

More: [LIMITS.md](LIMITS.md).
