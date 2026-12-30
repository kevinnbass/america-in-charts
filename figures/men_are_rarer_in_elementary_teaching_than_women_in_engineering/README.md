# Men are rarer in elementary teaching than women in engineering

Men are 10.7% of the teachers in America's public elementary schools. Women earn 23.0% of the bachelor's degrees in engineering. In 1971 it was 15.6% men and 0.8% women.

![Two lines, 1960 to 2021. Women's share of engineering degrees rises from 0.4 to 23 percent. Men's share of elementary school teachers goes from 14 percent in 1961 to 16 in 1971 and 11 in 2021](CARD.png)

| School year ending | Men, elementary teachers | Men, secondary teachers | Men, all public school teachers | Women, engineering degrees |
|---|---:|---:|---:|---:|
| 1961 | 14.2% | 52.6% | 29.3% | 0.4% |
| 1971 | 15.6% | 53.7% | 32.7% | 0.8% |
| 1988 | 12.4% | 47.0% | 29.5% | 14.0% |
| 1994 | 11.7% | 43.9% | 27.2% | 14.9% |
| 2000 | 11.5% | 40.6% | 25.1% | 18.6% |
| 2016 | 10.7% | 35.9% | 23.2% | 19.7% |
| 2018 | 11.3% | 35.8% | 23.5% | 21.0% |
| 2021 | 10.7% | 35.7% | 23.2% | 23.0% |

Every year: `tables/1_men_among_public_school_teachers_by_level_1961_2021.tsv` and `tables/2_women_among_engineering_bachelors_degrees_1950_2021.tsv`.

## The same comparison in two other ways
| | Men in teaching | Women in engineering |
|---|---:|---:|
| Bachelor's degrees, 2024 (elementary education; engineering) | 7.0% | 24.4% |
| People at work | 10.7% of elementary teachers, 2021 | 15.5% of engineers, 2025 |

In 2025 men were 2.6% of preschool and kindergarten teachers, 20.0% of elementary and middle school teachers together, and 42.9% of secondary school teachers in the Census survey.

## Do the schools turn men away?
In 2012 the economist Peter Hinrichs sent 6,000 made-up resumes to schools across the country, half with a man's name. At elementary schools 5.0% of the men's and 4.4% of the women's got a positive answer. The difference is within chance. Private schools leaned toward women by about two points.

The gap starts in college: men earned 7% of the bachelor's degrees in elementary education in 2022.

## What Congress did
- **December 12, 1980**, for women in science: the Science and Technology Equal Opportunities Act let the National Science Foundation pay for fellowships, research grants and visiting professorships for women. Women had earned 9.4% of that year's engineering degrees.
- **July 16, 2026**, for men in teaching: S. 5029 would have teacher residency programs give priority to people "underrepresented in the teaching profession, including men". It went to the Senate education committee the same day. The House has the same bill, H.R. 9765, also in committee.

## All public school teachers since 1870
Men were 39% in 1870, 14% in 1920, 34% in 1976 and 23% in 2021. The share has fallen, risen and fallen again: `tables/4_men_among_all_public_school_teachers_1870_1991.tsv`.

## Sources
- Teachers by sex and level, 2000 to 2021: National Center for Education Statistics, Digest, table 209.22: https://nces.ed.gov/programs/digest/d22/tables/dt22_209.22.asp and https://nces.ed.gov/programs/digest/d21/tables/dt21_209.22.asp
- 1994: "America's Teachers: Profile of a Profession, 1993-94", table A2.6: https://files.eric.ed.gov/fulltext/ED410225.pdf
- 1988: "America's Teachers: Profile of a Profession", table 2.3: https://nces.ed.gov/pubs93/93025.pdf
- 1961 to 1971: National Education Association, "Estimates of School Statistics, 1970-71", page 14: https://files.eric.ed.gov/fulltext/ED052512.pdf
- Engineering degrees: Digest, table 325.45: https://nces.ed.gov/programs/digest/d22/tables/dt22_325.45.asp
- Degrees by field, 2022: Digest, table 318.30: https://nces.ed.gov/programs/digest/d23/tables/dt23_318.30.asp
- People at work: Census Bureau, American Community Survey, tables B24115 and B24116: https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b24115.dat
- The resumes: Peter Hinrichs, Federal Reserve Bank of Cleveland, working paper 14-36, table 6: https://www.clevelandfed.org/-/media/project/clevelandfedtenant/clevelandfedsite/publications/working-papers/2014/wp1436.pdf
- The law of 1980, 94 Stat. 3010: https://www.govinfo.gov/content/pkg/STATUTE-94/pdf/STATUTE-94-Pg3007.pdf
- The bill of 2026: https://www.govinfo.gov/content/pkg/BILLS-119s5029is/html/BILLS-119s5029is.htm
- Teachers since 1870: "120 Years of American Education", table 14: https://nces.ed.gov/pubs93/93442.pdf

Day opened and checksum of each: `sources.tsv`.

## Check it
```
python3 build/count.py --check
python3 build/count.py --papers FOLDER --check
sha256sum -c MANIFEST.sha256
```
The first line tests this page against the tables. The second counts everything again from the saved papers (names in `sources.tsv`). `python3 build/draw.py` draws the card (needs Pillow).

## What speaks against a big reading
- Women's share of engineering degrees was already climbing before the 1980 law: 0.8% in 1971, 9.4% in 1980. Nothing here shows that the law caused the rise.
- The card sets teachers at work beside new graduates. Among working engineers women are 15.5%, still more than men in elementary teaching.
- Men were never many in elementary schools in these years. The highest share in the table is 15.6%.
- Women are still fewer than 1 in 4 engineering graduates.

More: [LIMITS.md](LIMITS.md).
