# At 567 American schools, most graduates earn less than the typical worker who stopped at high school

At 567 of 3,721 American schools that take federal student aid, most working graduates who had that aid earn less five years later than the typical worker aged 25 to 34 with only high school. 391 of the 567 are beauty schools, out of 448 beauty schools in the count; among all other schools it is 176 of 3,273. The graduates finished in the school years 2016-17 and 2017-18, and their pay is from 2022 and 2023, in 2024 dollars.

![Every dot is one school that takes federal student aid, placed by the share of its graduates who earn more than the typical worker with only high school, five years after graduating. Most graduates earn less at 391 of 448 beauty schools and at 176 of 3,273 other schools.](CARD.png)

## The numbers

- [1_every_school.tsv](proof/tables/1_every_school.tsv): every one of the 3,721 schools: how many graduates are in the count, how many earn more than the bar, and their typical pay
- [2_counts.tsv](proof/tables/2_counts.tsv): the numbers of the card, and the same count by kind of school, by owner and for Puerto Rico
- [3_other_bars.tsv](proof/tables/3_other_bars.tsv): how many schools have typical pay below other bars, among them the pay of women with only high school
- [4_other_cut_lines.tsv](proof/tables/4_other_cut_lines.tsv): how many schools fall below stricter lines than half
- [5_other_counts.tsv](proof/tables/5_other_counts.tsv): the count one, five and seven years after graduating, with people without a job, and without Puerto Rico, and the number of women at the beauty schools
- [6_which_bar_fits.tsv](proof/tables/6_which_bar_fits.tsv): for each possible bar, at how many large schools typical pay and the Department's count of graduates disagree

## What this page does not show

- Nine in ten students at the beauty schools are women, and the bar is the pay of men and women together. Against the typical pay of women 25 and older with only high school ($32,089, Census Bureau, 2020 to 2024), typical pay is lower at 434 schools, 326 of them beauty schools.
- Schools are not the same as colleges. Among schools that mostly give four-year degrees it is 37 of 1,554, among those that mostly give two-year degrees 20 of 736.
- Pay comes from tax records, so tips that nobody reported are missing. The Education Department tested this: with 8 percent more pay, 84 percent of cosmetology programs would still fail its earnings test (Federal Register, July 1, 2026, page 40263). With the bar lowered to match, typical pay is below it at 354 of 448 beauty schools instead of 409.
- The count covers graduates who had federal student aid, had a job, full-time or part-time, and weren't enrolled again. With those who had no job counted as below the bar, it is 701 schools.
- The longer graduates are out, the fewer schools fall below: 814 of 3,631 one year after graduating, 424 of 3,596 after seven years. These are three different groups of graduates, all measured in 2022 and 2023.
- 52 of the 567 schools are in Puerto Rico, where pay is lower. Without them it is 515.
- The Department says that its high school group "should be viewed with caution": it may include people with training after high school, and some have worked much longer than the graduates.
- The Department's file gives the bar as $35,678, but its counts of graduates above the bar fit about $34,400 to $34,800 better, and its documentation doesn't say why. By typical pay against $35,678 it would be 608 schools, 409 of them beauty schools.
- The Department changes some counts by one or a little more to protect privacy, so a school close to the line can fall on the other side. At 440 schools fewer than 45% of graduates earn more, 325 of them beauty schools. Seven schools stand at exactly half and count as "more".
- A beauty school here is one where at least half of all awards of two school years are in cosmetology and related personal grooming (field 12.04).
- "Take student aid" means that the school takes part in the federal program. At 564 of the 567 the newest year shows undergraduates with a Pell grant; at one the share is zero, at two it is blank.
- A federal rule published on July 1, 2026 takes federal loans from programs that fail an earnings test in two of three years. It takes effect on July 1, 2027, and later for fields that live on tips. That test looks at single programs, not at whole schools.
- The numbers don't say why pay is low, or what the same people would have earned without the school.

The same as a file: [LIMITS.md](LIMITS.md)

## Sources

- U.S. Department of Education, College Scorecard, data by school, November 2, 2026: https://ed-public-download.scorecard.network/downloads/Most-Recent-Cohorts-Institution_11022026.zip
- U.S. Department of Education, College Scorecard, all data files, for the awards by field of study: https://ed-public-download.scorecard.network/downloads/College_Scorecard_Raw_Data_11022026.zip
- College Scorecard, technical documentation of the data by school, October 2026, pages 30 to 34: how pay and the bar are measured: https://collegescorecard.ed.gov/files/InstitutionDataDocumentation.pdf
- College Scorecard, data dictionary: what each column holds and which years: https://collegescorecard.ed.gov/files/CollegeScorecardDataDictionary.xlsx
- College Scorecard, glossary: the high school bar in words: https://collegescorecard.ed.gov/data/glossary/
- Census Bureau, American Community Survey 2020 to 2024, table B20004, median pay by schooling and sex: https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b20004.dat
- Federal Register, July 1, 2026, document 2026-13286, the rule on earnings and student aid: https://www.govinfo.gov/content/pkg/FR-2026-07-01/pdf/2026-13286.pdf

The saved files that the programs read lie in `proof/`; the full address, the day and the sha256 of each stand in [sources.tsv](sources.tsv).

## How to check it

```
python3 proof/make.py --check
sha256sum -c MANIFEST.sha256
```

The check counts the numbers of the text, the card and the tables again from the saved files, some a second way, with controls that must fail. `proof/make.py` without `--check` makes tables and card anew (Python 3 with Pillow).
