# Boys are 66 percent of top math scorers and 39 percent of A students

In 2019 boys were 66% of the 12th graders who reached the top level of the national math test. They were 39% of the high school graduates with an A average in math.

In 1990 an A average was as common among boys as among girls: 5.9% and 6.3%. In 2019 it was 10.9% of the boys and 17.3% of the girls. On the test boys have been more than 60% of the top level in every year since 1990, and 70% in 2024.

![Boys' share of top math scorers and of A students in math, 1990 to 2024: 66 percent and 39 percent in 2019](CARD.png)

| Boys' share | 1990 | 2000 | 2009 | 2019 | 2024 |
|---|---:|---:|---:|---:|---:|
| Top scorers, level Advanced | 75% | 70% | 66% | 66% | 70% |
| Level Proficient and up | 60% | 58% | 54% | 54% | 58% |
| A students in math (3.75 or more) | 47% | 39% | 40% | 39% | no count |

Every year, with margins: `tables/1_boys_share_of_top_scorers_and_of_a_students.tsv`. Grades by sex: `tables/2_math_grades_by_sex.tsv`.

## The same grade isn't the same score, and the same score isn't the same grade

| 2019 graduates | Boys' test score | Girls' test score | Boys' math grade | Girls' math grade |
|---|---:|---:|---:|---:|
| A average in math | 195 | 181 | | |
| Highest course: precalculus or statistics | 158 | 154 | 2.76 | 2.99 |
| Highest course: calculus | 196 | 187 | 3.39 | 3.52 |

A second federal study gives the same answer. We compared 15,120 students who were in 9th grade in 2009, took a math test in 2012 and had their transcripts collected. At the same test score the girls' math average was 0.27 points higher (standard error 0.03). It was higher in each fifth of the scores, and 0.21 points higher among students who also had the same highest math course.

Among those students 7% had a straight 4.0 in math, and 40% of them were boys. Among the 7% with the best test scores, 60% were boys.

## Is it discrimination?

Christopher Cornwell, David Mustard and Jessica Van Parys compared tests and teachers' grades of children from kindergarten to 5th grade. Boys who did as well as girls on the tests got lower grades. That gap "essentially vanishes when non-cognitive skills are taken into account", which means the teachers' own ratings of how a child behaves and works in class.

## What colleges look at

| Fall | Colleges without open admission | Require a test | Require high school grades |
|---|---:|---:|---:|
| 2019 | 2,011 | 1,084 | 1,515 |
| 2021 | 1,981 | 185 | 1,508 |
| 2023 | 1,972 | 100 | 1,555 |

## Sources
- Math test, 12th grade, 1990 to 2024: National Center for Education Statistics, NAEP Data Service: https://www.nationsreportcard.gov/api_documentation.aspx
- Math grades, 1990 to 2019: the Center's NAEP High School Transcript Study, same service: https://www.nationsreportcard.gov/hstsreport/
- Students at the same score: High School Longitudinal Study of 2009, public student file: https://nces.ed.gov/EDAT/Data/Zip/HSLS_2016_v1_0_CSV_Datasets.zip
- Colleges: IPEDS Admissions files: https://nces.ed.gov/ipeds/datacenter/data/ADM2019.zip and https://nces.ed.gov/ipeds/datacenter/data/ADM2023.zip
- Paper: https://www.newyorkfed.org/medialibrary/media/research/education_seminar_series/Mustard.pdf

The address of every file, with day and checksum: `sources.tsv`.

## How to check
```
python3 build/count.py --check
sha256sum -c MANIFEST.sha256
```
It makes the tables again from the saved files and tests the numbers on this page. `python3 build/draw.py` draws the card (needs Pillow). `python3 build/count.py --papers FOLDER` counts again from the raw federal files.

## What speaks against a big reading
- The average gap on the test is small: 152 against 149 in 2019, 149 against 144 in 2024, on a scale of 300.
- The top level is 3% of the students, an A average 14% of the graduates. At the wider level Proficient boys were 54% in 2019.
- The change in the grades came in the 1990s. Boys' share of the A students was 39% in 2000 and 39% in 2019.
- Grades also count homework, effort and behavior. A school can want that.
- In reading girls lead on the test as well: 288 to 277 in 2024.

More: [LIMITS.md](LIMITS.md).
