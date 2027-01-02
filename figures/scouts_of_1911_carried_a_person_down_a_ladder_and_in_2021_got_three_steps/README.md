# Scouts of 1911 carried a person down a ladder, and in 2021 they got three steps

**In 1911 the Boy Scouts' handbook had this test for the first aid badge: "Carry a person down a ladder." In 2021 the Scouts' chart of tools for service projects let older Scouts use a ladder "limited to the first 3 steps only". Federal rules call it "oppressive child labor" when a 15-year-old runs a lawn mower for an employer. And 1,059,000 American boys of 16 had a driver's license in 1976, against 604,000 in 2024.**

![Two papers of the Boy Scouts of America: in 1911 "Carry a person down a ladder.", in 2021 ladders "limited to the first 3 steps only"](CARD.png)

## The Scouts
| Year | What the paper says | Where |
|---|---|---|
| 1911 | "Carry a person down a ladder." | Handbook, page 33, first aid badge, test 2 |
| 1911 | "Know how to enter burning buildings." | Handbook, page 32, badge called Firemanship, test 2 |
| 1911 | "Make a round trip alone (or with another scout) to a point at least seven miles away, going on foot or rowing boat" | Handbook, pages 17 and 18, First Class, test 4 |
| 2012 | Shovel: shaded for every age. "Wheel cart (1-, 2-, or 4-wheeled)": shaded from 14 on | Age Guidelines for Tool Use, page 1 |
| 2012 | Above 4 feet, age 14 or older: "A 6-foot ladder is permissible" with the maker's recommended practices | the same paper, Working at Heights |
| 2021 | Wheelbarrows: a check mark for Scouts BSA, the program for ages 11 to 17, and for older Scouts. None for Cub Scouts | SAFE Project Tool Use, page 2 |
| 2021 | "Ladders or step stools (limited to the first 3 steps only)": a check mark for older Scouts, Sea Scouts and Venturers alone | the same paper, page 2 |
| 2021 | "All work at any elevation 4 feet or higher is prohibited for any youth." | the same paper, page 1 |

A boy of 1911 could join at twelve. Seven miles out and seven back are at least fourteen. A wheelbarrow is the one-wheeled "wheel cart" of 2012. "Older Scouts" are 13 and done with eighth grade, or 14 and up.

## Work
![The stamp of 1952: a newspaper boy with a bag that says "BUSY BOYS ...BETTER BOYS"](sources/stamp_1952.jpg)

| Year | What the paper says | Where |
|---|---|---|
| 1952 | "BUSY BOYS ...BETTER BOYS" | 3 cent stamp, October 4, 1952 |
| 2010 | The Labor Department adds selling door to door for an employer to the work that is banned at 14 and 15 | 75 FR 28404, May 20, 2010 |
| 2025 | Running "any power-driven machinery, including but not limited to lawn mowers" and "all work requiring the use of ladders, scaffolds, or their substitutes" are on the list of "oppressive child labor" at 14 and 15 | 29 CFR 570.33, edition of July 1, 2025. The federal list of changes, up to date as of December 30, 2026, shows none to this section since |
| 2024 | Newspaper delivery is exempt from the child labor section | 29 U.S.C. 213(d) |

The rule speaks of minors. It covers girls of 14 and 15 just as it covers boys.

## The license at 16
![Licensed boys of 16 by year, 1963 to 2024: 1,059,000 in 1976, 604,000 in 2024](CARD_2.png)

| Year | Boys of 16 with a license | Girls of 16 with a license | Boys of 13 to 19 killed in crashes | Girls of 13 to 19 killed in crashes |
|---|---|---|---|---|
| 1976 | 1,059,000 | 846,000 | 6,826 | 2,530 |
| 1980 | 1,001,000 | 822,000 | 6,932 | 2,591 |
| 1990 | 769,000 | 674,000 | 4,420 | 1,944 |
| 2000 | 754,000 | 715,000 | 3,759 | 1,925 |
| 2010 | 607,000 | 604,000 | 2,034 | 1,087 |
| 2020 | 511,000 | 531,000 | 1,887 | 873 |
| 2024 | 604,000 | 585,000 | 2,106 | 785 |

Boys with a license fell by 43 percent, girls by 31 percent. Every year: `tables/2_licensed_at_16_by_year.tsv`.

States now hand out the license in steps. In California a new driver of 16 can't carry passengers younger than 20 for 12 months, family partly excepted. The steps are about driving without an older driver in the car.

## The Army
In the 1994 edition of the United States Code, the Secretary of the Army "shall provide for" the issue, "without cost", of arms and ammunition for training and competition to gun clubs that train youth, "the Boy Scouts of America, 4–H Clubs, Future Farmers of America, and other youth-oriented organizations". A law of February 10, 1996 moved the program to a private corporation. By law it gives priority to youth, and it may still supply the Boy Scouts.

## What it means
One organization wrote down what it trusted a boy with, twice, 110 years apart. In 1911 it was another person's life on a ladder. In 2021 it was the third step. The rules on work, the license and the Army's program are other offices' decisions, each with its own reason.

## What the other side says
Fewer teenagers die. In crashes on the road 6,826 boys aged 13 to 19 were killed in 1976 and 2,106 in 2024. The Labor Department's notice of 2010 says of children in traveling sales crews: "Injuries, and even deaths, have occurred as the result of young children engaging in youth peddling activities."

## What speaks against a big reading
- The test of 1911 is for a badge. The chart of 2021 is for service projects and says that it doesn't cover badges. Scouts can climb in other parts of the program.
- The federal rule on work at 14 and 15 isn't new. Its first version is from 1939, before the stamp.
- The rule is about employers. It isn't about a boy's own home.
- The Scouts loosened a rule, too: the wheelbarrow in 2021.
- 1976 is the highest year of the license table. The number has risen since 2020.

More in `LIMITS.md`.

## Sources
Every address, day and checksum: `sources.tsv`. Every passage, word for word with its place: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` makes the tables again from `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open the handbook's text and look for "Carry a person down", and open page 2 of the chart of 2021 and look at "Elevated Work".
