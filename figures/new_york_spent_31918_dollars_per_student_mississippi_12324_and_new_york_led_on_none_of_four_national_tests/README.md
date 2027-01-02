# New York spent $31,918 per student, Mississippi $12,324. New York led on none of four national tests

**In fiscal year 2024 New York spent $31,918 on each student in its public schools, the most of any state. Mississippi spent $12,324. On the four national tests of 2024, New York didn't come out ahead of Mississippi in one. In fourth grade math Mississippi is ahead. In the other three the gap is too small to count, by the government's own test.**

![Spending per student: New York $31,918, Mississippi $12,324. Four national tests of 2024, Mississippi against New York: higher in fourth grade math, equal in the other three](CARD.png)

| National test, 2024, all students | Mississippi | New York | Mississippi is |
|---|---|---|---|
| Fourth grade math | 239 | 234 | **HIGHER** |
| Fourth grade reading | 219 | 215 | EQUAL |
| Eighth grade math | 269 | 271 | EQUAL |
| Eighth grade reading | 253 | 257 | EQUAL |

The scale runs from 0 to 500. HIGHER and EQUAL are the words of the National Center for Education Statistics, which tests every gap. EQUAL doesn't mean the same score. It means the gap is too small to tell from chance.

## What it means in plain words
The difference is $19,594 a student in one year. Over 13 years of school, at 2024's spending, that is $254,722. Not one child was followed through 13 years here. It is one year's gap times 13.

## Fourth grade math since 2003

| Year | Mississippi | New York | Nation, public schools |
|---|---|---|---|
| 2003 | **223** | **236** | 234 |
| 2005 | 227 | 238 | 237 |
| 2007 | 228 | 243 | 239 |
| 2009 | 227 | 241 | 239 |
| 2011 | 230 | 238 | 240 |
| 2013 | 231 | 240 | 241 |
| 2015 | 234 | 237 | 240 |
| 2017 | 235 | 236 | 239 |
| 2019 | 241 | 237 | 240 |
| 2022 | 234 | 227 | 235 |
| 2024 | **239** | **234** | 237 |

In 2003 Mississippi was 13 points behind New York. In 2024 it was 5 points ahead. Both gaps count by the government's test.

## 2024 against 2003 on all four tests

| Test | Mississippi 2003 | 2024 | 2024 is | New York 2003 | 2024 | 2024 is |
|---|---|---|---|---|---|---|
| Fourth grade math | 223 | 239 | HIGHER | 236 | 234 | EQUAL |
| Fourth grade reading | 205 | 219 | HIGHER | 222 | 215 | LOWER |
| Eighth grade math | 261 | 269 | HIGHER | 280 | 271 | LOWER |
| Eighth grade reading | 255 | 253 | EQUAL | 265 | 257 | LOWER |

## All 50 states

![All 50 states, spending per student against the fourth grade math score of 2024: no connection](CARD_2.png)

Across the 50 states, spending per student and the fourth grade math score have a correlation of -0.04, which is next to none. By average score Mississippi is 16th and New York 38th, but many neighbors on that list can't be told apart. All states: `tables/2_spending_and_fourth_grade_math_by_state.tsv`.

## What Mississippi did
A law of 2013, the Literacy-Based Promotion Act, says that a student with a serious reading problem in kindergarten to third grade "must be given intensive reading instruction and intervention immediately". From the 2014-15 school year on, a third grader who scores at the lowest level in reading "shall not be promoted to Fourth Grade", with exceptions. The state also trained teachers in how children learn to read and sent reading coaches into its lowest-performing schools. The climb began before that law: 223 in 2003 and 231 in 2013. Nothing on this page shows what caused it.

## What the other side says
- **New York is more expensive.** Prices do differ. In 2024 they stood at 87.0 percent of the country's level in Mississippi and at 110.7 in California, the most expensive state. That is 27 percent more in California than in Mississippi, while New York's spending was 159 percent higher than Mississippi's. At the country's average prices, Mississippi's $12,324 would be $14,166. These price levels are for what households buy. They don't measure teachers' pay.
- **Mississippi's fourth graders are older.** In 2024, 55.8 percent of them were above the usual age for the grade, in New York 11.4 percent. In 2003 it was 52.6 percent in Mississippi already, when the state was 13 points behind. In 2024 the older ones scored 234 in Mississippi and those of the usual age 245. In New York it was 230 and 235.
- **The children aren't the same.** Each state makes its own list of who counts as economically disadvantaged: 75.6 percent of fourth graders in Mississippi, 56.7 percent in New York. So the lists can't be compared one to one.

## What speaks against a big reading
- **Mississippi is ahead in one test of four,** not in all.
- **The share that reaches "Proficient" in fourth grade math is equal, too:** 37.8 percent in Mississippi, 36.6 in New York. Below "Basic" it is 18.6 and 27.7 percent, a gap that counts.
- **New York's boys are ahead in eighth grade math,** 275 to 268. It is the only group in the four tests in which New York is ahead. All groups: `tables/4_groups_2024.tsv`.
- **Two states are no experiment.** Money, prices, pupils and rules all differ. The numbers don't show that money can't help.
- More in `LIMITS.md`.

## Sources
- U.S. Census Bureau, "Public School Spending Per Pupil Reaches Historic High in 2024", May 7, 2026: https://www.census.gov/newsroom/press-releases/2026/school-system-finances.html
- The same, 2024 Annual Survey of School System Finances, summary tables, table 8: https://www2.census.gov/programs-surveys/school-finances/tables/2024/secondary-education-finance/elsec24_sumtables.xlsx
- National Center for Education Statistics, National Assessment of Educational Progress (NAEP), data service: https://www.nationsreportcard.gov/
- U.S. Bureau of Economic Analysis, price levels by state, 2024: https://www.bea.gov/sites/default/files/2026-02/rpp0226.pdf
- Mississippi Legislature, Senate Bill 2347 of 2013: https://billstatus.ls.state.ms.us/documents/2013/pdf/SB/2300-2399/SB2347SG.pdf
- Mississippi Free Press, "More Hard Work Than Miracle: Mississippi's Reading Gains Have a 20-Year History", on the training and the coaches: https://www.mississippifreepress.org/more-hard-work-than-miracle-mississippis-reading-gains-have-a-20-year-history/

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: 31,918 - 12,324 = 19,594, and 19,594 x 13 = 254,722.
