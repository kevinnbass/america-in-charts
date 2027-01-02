# Since 2004, 86 federal grant notices had girls in the title and 16 had boys

**From March 2004 to August 6, 2026, Washington put out 83,337 different grant notices. 86 have the word girl or girls in the title, 16 have boy or boys. Of those 16, 14 call on men and boys to help stop violence, most of it against women and girls. None names how boys do in school. 14 of the 86 name school or science, all from offices that work abroad. And in January 2002 a federal law said that girls "do not take as many mathematics and science courses as boys", two years after the government's own report had said that they take similar ones.**

![86 squares for notices with girls in the title, 16 for notices with boys, 14 of them marked](CARD.png)

## The count

| Titles | Number |
|---|---|
| Grant notices, March 22, 2004 to August 6, 2026 | 83,337 |
| Girl or girls in the title | 86 |
| Boy or boys in the title | 16 |
| Both words | 6 |
| Boys in the title: men and boys against violence | 14 |
| Boys in the title: the other two | HIV prevention in Namibia (2024); Boys & Girls Clubs of America (2015) |
| Girls in the title, from an office that works abroad | 48 |
| Girls in the title, with school or science named in the title | 14 |
| The same, from an office at home | 0 |
| Bills and resolutions in Congress, January 1993 to June 18, 2026 | 219,181 |
| Girl or girls in the title | 303 |
| Boy or boys in the title | 89 |
| Bills since 1999 with girls in the title to bring them into science and math | 19 |
| Bills with boys in the title that name reading or writing | 0 |

Every title is in `tables/grants_with_girls_or_boys.tsv` and `tables/bills.tsv`.

## The law and the report

![The sentence of the law of 2002 above the sentence of the report of 2000](CARD_2.png)

Percent of high school graduates who took the course:

| Course | Boys 1982 | Girls 1982 | Boys 1998 | Girls 1998 |
|---|---|---|---|---|
| Geometry | 47.2 | 47.0 | 73.7 | 77.3 |
| Algebra II | 40.8 | 39.0 | 59.8 | 63.7 |
| Trigonometry | 9.2 | 7.0 | 8.2 | 9.7 |
| Precalculus | 6.5 | 5.9 | 23.0 | 22.9 |
| Calculus | 5.7 | 4.4 | 11.2 | 10.6 |
| Biology | 75.8 | 78.8 | 91.4 | 94.1 |
| Chemistry | 33.5 | 30.9 | 57.1 | 63.5 |
| Physics | 20.2 | 10.5 | 31.7 | 26.2 |

The report calls girls "more likely than males to take biology and chemistry" and "as likely as males to take other mathematics and science courses". In physics the table has boys ahead.

## What happened, in order

- **1974.** Public Law 93-380 finds that education programs "are frequently inequitable as such programs relate to women" and starts a grant program.
- **August 1991.** Three public schools for about 250 boys are to open in Detroit on August 26. On August 15 a federal judge grants a preliminary order against them. The ruling says that the Education Department's Office for Civil Rights "has opined that all male public elementary and secondary school programs violate Title IX". It also says of the judge's own court: "It acknowledges the status of urban males as an 'endangered species.'"
- **July 28, 1994.** Senator Nancy Kassebaum, Republican of Kansas: "boys typically score higher in math and science than girls, that is true, but girls get higher scores in reading and writing. Moreover, more girls go on to college and more receive master's degrees than their male counterparts." And: "I know this is a popular issue with many of my colleagues and it is a difficult one to vote against". The Senate agrees to raise the limit in the bill from $2 million to $5 million. She had said that she wouldn't ask for a recorded vote.
- **October 20, 1994.** The law is signed. It has the $5 million for fiscal year 1995, the sentence on courses, and an order for "a report on the status of educational equity for girls and women in the Nation".
- **March 2000.** The report: "females are now doing as well as or better than males on many of the indicators of educational attainment". Ages 5 to 12, had repeated a grade: 5 percent of girls, 8 percent of boys. Writing in 1996: boys in 11th grade 275 points, girls in 8th grade 276. On jobs: "there are no data to compare this disadvantage with the possible disadvantage faced by males because of their lower reading and writing skills".
- **January 8, 2002.** No Child Left Behind is signed, with the sentence on courses word for word as in 1994, and with an order for another report on girls and women.
- **November 2004.** The next report repeats the sentence on "no data", with "achievement" in place of "skills".
- **2014.** Grant offer RFA-612-14-000003, an estimated $10.4 million, is to "improve reading skills for girls in upper primary school" in two districts of Malawi.
- **December 10, 2015.** Public Law 114-95 strikes the part of the law with the sentence on courses.

## What it means

For years, official papers said both things: girls lagged in math and science scores, boys lagged in reading and writing. Congress made a law, a grant program and two orders for reports for girls and women. Among the grants and bills with boys in the title, none names their reading or their writing.

## What the other side says

- Girls were behind. In 1982 half as many girls as boys took physics. The report of 2000 says: "Nevertheless, women continue to lag behind males in mathematics and science achievement in high school and are less likely to major in these fields in college."
- The law on women's education didn't shut boys out. Section 5615(e): "Nothing in this subpart shall be construed as prohibiting men and boys from participating in any programs or activities assisted with funds under this subpart."
- The judge in Detroit found that the board had no evidence that keeping girls out would help the boys, and wrote that "the educational system is also failing females". The schools could open once girls were let in.

## What speaks against a big reading

- A title isn't a budget. Grants without either word help boys and girls, and money for reading or for poor schools reaches boys, too.
- In 2020 a commission on Black men and boys became law (Public Law 116-156). School performance is one of its subjects.
- Federal grants for fathers exist. Education Department offers to Predominantly Black Institutions list better results for African American males as one allowed use.
- **The notices for schoolgirls are for schoolgirls abroad.** All 14 with girls in the title that name school or science come from offices that work abroad: in Mozambique, Pakistan, South Africa, Liberia, Costa Rica, Malawi and other places. No notice of an office at home with girls in the title names school or science. By this count Washington named neither girls nor boys when it paid for schools in America.
- 48 of the 86 notices with girls come from offices that work abroad. The other 38 are about juvenile justice, trafficking, HIV, violence, safe homes or the Girl Scouts, not school.
- The 19 science bills are mostly the same few bills, filed again in each Congress.
- The program for women and girls was small: $5 million at most in 1995, and that was $4 million less than an earlier limit, by the words of its own sponsor.

More in `LIMITS.md`.

## How to check

- `python3 build/count.py --check` counts the titles again and stops on a change.
- `python3 build/draw.py` draws both cards (needs Pillow).
- `sources/`: the titles, the passages and the course table. `sources.tsv`: address, day and checksum of each source.

## Sources

1. No Child Left Behind Act of 2001, sections 5611, 5615 and 5616: https://www.govinfo.gov/content/pkg/PLAW-107publ110/html/PLAW-107publ110.htm
2. National Center for Education Statistics, "Trends in Educational Equity of Girls & Women", March 2000: https://nces.ed.gov/pubs2000/2000030.pdf
3. National Center for Education Statistics, "Trends in Educational Equity of Girls & Women: 2004", November 2004: https://nces.ed.gov/pubs2005/2005016.pdf
4. Improving America's Schools Act of 1994, sections 5201 to 5208: https://www.govinfo.gov/content/pkg/BILLS-103hr6enr/html/BILLS-103hr6enr.htm
5. Congressional Record, Senate, July 28, 1994: https://www.govinfo.gov/content/pkg/CREC-1994-07-28/html/CREC-1994-07-28-pt1-PgS31.htm
6. Garrett v. Board of Education, 775 F. Supp. 1004 (E.D. Mich. 1991): https://www.courtlistener.com/opinion/1555475/garrett-v-board-of-educ-of-school-d-of-detroit/
7. Women's Educational Equity Act of 1974, 88 Stat. 554: https://www.govinfo.gov/content/pkg/STATUTE-88/pdf/STATUTE-88-Pg484.pdf
8. Every Student Succeeds Act, Public Law 114-95: https://www.govinfo.gov/content/pkg/PLAW-114publ95/html/PLAW-114publ95.htm
9. Commission on the Social Status of Black Men and Boys Act, Public Law 116-156: https://www.govinfo.gov/content/pkg/PLAW-116publ156/html/PLAW-116publ156.htm
10. Grants.gov, database extract: https://www.grants.gov/xml-extract
11. Congress.gov, titles of bills and resolutions: https://www.congress.gov/
