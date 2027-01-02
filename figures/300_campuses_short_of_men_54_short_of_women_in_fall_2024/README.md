# 300 campuses short of men, 54 short of women, fall 2024

**In the fall of 2024, fewer than one in three of the undergraduates working toward a degree or certificate was a man on 300 American college campuses that are open to both sexes. Fewer than one in three was a woman on 54. In the fall of 1980 the two counts were 132 and 102.**

![One dot for each of 1,643 college campuses by its share of men: 300 under a third men, 54 under a third women](CARD.png)

| Campuses | 1980: counted | short of men | short of women | 2024: counted | short of men | short of women |
|---|---|---|---|---|---|---|
| **All** | 1,451 | **132** | **102** | 1,643 | **300** | **54** |
| Without for-profit colleges | 1,437 | 130 | 94 | 1,538 | 220 | 47 |
| Public only | 534 | 38 | 27 | 590 | 65 | 19 |
| 1,000 undergraduates or more | 1,002 | 51 | 69 | 1,196 | 161 | 28 |
| The same campuses in both years | 1,217 | 82 | 76 | 1,217 | 115 | 34 |

"Short of" means fewer than one undergraduate in three. Every campus stands by name in `tables/`.

![Campuses short of men: 132 in 1980, 300 in 2024. Campuses short of women: 102 in 1980, 54 in 2024](CARD_2.png)

## Well-known names on the list of 300

| Campus | Kind | Undergraduates | Men, 2024 | Men, 1980 |
|---|---|---|---|---|
| College of Charleston | public | 10,558 | 32.2% | 40.6% |
| University of Northern Colorado | public | 5,598 | 33.1% | 41.6% |
| Norfolk State University | public | 5,392 | 32.5% | 41.8% |
| Winona State University | public | 5,144 | 31.3% | 40.7% |
| Rhode Island College | public | 5,049 | 32.2% | 31.1% |
| Savannah College of Art and Design | private | 15,243 | 29.4% | not in the 1980 file |
| Loyola University Chicago | private | 11,737 | 30.8% | 45.0% |
| Howard University | private | 10,108 | 26.7% | 45.0% |
| Pratt Institute | private | 3,910 | 27.9% | 63.2% |
| Sarah Lawrence College | private | 1,530 | 20.1% | 22.0% |

On the other side, women went from 19.3% to 48.2% of undergraduates at the Massachusetts Institute of Technology and from 20.0% to 40.4% at Georgia Tech.

## What it means in plain words
Where fewer than one in three is a man, there are more than two women for every man. That was true of 300 of 1,643 campuses, more than one in six. They had 688,192 undergraduates. The 54 had 145,308.

In 1980 about as many campuses were lopsided one way as the other. Since then the campuses with few women became fewer, and the campuses with few men became more.

## What the other side says
**Many of the 300 are nursing schools and old women's colleges.** That is right. 90 are nursing, health or medical schools, by their Carnegie code or their name. 18 are art and design schools. 24 others took only women in 1980. 35 more are for-profit colleges, mostly branches of business schools and online schools. That leaves 133 others.

**The 54 are special, too.** 37 of them are engineering, technology, flying, sea or military schools, marked by hand in the table.

**Some colleges explain their help for women by numbers like these.** Loyola University Chicago writes that women are "only 27% in STEM occupations" (2019) and runs a program to support women in science. The program is open to "undergraduates of all identities". Men were 30.8% of Loyola's undergraduates in fall 2024.

## What speaks against a big reading
- **Part of the growth is new colleges, not changed ones.** On the 1,217 campuses in both years, those short of men went from 82 to 115. Those short of women went from 76 to 34.
- **Branches count one by one.** The 300 campuses belong to 244 owners, the 54 to 52. Chamberlain, Strayer and Arizona College of Nursing alone have 42 of the 300.
- **Most campuses are on neither list.** 1,289 of 1,643 lie in between.
- **The two years don't use quite the same rule.** See `LIMITS.md`.
- **No cause is in these files,** and nothing on who applied or who was turned down.

## Sources
- U.S. Department of Education, College Scorecard, institution file of November 2, 2026 (fall 2024): https://ed-public-download.scorecard.network/downloads/Most-Recent-Cohorts-Institution_11022026.zip
- National Center for Education Statistics, IPEDS, fall enrollment 1980: https://nces.ed.gov/ipeds/datacenter/data/EF1980_A.zip
- The same, institutional characteristics 1980: https://nces.ed.gov/ipeds/datacenter/data/IC1980.zip
- The same, fall enrollment 2023: https://nces.ed.gov/ipeds/datacenter/data/EF2023A.zip
- The same, directory 2024, with Carnegie codes: https://nces.ed.gov/ipeds/datacenter/data/HD2024.zip
- Loyola University Chicago, WISER: https://www.luc.edu/gannon/wiser.shtml

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open `tables/2_300_campuses_short_of_men.tsv` and count the lines under the header.
