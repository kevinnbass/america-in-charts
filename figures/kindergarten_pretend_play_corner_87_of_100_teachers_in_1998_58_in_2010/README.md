# Kindergarten, 1998 and 2010: pretend play corners fell from 87 to 58 of 100 teachers, and 80 wanted most children to learn to read

**In 1998, 87 of 100 American public kindergarten teachers had a corner for pretend play in the classroom. In 2010 it was 58. Those who taught about dinosaurs went from 68 of 100 to 33. Those who said that most children should learn to read in kindergarten went from 31 of 100 to 80.**

![Four pairs of bars, 1998 and 2010: pretend play corner 87 and 58, sand or water table 49 and 24, dinosaurs 68 and 33, most children should learn to read in kindergarten 31 and 80](CARD.png)

## What teachers said, of every 100
| | 1998 | 2010 |
|---|---|---|
| Most children should learn to read in kindergarten (agree or strongly agree) | 31 | 80 |
| Has a dramatic play area or corner | 87 | 58 |
| Has a water or sand table | 49 | 24 |
| Has an art area | 92 | 71 |
| Has a science or nature area | 64 | 42 |
| Has an area for puzzles and blocks | 99 | 93 |
| Has a reading area with books | 100 | 99 |
| Teaches about dinosaurs and fossils | 68 | 33 |
| Teaches about plants and animals | 99 | 95 |
| Teaches about measuring temperature | 66 | 69 |
| Reading workbook or worksheet every day | 28 | 45 |
| Math worksheets every day | 20 | 35 |
| Recess every day | 73 | 82 |
| About an hour or more a day for activities the children choose, all classes | 54 | 40 |
| The same, full-day classes | 72 | 44 |
| The same, half-day classes | 29 | 12 |

About 2,500 public kindergarten teachers answered in 1998 and about 2,700 in 2010, in two federal surveys drawn to stand for the whole country. In 2010, 29 of 100 kindergarten teachers also said that they used state or local standardized tests at least once a month (23 once or twice a month, 6 at least weekly). Kindergarten teachers weren't asked that in 1998.

## The full day
![100 small figures for 1970 with 13 colored, 100 for 2024 with 85 colored](CARD_2.png)

| October | Children in kindergarten | Full day | Share |
|---|---|---|---|
| 1970 | 3,183,000 | 427,000 | 13.4% |
| 2024 | 3,821,000 | 3,259,000 | 85.3% |

This is another measure than the one above: children instead of teachers, public and private kindergartens together, other years.

## What it means
The classroom that a five-year-old walked into changed within twelve years. Fewer classrooms had a place for pretend play, for sand or for art. More children did worksheets every day, and most teachers came to expect reading. The day had become longer, but within full-day classes fewer teachers gave an hour or more to what the children choose.

## The laws
- **2002:** the federal No Child Left Behind Act ordered yearly tests in reading and math in each of grades 3 through 8, from the school year 2005-06 at the latest. Kindergarten is not in that rule.
- **2018:** New Hampshire added a paragraph on kindergarten to its school law. Teachers are to create "child-directed experiences based upon early childhood best teaching practices and play-based learning".
- **2023:** Connecticut ordered school boards to provide "play-based learning during the instructional time of each regular school day for all students in kindergarten", in force since July 1, 2024. Recess doesn't count toward it.

## What the other side says
- **Recess went up**, from 73 to 82 of 100 teachers with recess every day.
- **Early reading and math can help.** The authors name studies that find gains from academic content in kindergarten, and others that find harm. They write that play and learning "need not be at odds".
- **Reading scores rose for years.** Fourth graders in public schools had 213 points in the national reading test in 1998 and 221 in 2015, when many of the kindergartners of 2010 were in fourth grade. In 2024 it was 214, not significantly different from 1998.
- **Children came better prepared.** The authors point to work of their own that finds more early skills at the start of kindergarten in 2010.

## What speaks against a big reading
- The newest of these two surveys is from the school year 2010-11. It doesn't say what classrooms look like in the 2020s.
- In 2010 most teachers, 58 of 100, still had a play corner, and 93 had blocks or puzzles.
- Almost all teachers (96 of 100) taught reading and language every day in 1998 already. What changed is what they expected and how they taught.
- The dinosaur question offered seven answers in the first survey and two in the second. More in `LIMITS.md`.
- No cause is measured.

## Sources
- **Teachers in 1998 and 2010:** Daphna Bassok, Scott Latham and Anna Rorem, "Is Kindergarten the New First Grade?", AERA Open 1(4), January 2016: https://files.eric.ed.gov/fulltext/EJ1194581.pdf
- **The questions:** National Center for Education Statistics, teacher questionnaires: https://nces.ed.gov/ecls/kinderinstruments.asp and https://nces.ed.gov/ecls/instruments2011.asp
- **Full day, 1970:** Census Bureau, Current Population Reports P-20 No. 222, June 28, 1971, table 6, p. 24: https://files.eric.ed.gov/fulltext/ED056385.pdf
- **Full day, 2024:** Census Bureau, table 3, May 26, 2026: https://www2.census.gov/programs-surveys/demo/tables/school-enrollment/2024/2024-cps/enroll03_2024.xlsx
- **Reading scores:** https://nces.ed.gov/nationsreportcard/subject/publications/stt2024/pdf/2024220NP4.pdf and https://nces.ed.gov/nationsreportcard/subject/publications/stt2015/pdf/2016008NP4.pdf
- **Laws:** https://www.govinfo.gov/content/pkg/PLAW-107publ110/html/PLAW-107publ110.htm , https://gc.nh.gov/rsa/html/XV/193-E/193-E-2-a.htm , https://www.cga.ct.gov/2023/act/Pa/pdf/2023PA-00159-R00HB-06880-PA.PDF

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` reads `sources/` again and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: table 3 on page 9 of the paper has the play corner and the sand table, table 1 on page 6 the reading, appendix A4 on page 18 the dinosaurs.
