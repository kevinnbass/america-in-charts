# Graded blind, boys led in math. Graded by their own teacher, girls did.

**In 35 French middle schools, sixth graders took the Education Ministry's math test, and graders who saw no names put the boys ahead by 0.15 of a standard deviation. In the math grades that the same children's own teachers gave them that fall, the girls were ahead by 0.17. In Germany the lead in math changed hands the same way. An experiment in Sweden shows that the name alone isn't the reason.**

![Average math scores of French sixth graders. Graded blind: boys 0.07 above the average, girls 0.08 below. Graded by their teacher: boys 0.08 below, girls 0.09 above](CARD.png)

| France, grade 6 | Boys | Girls | Who led |
|---|---:|---:|---|
| Math, graded blind | 0.072 | -0.075 | boys by 0.147 |
| Math, teachers' grades | -0.083 | 0.087 | girls by 0.170 |
| French, graded blind | -0.211 | 0.223 | girls by 0.434 |
| French, teachers' grades | -0.224 | 0.236 | girls by 0.460 |

4,490 pupils, 2,332 boys and 2,158 girls, in 191 classes. The unit is the standard deviation, and 0 is the average of all pupils. In French class the girls led both ways.

## Three countries

![Who led in math on the test and in the teachers' grades. France: boys by 0.15, then girls by 0.17. Germany: boys by 0.16, then girls by 0.08. American kindergartens, white children: boys by 0.06, then girls by 0.12](CARD_2.png)

| Math | On the test | In the teachers' grades |
|---|---|---|
| France, grade 6 | boys by 0.147 | girls by 0.170 |
| Germany, grade 9, tests of 2012 and 2018 | boys by 0.162 | girls by 0.076 |
| United States, kindergarten, white children who started in 1998; the teachers' ratings of skills, which the study calls grades | boys by 0.063 | girls by 0.121 |

The German study covers six subjects. In all six the girls stood better with their teachers than on the test without names: `tables/3_germany_six_subjects.tsv`.

In Israel, Victor Lavy compared high school exams graded with and without knowing the student. His abstract says: "I found, contrary to expectations, that male students face discrimination in each subject."

In Norway, a study of 366,665 grades from 2024-2025 in 12 high school subjects says in its abstract: "While gender gaps on exams were small or negligible, teacher-assigned grades consistently favored female students."

## It isn't the name

In Sweden 1,713 essays from national tests were graded twice: by the students' own teachers, and by other teachers who saw no names. It was the same piece of work both times.

| Sweden, average points | Own teacher | Same essay, no name | Difference |
|---|---:|---:|---:|
| 858 boys | 11.01 | 9.48 | 1.53 |
| 855 girls | 12.95 | 11.42 | 1.53 |

Own teachers were kinder, and equally kind to both. The authors: "We thus find no evidence of discrimination."

## What else goes into a grade

Christopher Cornwell, David Mustard and Jessica Van Parys followed American children from kindergarten to 5th grade. White boys with the same math score as white girls got math grades that were 0.06, 0.08 and 0.15 lower in grades 1, 3 and 5. With the teachers' own ratings of how a child behaves and works in class counted too, none of the three gaps is statistically different from zero. The authors write of all subjects that the less favorable treatment "essentially vanishes when non-cognitive skills are taken into account".

Black and Hispanic children, where a gap is left in grade 3: `tables/5_american_math_grades_at_the_same_score.tsv`.

## What speaks against a big reading
- **A gap between a test and a grade isn't proof of unfairness.** Teachers' grades can hold homework, effort and conduct, which no blind test sees. The French author writes that she "cannot completely disentangle" biased grades, ways of grading and behavior in class. The German author says the same of bias and effort.
- **The same work, graded with and without the name, showed no bias against boys** in Sweden, none in a study from India, and no clear one in a study from Denmark.
- **It isn't so everywhere.** In Danish high schools, teachers graded boys more generously than girls in math, compared with blind exams, and less generously in Danish.
- **The gaps are modest.** With gaps of 0.15 to 0.17 of a standard deviation, boys and girls overlap far more than they differ.
- **The French schools are 35, most of them in poor areas.** They don't stand for all of France.
- **It isn't a story about women teachers.** In France the gap in math was 0.29 with women and 0.34 with men as teachers, and the difference between the two isn't significant.

More in `LIMITS.md`.

## Sources
- Camille Terrier, "Boys lag behind: How teachers' gender biases affect student achievement", Economics of Education Review 77 (2020) 101981, Table 1: https://doi.org/10.1016/j.econedurev.2020.101981 (copy: https://gwern.net/doc/psychology/cognitive-bias/2020-terrier.pdf)
- Sebastian Otten, "Gender Differences in Teacher Grading Across School Subjects: Evidence From Germany", Ruhr Economic Papers 1222, July 2026, Table 1: https://www.rwi-essen.de/fileadmin/user_upload/RWI/Publikationen/Ruhr_Economic_Papers/REP_26_1222.pdf
- Christopher Cornwell, David Mustard and Jessica Van Parys, IZA Discussion Paper 5973, September 2011, Tables 4B and 5B: https://d-nb.info/1015948006/34
- Björn Tyrefors Hinnerich, Erik Höglin and Magnus Johannesson, "Are boys discriminated in Swedish high schools?", IFAU Working Paper 2010:14, Table 1: https://www.ifau.se/globalassets/pdf/se/2010/wp10-14-are-boys-discriminated-in-swedish-high-schools.pdf
- Victor Lavy, Journal of Public Economics 92 (2008) 2083-2105, abstract: https://ideas.repec.org/a/eee/pubeco/v92y2008i10-11p2083-2105.html
- Rune Johan Krumsvik and Marius Johansen, Scandinavian Journal of Educational Research, April 21, 2026, abstract: https://doi.org/10.1080/00313831.2026.2662241
- Hans Henrik Sievertsen, "Assessments in Education", 2022, pp. 12-15, for Denmark and India: https://arxiv.org/pdf/2208.05826

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand, France: 0.072 + 0.075 = 0.147 and 0.083 + 0.087 = 0.170. Germany: 0.238 - 0.162 = 0.076.
