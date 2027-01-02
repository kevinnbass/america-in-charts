# Asked their job at 30, three of 1,962 girls said raising children

**In 2022, 1,962 American girls of 15 answered the question what job they expect to have when they are about 30. Three said raising children and keeping house. Of 1,891 American boys, none did.**

![1,962 dots, one for each American girl of 15 who answered in 2022; three are colored, for those who said raising children and keeping house](CARD.png)

| Answer of American 15-year-olds, 2022 | Girls | Boys |
|---|---|---|
| Doctor | 244 | 70 |
| Nurse | 160 | 14 |
| Lawyer | 100 | 40 |
| Veterinarian | 73 | 16 |
| Raising children and keeping house | 3 | 0 |
| Don't know | 139 | 185 |
| Too vague to sort | 163 | 238 |
| All who answered | 1,962 | 1,891 |

Only some answers are shown, so the rows don't add up to the last one. Every answer code is in `sources/pisa_usa_answer_codes.tsv`.

## What it means
The question reads: "What kind of job do you expect to have when you are about 30 years old?" Students type the answer, and coders sort it. It asks for a job. A girl who wants children and a job names the job. The number says how rarely girls name raising children as their work. It doesn't say how many want children.

## Girls in other countries, 2022
| Country | Girls who answered | Said raising children and keeping house |
|---|---|---|
| United States | 1,962 | 3 |
| United Kingdom | 4,650 | 0 |
| Norway | 2,533 | 0 |
| Denmark | 1,930 | 0 |
| France | 2,532 | 1 |
| Germany | 1,920 | 1 |
| South Korea | 2,837 | 7 |
| Israel | 2,863 | 20 |
| Japan | 2,596 | 28 |

In 13 of the 80 countries and regions in the file, no girl gave this answer. All 80 are in `sources/pisa2022_every_country.tsv`.

## It was the answer of 13 in 100 girls in 1976
![Share of American girls in the last year of high school who expected to be a full-time homemaker or housewife at 30: 13.2% in 1976, 11.7, 10.7, 8.4 and 7.9% in 1977 to 1980, 2.3% in 1989-1999 and 1.7% in 2000-2009](CARD_2.png)

This is a different survey, Monitoring the Future, of American high school seniors. Its question was: "What kind of work do you think you will be doing when you are 30 years old?" Students picked from a printed list, and "Full-time homemaker or housewife" was on it.

| School years | Girls who picked it |
|---|---|
| 1976 | 13.2% |
| 1977 | 11.7% |
| 1978 | 10.7% |
| 1979 | 8.4% |
| 1980 | 7.9% |
| 1976-1988 | 6.8% |
| 1989-1999 | 2.3% |
| 2000-2009 | 1.7% |

The last three rows are averages of several years. The first of them includes the five single years above it.

## The school study in earlier years
| Year | American girls who answered | Said raising children and keeping house |
|---|---|---|
| 2000 | 1,642 | 7 |
| 2006 | 2,627 | 10 |
| 2015 | 2,748 | 2 |
| 2022 | 1,962 | 3 |

## What the other side says
Girls have more choices than in 1976, and naming a profession is a sign of that. A woman with a job can raise children too, and most answers leave room for both.

## What speaks against a big reading
- The question asks for a job, so it can't count the girls who want children.
- The fall was over long before 2022. In this school study the answer was already rare in 2000: 7 of 1,642 girls.
- The two surveys can't be joined into one line. One has girls of 15 who type an answer, the other has high school seniors who pick from a list.
- This answer doesn't follow births. Girls in Japan and South Korea gave it more often than girls in America.
- Three is a small number. In another sample it could as well be one or eight. More in `LIMITS.md`.

## Sources
- **The answers of 2022:** OECD, PISA 2022 student questionnaire data file: https://webfs.oecd.org/pisa2022/STU_QQQ_SAS.zip
- **The question of 2022:** National Center for Education Statistics, item ST329: https://nces.ed.gov/surveys/pisa/pisa2022/questionnaires/P22_StuQ-USA.html
- **1976 to 1980:** Herzog and Bachman, Sex Role Attitudes among High School Seniors, July 1981, Table 5-1.6: https://files.eric.ed.gov/fulltext/ED221814.pdf
- **1976 to 2009:** Fortin, Oreopoulos and Phipps, Leaving Boys Behind, March 2013, Table 1: https://economics.yale.edu/sites/default/files/fortin-121108.pdf
- **2000, 2006, 2015:** National Center for Education Statistics, American public-use files of the school study.

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` adds up the answer codes in `sources/` again and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: in the OECD file, take CNT = USA and ST004D01T = 1 (girls), leave out OCOD3 from 9995 to 9999, and count 9701.
