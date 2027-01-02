# Title IX says no school must favor one sex to even out numbers. James Madison University cut seven men's teams to match them.

**In the fall of 2006 men were 39% of the students at James Madison University in Virginia and 49.3% of its athletes. Its board voted to end seven of 13 men's teams and three of 15 women's teams "to be in compliance with the proportionality test of Title IX." Since 1972 the law itself has said that nothing in its ban requires a school to grant "preferential or disparate treatment to the members of one sex on account of an imbalance".**

![A passage of Title IX with the words "preferential or disparate treatment to the members of one sex on account of an imbalance" marked, above two numbers from James Madison University: 39% of the students were men, and seven men's teams were voted out](CARD.png)

Title IX is the federal law of June 23, 1972 against sex discrimination in schools that take federal money.

## James Madison University

| | Men | Women |
|---|---:|---:|
| Students, fall 2006 | 39% | 61% |
| Athletes, fall 2006 | 49.3% | 50.7% |
| Athletes under the plan | 39% | 61% |
| Teams before | 13 | 15 |
| Ended on July 1, 2007 | 7 | 3 |
| Teams after | 6 | 12 |

- Men lost archery, cross country, gymnastics, indoor track, outdoor track, swimming and wrestling.
- Women lost archery, fencing and gymnastics.
- 144 athletes were on the ten teams. Eight of them had scholarships, $13,500 together.
- A group of athletes, coaches and fans sued the university and the Education Department. It lost in the district court and, on March 8, 2011, in the appeals court.

![All 13 men's teams and 15 women's teams of James Madison University in 2006, with the seven and the three that ended crossed out](CARD_2.png)

## Five scenes, 1976 to 2006

| When | What | Who ended or settled it |
|---|---|---|
| 1976 | A federal rule "is forcing the Wethersfield, Conn., sixth grade boys' choir to disband because only boys can participate" (United Press International). The choir was begun to get boys into a music program "ordinarily dominated by girls" | The department reviewed its rule. See `LIMITS.md` for the headline of April 1977 |
| 1976 | The federal civil rights office told the schools of Scottsdale, Arizona, that father-son and mother-daughter breakfasts broke the rule | President Ford ordered a review. The Senate voted 88 to 0 on August 26. The exception has been in the law since October 12, 1976 |
| 1993 | The University of Illinois, short of money for sports, ended men's swimming, men's fencing, men's diving and women's diving. It kept women's swimming because its lawyers saw a risk under Title IX | The swimmers lost in the appeals court in 1994 |
| 1996 | The wrestlers of California State University, Bakersfield, finished third in the nation with a limit of 27 men. For 1996-97 the limit was 25 | A district judge stopped further cuts. The appeals court reversed that on December 15, 1999 |
| 2006 | James Madison University voted to end ten teams | The appeals court let it stand in 2011 |

Every sentence quoted here, with its page and address: `tables/the_sentences.tsv`.

## The count

In December 1979 the Department of Health, Education and Welfare published a test for college teams. A college passes in any one of three ways:

1. the places on its teams match the shares of men and women among its students;
2. it can show a history of adding teams for the sex that has fewer places;
3. it can show that the interests of that sex are already met.

The Seventh Circuit called the first way a "safe harbor". The Ninth Circuit wrote in 1999 that a college may reach it "by increasing athletic opportunities for the underrepresented gender (women in this case) or by decreasing athletic opportunities for the overrepresented gender (men in this case)."

## Who is behind in college

| Undergraduates in America | Men | All | Men's share |
|---|---:|---:|---:|
| Fall 2006 | 6,511,198 | 15,179,591 | 42.9% |
| Fall 2023 | 6,803,821 | 15,826,710 | 43.0% |
| Fall 2024, provisional | 7,040,237 | 16,385,717 | 43.0% |

## What the other side says

- Before Title IX women were 15% of college athletes. By 1998 they were 37%. A court called the law at least partly responsible for that.
- No college had to cut. The test has two other ways, and a college can add women's teams instead. James Madison University ruled out adding teams.
- The Education Department wrote in 1996 that colleges don't have to cap or end men's places, and in 2003 that ending men's teams is a "disfavored practice".
- The appeals courts read the same sentence of the law and found no conflict: it says that favoring one sex isn't required, not that it is forbidden, and its second half lets such numbers count as evidence.

## What speaks against a big reading

Three women's teams ended at James Madison University, too. Football, which the university kept, fills many men's places. Illinois cut teams to save money, and men were still 76.6% of its athletes against 56% of its students. The Bakersfield limit came from the settlement of a suit under a state law. These are five cases, not a count of all colleges. More in `LIMITS.md`.

## Sources

Addresses, days and checksums: `sources.tsv`.

## How to check

`python3 build/count.py --check` counts everything again and stops on any changed number. Save the papers under any name and run `python3 build/count.py --check jmu=FILE nces=FILE law=FILE` (keys as in `sources.tsv`): it looks up every quotation in them. The machine-read text of the Congressional Record mixes its three columns; for quotations 7 to 9 take the text column by column, or read the page. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
