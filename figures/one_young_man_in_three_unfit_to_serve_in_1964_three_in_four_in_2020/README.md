# One young man in three was unfit to serve in 1964, and about three in four in 2020

**In 1964 a President's task force said that one third of the young men turning 18 would be found unqualified for military service if all of them were examined. In 2020 the Defense Department estimated that 25% of young men from 17 to 24 could have enlisted without a waiver, so about 75% could not. These are two yardsticks, not one series.**

![Two rows of twelve men: four of twelve colored for 1964, nine of twelve colored for 2020](CARD.png)

| Year | Who | By which rules | Unfit | Where it stands |
|---|---|---|---|---|
| 1964 | every young man turning 18 | the draft, if all had been examined | about one third | "One-Third of a Nation", pages 1, 2 and 11 |
| 2020 | young men from 17 to 24 | volunteers, without a waiver | 75% (100 minus 25) | study for 2020, slide 10 |
| 2020 | young women from 17 to 24 | volunteers, without a waiver | 79% (100 minus 21) | study for 2020, slide 10 |

## What it means
On September 30, 1963, President Kennedy called the rejections "an indictment and an ominous warning" and gave a task force until January 1, 1964 to write a plan. Its members were the Secretaries of Labor, Defense, and Health, Education and Welfare and the Director of Selective Service, who ran the draft.

The task force had 2,500 young men interviewed who had recently been turned down because they failed the written test, or because a local draft board found that they had very little schooling or couldn't read or write English. Four out of five had dropped out of school. 31% had no job. Over half of their fathers had never finished the eighth grade. Almost a third came from broken homes. The report says that the most important single fact is that a large proportion of them were "the children of poverty". More than four out of five were willing to take job training. Most of these were willing to leave home for it, and 95 to 98% of those who would leave home were willing to live in a camp.

The report asked for a nationwide, voluntary program: examine men soon after they register at 18, tell the rejected why, and send them on to medical care, schooling or job training.

## What kept young people out in 2020
![Bars for young men in 2020: drug or alcohol abuse 36 percent, overweight 34, medical or physical 29, mental health 17, aptitude test 9, conduct 7, dependents 4](CARD_2.png)

| Reason, alone or with others | Young men | Young women |
|---|---|---|
| Drug or alcohol abuse | 36% | 28% |
| Overweight | 34% | 37% |
| Medical or physical | 29% | 37% |
| Mental health | 17% | 32% |
| Aptitude test | 9% | 9% |
| Conduct | 7% | 4% |
| Dependents | 4% | 7% |

The reasons overlap. Of all young people, 44% were out for more than one reason, and 11% for weight alone.

| Could have enlisted without a waiver | 2013 | 2020 |
|---|---|---|
| Young men | 29% | 25% |
| Young women | 29% | 21% |
| All | 29% | 23% |

Young women fared worse in 2020 and lost more ground since 2013.

## What the Army did
In July 2022 the Army opened the Future Soldier Preparatory Course for recruits who are somewhat over the limit on body fat or somewhat under on the entrance test. It lasts three weeks and can be repeated for up to 90 days. In the budget year 2024 about 22,600 people took it, and its people made up about a quarter of the new enlisted soldiers. By January 2025 about 32,000 had graduated and gone on to basic training. The Army told Congress that 94.8% graduated from the fitness course and 92.2% from the academic one. An Army general wrote to a House subcommittee in 2026 that it had helped more than 50,000 young men and women. In December 2026 the head of Army recruiting gave a success rate of 90% and said that recruits who came in about five points short gained 20 points on average.

## What the other side says
- **"The rules are stricter now."** In part. The task force itself says that rejections rose after the test was tightened in May 1963. But the Defense Department compared 2013 with 2020, and the share that qualified fell in those seven years. Over the same years weight and mental health ruled out more young people: weight went from 31% to 35%, mental health from 15% to 25%. The department puts the second down to more distress and also to more treatment.
- **"Many get a waiver."** Yes. The 75% are those who would need one or could not serve at all.
- **"Washington does care."** Executive Order 14212 of February 13, 2025 set up a commission on the health of children. It says: "Seventy-seven percent of young adults do not qualify for the military based in large part on their health scores." The study gives 77% for men and women together.
- **"The Army's course has problems."** The Pentagon's inspector general found in February 2025 that trainees in the fitness course did not consistently get required medical services, and in May 2025 that the Army had wrongly used the new test scores to put recruits in a higher category. The Army disagreed with several of the findings on the fitness course. In October 2025 it said that a recruit can take one of the two courses, not both.

## What speaks against a big reading
- The two numbers can't be drawn as one line. The ages, the rules and the method differ.
- No one examined three in four young men in 2020. It is an estimate from national surveys.
- About half of the men rejected in the early 1960s failed on health, and some of them had conditions that no doctor could mend.
- The interviews of 1963 cover men who were turned down over the written test or their schooling, not those who had failed on health.
- More in `LIMITS.md`.

## Sources
- **The report of 1964:** The President's Task Force on Manpower Conservation, "One-Third of a Nation: A Report on Young Men Found Unqualified for Military Service", January 1, 1964: https://files.eric.ed.gov/fulltext/ED021045.pdf
- **The study for 2020:** U.S. Department of Defense, "FY20 Qualified Military Available: Key Findings", April 2022, cleared for publication March 22, 2023, in the copy of the A-Mark Foundation: https://amarkfoundation.org/wp-content/uploads/2023/07/DOD-QMA-2020-Brief-PUBLIC.pdf
- **The course:** Congressional Research Service, R48793, January 13, 2026: https://www.everycrsreport.com/files/2026-01-13_R48793_09b946112aa35702284658f68b17518cfdeed405.pdf
- **The course in 2026:** Lt. Gen. Brian Eifler, written statement to the House Armed Services subcommittee on military personnel: https://armedservices.house.gov/uploadedfiles/written_statement_-_ltg_brian_eifler.pdf and Army Times, December 7, 2026: https://www.armytimes.com/news/your-army/2026/12/07/armys-future-soldier-prep-course-here-to-stay-amid-recruiting-boom-general-says/
- **The order of 2025:** Executive Order 14212, 90 FR 9833: https://www.govinfo.gov/content/pkg/FR-2025-02-19/pdf/2025-02871.pdf

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts again from the numbers in `sources/` and stops on any changed digit. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: page 2 of the report of 1964 and page A-1 with Kennedy's words are in `sources/` as pictures, and the briefing for 2020 is there whole; the men are on slides 9 and 10.
