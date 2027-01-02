# A city that had to sue its own schools: 53,000 children on a screen, 15,800 in class, San Francisco, February 2021

**In February 2021 all 108 schools of San Francisco's public school district, with 53,000 children, were teaching online only. In the same city, 15,800 children were learning in person in 114 other schools: private, church and charter. On February 3 the city sued its own school board. On March 25 a judge said no. The youngest public school children started going back on April 12. Graduating seniors got their turn on May 14, one day before the deadline for the state's money, for one or two days a week. On May 25 the state's school chief held that money back.**

![265 squares for 53,000 children learning on a screen, 79 squares for 15,800 children learning in class; below, the city's lawyer on the open schools: "Less than five cases of in-school transmission have been reported"](CARD.png)

## The count

| San Francisco, February 2021 | Schools | Children | Of these children |
|---|---|---|---|
| **Public schools of the district, online only** | **108** | **53,000** | **77.0%** |
| Private, parochial and public charter schools, in person | 114 | 15,800 | 23.0% |
| Together | 222 | 68,800 | 100% |

One square on the card is 200 children. The numbers are CalMatters' count from the map that the State of California published on February 12, 2021.

**Other papers have other numbers for the same children.** The city's lawyer spoke of 54,000 public school children, the Associated Press of 52,000, and the district of over 56,000 with its preschools. For the open schools the lawsuit has 15,831. The card and the post use one source for both groups.

## The days

| Day | What happened |
|---|---|
| March 2020 | San Francisco's public schools stop teaching in person |
| October 30, 2020 | Governor Gavin Newsom says of his four children, who go to a private school: "They're phasing back into school". The family lived near Sacramento, and the public schools of that district were to open on January 5 |
| February 3, 2021 | The city sues its school board, the district and the superintendent |
| February 7 | The district and its unions announce a first agreement on safety terms |
| February 11 | The city asks the court for an emergency order |
| March 25 | The judge says no |
| April 12 | The first public schools reopen, for the youngest: 36 that week, 113 by the end of April |
| May 14 | Graduating seniors get their turn |
| May 15 | Last day to qualify for the state's money |
| May 25 | The state's school chief holds the money back |
| August 16 | The day set for the full return of all students |

![A line of eight dates from March 2020 to May 25, 2021: schools go online, the governor's children start going back, the city sues, a judge says no, the youngest start going back, the seniors' turn, the deadline, the money held back](CARD_2.png)

## Who held it up, and what they wanted

- **The state.** Middle and high schools were "not allowed to reopen unless their counties reach the red tier", which meant fewer than 7 positive cases for 100,000 residents. Elementary schools had a looser line, 25.
- **The district and its unions.** City health officials had allowed schools to reopen since September 2020, by the Associated Press, "but the district and teachers unions have not been able to finalize a deal". Under the terms of February 7, 2021, children would return in the red tier "if vaccines are made available to staff", or in the next lower tier, orange, without vaccines.
- **The teachers' union of the whole state.** E. Toby Boyd, president of the California Teachers Association, on January 28, 2021: "The virus is in charge right now and it does not own a calendar."
- **The district,** by its spokeswoman: "We wholeheartedly agree that students are better served with in-person learning". She said that it was eager for the city to make vaccines available to its staff.

The mayor does not run the public schools of San Francisco. An elected board of seven members does. That is why the city had to go to court.

## What the city told the court

The city's lawyer said that no state or local health official required remote learning at the time, that vaccinations were "not a prerequisite", and that fewer than five cases of in-school transmission had been reported in the schools that were open. One mother told the court that she had found her daughter "curled up in a fetal position, crying, next to her laptop at 11 a.m."

## Why the judge said no

Judge Ethan Schulman saw "no purpose" in "ordering the District what it has already committed to do": the youngest were due back from April 12. The new state law encouraged districts to open and did not require it. Running the schools was the board's job and not a judge's. He added: "There can be no doubt as to the adverse effects of the past year on learning, particularly for students from our neediest and most vulnerable communities".

## The seniors and the state's money

California offered its districts $2 billion for reopening. A district had to bring back its elementary grades and at least one grade of middle or high school by May 15, 2021. San Francisco's plan for its seniors would "just barely qualify the city for $12 million", Mission Local wrote. The offer was likely one or two days a week, mostly supervision and often not at the student's own school. Of some 4,000 seniors, 565 were to come back. The lawmaker behind the money said that the plan "definitely doesn't meet the spirit of the law".

On May 25 State Superintendent Tony Thurmond wrote that the district's case for "offering only one day of instruction to one grade level does not appear to be supported by any factual determinations". The money was withheld at least until the district could show that it had met the law.

## What a closed school did to children

Four researchers followed 185,735 privately insured children in 24 California counties from March 2020 to June 2021. When a school opened, the share of its children with a mental health diagnosis in a month fell by 1.2 percentage points against schools that stayed shut. That is 12 children in every 1,000. It helped girls most. Harvard's release gives the ninth month after the opening.

## What the other side says

- **It was before the vaccine.** Teachers and school staff were asked to go into rooms full of children before they had been offered a shot.
- **A public district is bigger.** "Bringing students back to school in a large public school district is very complex and requires partnership", the district said.
- **The lawsuit was a show.** The superintendent called it "nothing but a superficial distraction from the work to safely return San Francisco's public school students to in-person learning".

## What speaks against a big reading

- **The two groups are not alike.** Private schools are smaller and could choose. Nothing here measures how safe a public school would have been.
- **The governor did not run San Francisco's schools.** His state made the rules on case numbers, and the district, its board and its unions made the decision inside them.
- **The study is not about San Francisco,** and its children had private insurance. Diagnoses rose over the whole period, from 2.8% to 3.5%; they rose less where schools opened. The number for girls says that shut schools made things worse, and nothing about the years before.
- **Many families were not ready to go back.** The district expected over 20,000 children in person by the end of April 2021.

More in `LIMITS.md`.

## Files and how to check

- `sources/counts.tsv`, `sources/other_counts.tsv`, `sources/dates.tsv`: the numbers and days, each with its address.
- `sources/quotations.tsv`: each quotation with its speaker, day and address.
- `python3 build/count.py --check` counts again and stops if a table differs. `python3 build/draw.py` draws both cards (needs Pillow).
- `sources.tsv`: all the sources, with the checksum of the page that was read.

## Sources

1. CBS Sacramento and Associated Press, October 30, 2020: https://www.cbsnews.com/sacramento/news/newsom-says-his-kids-have-returned-to-in-person-classes/
2. CalMatters, February 12, 2021: https://calmatters.org/education/2021/02/california-school-reopening-divide-public-private/
3. San Francisco City Attorney, February 9, 2021: https://www.prnewswire.com/news-releases/herrera-expands-lawsuit-adds-constitutional-violations-against-sf-school-district-301225297.html
4. Associated Press, February 11, 2021: https://unb.com.bd/category/world/san-francisco-sues-schools-cites-high-of-suicidal-students/64762
5. CFT and United Educators of San Francisco, February 7, 2021: https://www.cft.org/news-release/cft-president-jeff-freitas-hails-tentative-agreement-between-unions-and-sfusd-safety
6. San Francisco Unified School District, February 7, 2021, the same terms: https://www.sfusd.edu/about/news/current-news/sfusd-unions-reach-tentative-agreement-health-and-safety-standards-person-learning
7. California Teachers Association, January 28, 2021: https://www.cta.org/press-release/california-educators-call-for-aggressive-statewide-plan-to-limit-transmission-of-covid-19-virus-over-next-100-days
8. KQED on the ruling, March 26, 2021: https://www.kqed.org/news/11866664/sf-judge-wont-order-sfusd-to-reopen-in-person
9. San Francisco Unified School District on the ruling, March 25, 2021: https://www.sfusd.edu/about-sfusd/sfusd-news/press-releases/2021-03-25-superintendent-statement-regarding-court-decision-affirming-sfusds-plans-person-learning
10. CalMatters on the state's money, March 1, 2021: https://calmatters.org/health/coronavirus/2021/03/newsom-lawmakers-schools-reopen/
11. Mission Local, May 10, 2021: https://missionlocal.org/2021/05/sfusd-seniors-will-return-to-school-but-perhaps-for-only-three-days/
12. KQED on the seniors, May 12, 2021: https://www.kqed.org/news/11873384/a-lot-of-people-are-unhappy-about-sfusd-plan-to-bring-high-school-seniors-back-to-class
13. KTVU, May 14, 2021: https://www.ktvu.com/news/san-francisco-high-schoolers-a-no-show-for-first-day-of-in-person-learning
14. KTVU, May 25, 2021: https://www.ktvu.com/news/state-officials-withhold-funds-from-sfusd-for-noncompliance-full-return-to-in-person-learning-aug-16
15. Ozluk, Romine, Sylwestrzak and Hamad, Epidemiology, March 2026: https://doi.org/10.1097/EDE.0000000000001930
16. Harvard T.H. Chan School of Public Health, December 2025: https://hsph.harvard.edu/news/school-reopening-during-covid-19-pandemic-associated-with-improvement-in-childrens-mental-health
17. Just the News, October 31, 2020, on the public schools where the governor lives: https://justthenews.com/politics-policy/education/california-governor-sends-his-children-private-school-local-public
