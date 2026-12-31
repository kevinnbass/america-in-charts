# Men are now the minority of new law, medical and dental graduates

In 1970 men earned 95% of the law degrees, 92% of the medical degrees and 99% of the dental degrees. In 2024 women earned most of all three.

Law and dentistry flipped in 2019, medicine in 2021. No earlier year in the table, which starts in 1950, had more women than men in any of the three.

![Women's share of law, medical and dental degrees, 1950 to 2024: 5, 8 and 1 percent in 1970, 56, 54 and 55 percent in 2024](CARD.png)

| Degrees | Men 1970 | Women 1970 | Women's share | Men 2024 | Women 2024 | Women's share |
|---|---:|---:|---:|---:|---:|---:|
| Law (LL.B., J.D.) | 14,115 | 801 | 5% | 16,990 | 22,039 | 56% |
| Medicine (M.D.) | 7,615 | 699 | 8% | 9,461 | 10,900 | 54% |
| Dentistry (D.D.S., D.M.D.) | 3,684 | 34 | 1% | 3,055 | 3,800 | 55% |

A year is the one in which the school year ended. Every year: `tables/1_degrees_by_sex_1950_2024.tsv`.

## The schools aren't turning men away

| School | Men among applicants | Women among applicants | Men who got in | Women who got in |
|---|---:|---:|---:|---:|
| Law, 2013 | 50% | 49% | 79% admitted | 75% admitted |
| Law, 2024 | 40% | 57% | 72% admitted | 68% admitted |
| Dental, fall 2022 | 42% | 58% | 58% enrolled | 55% enrolled |
| Medical, 1970-71 | 89% | 11% | 46% accepted | 47% accepted |
| Medical, 2024-25 | | 57% | | |

Dental: 4,697 men applied and 2,747 enrolled; 6,471 women applied and 3,577 enrolled. Medical: women were 55% of the students who started. Some applicants gave no sex, so shares can add up to less than 100.

## Sources
- Degrees 1950 to 2021: National Center for Education Statistics, Digest 2022, table 324.40: https://nces.ed.gov/programs/digest/d22/tables/dt22_324.40.asp
- Degrees 2022 to 2024: the Center's IPEDS Completions files, summed for the 50 states and D.C.: https://nces.ed.gov/ipeds/datacenter/data/C2024_A.zip
- Law school applicants: AccessLex Institute, Legal Education Data Deck, fall 2026, page 4, from the Law School Admission Council: https://www.accesslex.org/sites/default/files/2026-11/AccessLex_DataDeck_Fall26_112326.pdf
- Dental school applicants: American Dental Education Association, Official Guide 2023-2024, table 1: https://www.adea.org/docs/default-source/adea-main/publications/adea_og_2023-2024.pdf
- Medical school applicants: Medical Economics, reporting the Association of American Medical Colleges: https://www.medicaleconomics.com/view/the-total-number-of-medical-school-applicants-fell-to-the-lowest-level-since-2017-18
- Medical school applicants in 1970-71: Association of American Medical Colleges, Medical Students, Selected Years, 1965-2008: https://www.kff.org/wp-content/uploads/sites/2/2011/02/table01_2008.pdf
- Harvard in 1970: The Harvard Crimson, October 23, 1970: https://www.thecrimson.com/article/1970/10/23/graduate-schools-seek-women-pthe-law/
- People at work in 2025: Census Bureau, American Community Survey, tables B24115 and B24116: https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b24115.dat
- Age in 2024: Census Bureau, American Community Survey, person file: https://www2.census.gov/programs-surveys/acs/data/pums/2024/1-Year/csv_pus.zip
- The law of June 23, 1972, title IX, section 901: https://www.govinfo.gov/content/pkg/STATUTE-86/pdf/STATUTE-86-Pg235.pdf
- The law of November 18, 1971, section 799A: https://www.govinfo.gov/content/pkg/STATUTE-85/pdf/STATUTE-85-Pg431.pdf

All addresses with days and checksums: `sources.tsv`.

## How to check
```
python3 build/build.py --check
sha256sum -c MANIFEST.sha256
```

It makes the tables again from the saved files and tests the numbers on this page. `python3 build/build.py` draws the card (needs Pillow). `python3 build/second_count.py FOLDER` counts the 2024 degrees again from the two raw federal files.

By hand: open table 324.40 and read the rows 1969-70 and 2020-21.

## What speaks against a big reading
- Men get in more often than women. The gap is in who applies, and these numbers don't say why fewer men do.
- Men are still most of the people at work: 58% of lawyers, 59% of doctors and 61% of dentists in 2025.
- Among working doctors under 35 women are 48%. That count includes doctors trained abroad. The card counts degrees from American schools.
- More men finish law and medical school than in 1970. The women's numbers grew far faster.
- With osteopathic degrees (D.O.) medicine flipped in 2022, a year later.
- In medicine few women applied in 1970, and those who did got in as often as men: 47% of the women, 46% of the men. That count doesn't show how many were told not to try. For law and dental schools this page has no count of 1970 for the country.

More: [LIMITS.md](LIMITS.md).
