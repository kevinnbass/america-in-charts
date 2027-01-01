# High school math GPA rose from 2.33 to 2.77, and from 2009 to 2019 the math scores fell

**From 2009 to 2019, the average math grade of American high school graduates went up, from 2.65 to 2.77. Their average score on the national math test went down, from 156 to 151.**

![Ten bars with the average score of American high school graduates on the national 12th grade math test, scale 0 to 300, class of 2009 and class of 2019. All graduates: 156, then 151. By math grades, the top quarter: 182, then 180. Second quarter: 161, then 157. Third quarter: 146, then 141. Bottom quarter: 133, then 127. Their average math grade rose from 2.65 to 2.77 on a scale of 4. The top quarter's change is not statistically significant. Against 2005, no quarter differs significantly. The numbers don't say why. Source: National Center for Education Statistics.](CARD__v2.png)

[This card in words](ALT__v2.txt) · [its table](tables/5_math_scores_2009_and_2019_by_grades.tsv) · [what this page does not show](LIMITS.md)

The top quarter's change, 182 to 180, is not statistically significant; the other drops are. Against 2005, no quarter differs significantly. The scores are for the graduates who took the test. In the same ten years graduates also took more math: 3.9 credits, then 4.2. Algebra II went from 80% to 85% of graduates, calculus from 18% to 16%.

## Math grades since 1990

**High school graduates’ average math GPA rose from 2.33 in 1990 to 2.77 in 2019.** An A counts 4, a B 3, a C 2, a D 1, an F 0.

![Average math GPA of US high school graduates: 2.33 in 1990, 2.59 in 2000, 2.65 in 2009, 2.77 in 2019](CARD.png)

| Class of | 1990 | 1994 | 1998 | 2000 | 2005 | 2009 | 2019 |
|---|---|---|---|---|---|---|---|
| Math GPA, report of 2022 | **2.33** | | | 2.59 | | 2.65 | **2.77** |
| Math GPA, older series, report of 2011 | 2.34 | 2.44 | 2.56 | 2.60 | 2.63 | 2.65 | |

The two rows are separate series and are not joined. 1990, 2000 and 2009 each differ significantly from 2019 in the first row. In the older one, 2005 and 2009 do not differ significantly.

## What it means
The average graduate of 2019 had math grades 0.44 points higher, on a scale of 4, than the average graduate of 1990. These are different students in each class. The grades come from school transcripts and cover all graded math courses of high school. Every course has the same weight: an A in an honors course counts 4, like any other A.

## Grades and test scores
The same study joins transcripts with the national 12th grade math test (NAEP, scale 0 to 300), for the graduates who took it.

![From 2009 to 2019 the math GPA went from 2.65 to 2.77 and the average math score from 156 to 151](CARD_2.png)

| Average math score | 2005 | 2009 | 2019 |
|---|---|---|---|
| All graduates with a test score | | 156 | 151 |
| Top quarter by math GPA | 178 | 182 | 180 |
| Second quarter | 156 | 161 | 157 |
| Third quarter | 141 | 146 | 141 |
| Bottom quarter by math GPA | 128 | 133 | 127 |

From 2009 to 2019 the average and the lower three quarters fell significantly. The top quarter's change is not significant. Against 2005, no quarter differs significantly.

## What speaks against a big reading
- **They took more math.** 3.2 credits in 1990, 4.2 in 2019. A credit is 120 hours of class.
- **More of them took harder courses.** Algebra II: 56% in 1990, 85% in 2019. Calculus: 7% in 1990, 18% in 2009, 16% in 2019.
- **Grades still sort students.** In 2019 the top quarter by math GPA scored 180 on the test, the bottom quarter 127.
- **It isn't only math.** GPA rose in all six subjects of the same table, by 0.35 to 0.50 points (`tables/4_gpa_in_six_subjects.tsv`).
- **It doesn't say why.** No table here measures how strictly teachers grade.

More in `LIMITS.md`.

## Sources
- **Report of 2022:** National Center for Education Statistics (NCES), Results From the 2019 NAEP High School Transcript Study, released March 16, 2022, tables T2, T6, T16, T35 and T37: https://www.nationsreportcard.gov/hstsreport/
- **Report of 2011:** NCES, America's High School Graduates, April 13, 2011, page 14, figure 9: https://nces.ed.gov/nationsreportcard/pdf/studies/2011462.pdf
- **How the GPA is calculated:** https://nces.ed.gov/nationsreportcard/hsts/howgpa.aspx
- **Which study is the latest:** https://nces.ed.gov/nationsreportcard/hsts/

The study of 2019 covers about 47,000 graduates of about 1,400 public and private schools. Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. The tables of the report of 2022 are inside one file of its website. `sources/report_2022_pieces.txt` holds them word for word, and `python3 build/count.py --official FILE` compares them with that file (address in `sources.tsv`). `python3 build/draw.py` draws CARD.png and CARD_2.png, and `python3 -IB build/card_v2/draw.py OUT.png` draws the first card on this page, CARD__v2.png, from the tables (both need Pillow).
