# In Los Angeles a fifth grade class is set at 26 or 31.5 children, by the race of the neighbors

**The Los Angeles school district counts the students who live in each school's area by race. If more than 70 percent are Hispanic, Black, Asian or other non-white, the school gets smaller classes from grade 4 to grade 10: 26 students on average instead of 31.5, and at most 29 instead of 35. Up to third grade both kinds of schools have the same classes. These are the numbers of the district's own table for 2024-2025. The rule goes back to a court order of 1981 against segregation. About 90 percent of the schools now count as non-white.**

![Two bars from zero: a fifth grade class is set at 26 children on average where more than 70 percent of the area's students are non-white, and at 31.5 where the share is lower; below, the district's own table with the two rows marked](CARD.png)

![783 squares, one a school: 701 count as non-white and get the smaller classes, 82 don't](CARD_2.png)

## The numbers

| Grades | Average class, more than 70 percent non-white | Average class, lower share | Largest class, more than 70 percent | Largest class, lower share |
|---|---|---|---|---|
| Up to 3 | 23 | 23 | 26 | 26 |
| 4 to 5 (6) | 26 | 31.5 | 29 | 35 |
| (6) 7 to 8, academic classes | 26 | 31.5 | 29 | 35 |
| 9 to 10, academic classes | 26 | 31.5 | 29 | 35 |

| Schools, kindergarten to grade 12 | Number | Percent |
|---|---|---|
| Count as non-white | 701 | 89.5 |
| The others | 82 | 10.5 |

| White students in the district | Percent |
|---|---|
| 1968 | 53.6 |
| October 1980 | 23.7 |
| 2024-25, charter schools included | 9.7 |
| 2024-25, without charter schools | 7.6 |

## What it means

The area counts, not the child. A white child at a school that counts as non-white gets the smaller class, too. A Hispanic, Black or Asian child at one of the 82 other schools gets the bigger one. An area where two in three students are non-white is below the line of 70 percent, so its school is among the 82.

## Where it comes from

In 1963 students sued over segregated schools. In 1970 a court found that the schools were substantially segregated. On September 10, 1981, the Superior Court in Los Angeles approved the district's plan and changed it. One change was the class size: in predominantly Hispanic, Black, or Asian and other schools it "must be maintained at 27:1 or less in order to enrich the opportunities for students". The district had proposed 29.5 to 1.

The same order says: "All facts material to the case have changed since the case was filed in 1963."

In 2008 the California Court of Appeal held that the order had never been reversed and "remains in effect".

## The lawsuit

In January 2026 a private group, the 1776 Project Foundation, sued the district in federal court. The United States joined as a plaintiff; its complaint was filed on April 30, 2026. It says that the plan "carries on with no end in sight". The district and the American Civil Liberties Union asked the judge to dismiss the case. By the ACLU's page of November 13, 2026, the decision was still open.

## What the other side says

- **It was made to help children in segregated schools.** The courts had found that mostly non-white schools were overcrowded and worse equipped. The district's plan of 1981 says that smaller classes leave more time for each student.
- **The district must do it.** It "did not adopt these programs voluntarily, nor is it free to simply stop these programs today", it told the court.
- **The rule looks at schools, not at children.** "A white student enrolled at a PHBAO school would receive the same reduced class sizes". PHBAO is the district's word for these schools: predominantly Hispanic, Black, Asian or other non-Anglo.
- **Families can choose.** By California law parents may ask for a place at another school of the district.
- **There is a way to end it.** "State courts can and do modify desegregation orders based on changed circumstances", the district says. It names Stockton, where such an order was lifted after 34 years, and San Diego, where one was changed. It also says that "no one has requested such reconsideration".
- **The need is still there, the district says.** By the state's scores for 2018, which it cites, white students met the standards in English and mathematics and Hispanic and Black students did not.

## What speaks against a big reading

- **The averages are the district's standard for staffing**, not a count of the children in each room. The district says that many students at the other schools can have classes as small.
- **Only grades 4 to 10 differ in the table.** Up to third grade both are at 23.
- **About one school in ten is on the side with the bigger classes.**
- **No court has ruled on whether the rule is allowed today.** That is what the lawsuit is about.

More in `LIMITS.md`.

## Files and how to check

- `tables/`: the class sizes, the schools, the white students and the quotations. `sources/`: what they are made from, with the picture of the district's table and the state's 1,001 schools.
- `python3 build/count.py --check` counts again and stops on one changed digit.
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. Complaint of the United States, 2:26-cv-00548, Central District of California, document 29, April 30, 2026: https://assets.aclu.org/live/uploads/2026/11/29-USA-Complaint-in-Intervention-for-DR-and-IR.pdf
2. Complaint of the 1776 Project Foundation, document 1, January 20, 2026: https://assets.aclu.org/live/uploads/2026/11/01-Complaint.pdf
3. Superior Court of California, County of Los Angeles, order in No. 822 854, September 10, 1981: https://assets.aclu.org/live/uploads/2026/11/47-2-Exhibit-B-Court-Order.pdf
4. Los Angeles Unified School District, Plan for Desegregation, June 30, 1981, class size on pages 165 and 166: https://assets.aclu.org/live/uploads/2026/11/47-3-Exhibit-C-Plan-for-Deseg.pdf
5. The district's motion to dismiss, document 48, June 22, 2026: https://assets.aclu.org/live/uploads/2026/11/48-Notice-and-Memo-on-Motion-to-Dismiss.pdf
6. The district's reply, document 75, September 4, 2026: https://assets.aclu.org/live/uploads/2026/11/75-Defendants-Reply-In-Support-of-MTD.pdf
7. California Department of Education, California Public Schools 2024-25: https://gis.data.ca.gov/api/download/v1/items/586424d4a1964277a2e0b73191da51bb/csv?layers=0
8. American Civil Liberties Union, case page, November 13, 2026: https://www.aclu.org/cases/1776-project-foundation-u-s-v-carvalho-et-al
9. American Civil Rights Foundation v. Los Angeles Unified School District, 169 Cal. App. 4th 436, December 19, 2008: https://www.courtlistener.com/opinion/2248455/
