# Car seat laws: 57 children saved, about 8,000 never born in 2017, an estimate

**Two economists, Jordan Nickerson and David Solomon, estimated that State laws on child car seats kept 57 children from dying in car crashes in 2017, and that about 8,000 children were not born that year because of the same laws. The reason they give is the back seat: many cars can't fit three child seats.**

![57 dark squares beside about 8,000 red squares, one for each child](CARD.png)

## The estimate

| What | Number | Who says it |
|---|---|---|
| children saved from death in car crashes by the laws, 2017 | 57 | Nickerson and Solomon, 2024, abstract |
| fewer births because of the laws, 2017 | 8,000 | Nickerson and Solomon, 2024, abstract |
| fewer births because of the laws since 1980 | 145,000 | Nickerson and Solomon, 2024, abstract |
| fewer births for each child saved, 2017 | 140 | our division of the first two |
| all births in the United States, 2017 | 3,855,500 | Centers for Disease Control and Prevention |
| the fewer births as a share of all births, 2017 | 0.2 percent | our division |
| children of 8 and younger who died in car crashes, 2017 | 654 | Institute for Family Studies, 2020 |
| chance of a birth in a year, woman of 18 to 35 with two children | 9.36 percent | the 2020 version, in Reason |
| how much lower if both children must ride in seats | 0.73 percentage points | Nickerson and Solomon, 2024, abstract |

The abstract of the study, in the Journal of Law and Economics, 2024:

> "We estimate that these laws prevented fatalities of 57 children in car crashes in 2017 but reduced total births by 8,000 that year and have decreased the total by 145,000 since 1980."

And on where the effect shows:

> "This effect is limited to births of third children, households with access to a car, and households with a male present, where both front seats are likely to be occupied."

The study compares mothers of two whose children must both ride in seats under the law of their State with mothers of two whose children need not. The laws changed in different States in different years.

## The laws

In the mid-1980s, the average State let a child ride with a seat belt alone before age 3. By 2020 it was just under 8 (Reason, on the 2020 version of the study).

In 41 States and Washington, D.C., a child of 7 who is 4 feet tall and weighs 50 pounds must still ride in a child seat or a booster (Insurance Institute for Highway Safety, January 2027). In the other nine a seat belt is enough at that age: Alabama, Arkansas, Florida, Idaho, Iowa, Mississippi, Nevada, New Hampshire, South Dakota. Every State stands in `tables/2_a_seven_year_old_by_state.tsv`.

![Map of the States as tiles: 41 need a seat or booster for a 7-year-old, 9 don't](CARD_2.png)

## What Congress did in 2005

| What | Number | Where |
|---|---|---|
| offered to States with booster seat laws, budget years 2006 to 2009 | $25,000,000 | Public Law 109-59, section 2001(a)(10) |
| House votes for the law | 412 | Roll Call 453, July 29, 2005 |
| House votes against | 8 | Roll Call 453, July 29, 2005 |

Section 2011 of Public Law 109-59 gave grants to States that enforced a law under which a child "who is too large to be secured in a child safety seat be secured in a child restraint". Part of the money, at most half, was for buying seats for low-income families. The section has eight subsections, (a) to (h). None of them mentions the number of children in a family or the width of a car. The House vote was 217 to 8 among Republicans and 194 to 0 among Democrats, with one independent in favor. It was a vote on the whole highway law, not on the seats alone.

## What it means in plain words

A child seat protects a child in a crash. A law that keeps children in seats until 8 also means that two children fill the back row of many cars for years. The third child then often means a larger car. By this estimate, some families stopped at two.

## What the other side says

- **Car seats save lives.** They do. The Insurance Institute for Highway Safety writes: "Children 2-6 years old in child safety seats (including child restraints and belt-positioning booster seats) are about 28% less likely to be fatally injured than those using seat belts alone". Every child belongs in the right seat on every trip.
- **A birth that didn't happen is not a death.** The two numbers stand side by side because the study gives both. They don't weigh the same.
- **Narrow seats exist.** Three of them can fit side by side in some ordinary cars.

## What speaks against a big reading

- **It is one study, and a statistical estimate.** Nobody can count children who weren't born.
- **Another analysis is said to disagree.** Williams College announced a talk in 2025, "Do Car Seat Laws Really Reduce Birth Rates? Reassessing a Controversial Claim". A fact check by What the Fact, November 26, 2026, says that its preliminary results differ considerably from the study.
- **The lives saved are uncertain, too.** 57 is the best estimate. A review by the Institute for Family Studies gives the range as "somewhere between zero and 140 lives". Injuries prevented are not in the number.
- **One result is odd.** The same review points out that in the 2020 version single mothers of two were more likely to have a third child under the laws, and calls for caution.
- **8,000 births are 0.2 percent of all births in 2017.** Car seats don't explain why Americans have fewer children.

More in `LIMITS.md`.

## Files and how to check

- `sources/passages.tsv`: short passages with day, place and address. `sources/states.tsv`: the rule of every State in short. `sources.tsv`: the saved pages with their sha256.
- `python3 build/count.py --check` makes the tables again and stops on a change. With `texts=FOLDER` it also looks up each passage in pages that you saved yourself as plain text.
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. Jordan Nickerson and David Solomon, "Car Seats as Contraception", Journal of Law and Economics 67(3), 2024: https://chicagounbound.uchicago.edu/jle/vol67/iss3/1/
2. The authors' Internet Appendix: https://www.jordannickerson.com/IA/IA_NS.pdf
3. Reason, December 14, 2020: https://reason.com/2020/12/14/are-car-seat-laws-driving-down-americas-birthrate/
4. Institute for Family Studies, October 5, 2020: https://ifstudies.org/blog/this-item-in-your-back-seat-might-reduce-the-number-of-kids-you-have
5. Insurance Institute for Highway Safety, seat belt and child seat laws: https://www.iihs.org/research-areas/seat-belts/seat-belt-law-table
6. Insurance Institute for Highway Safety, child safety: https://www.iihs.org/research-areas/child-safety
7. Public Law 109-59, sections 2001 and 2011: https://www.govinfo.gov/content/pkg/PLAW-109publ59/html/PLAW-109publ59.htm
8. U.S. House of Representatives, Roll Call 453, July 29, 2005: https://clerk.house.gov/evs/2005/roll453.xml
9. Centers for Disease Control and Prevention, births by year: https://data.cdc.gov/d/e6fc-ccez
