# The "catalogue of horrors" of 1967, and births per woman in America: 2.56 then, 1.63 in 2024

**In 1967 the sociologist Kingsley Davis of Berkeley wrote in Science what a government policy of lowering the birth rate would look like: taxes and inflation, scarce homes, mothers forced to work because men's wages fall short, few places for child care. He called it "a catalogue of horrors", didn't recommend it and expected no government to do it for that purpose. American women had 2.56 births each that year. In 2024 it was 1.63.**

![The passage of 1967 as printed in Science, page 739, with taxes and inflation, scarce homes, mothers forced to work and little child care marked in yellow](CARD.png)

## What he wrote, and what he wanted
The whole list, word for word (Science, November 10, 1967, page 739):

> squeeze consumers through taxation and inflation; make housing very scarce by limiting construction; force wives and mothers to work outside the home to offset the inadequacy of male wages, yet provide few childcare facilities; encourage migration to the city by paying low wages in the country and providing few rural jobs; increase congestion in cities by starving the transit system; increase personal insecurity by encouraging conditions that produce unemployment and by haphazard political arrests. No government will institute such hardships simply for the purpose of controlling population growth.

- **He rejected the list.** In the next sentence he says that the task is "to develop attractive substitutes for family interests, so as to avoid having to turn to hardship as a corrective."
- **On page 738 he named other steps a government could take,** among them payments for sterilization, "a substantial fee" for a marriage license, a "child-tax", less paid maternity leave and smaller family allowances. He added that some would be harmful without special precautions, and that the aim was to reduce the number and not the quality of the next generation.
- **The article is mostly about poorer countries** and about why handing out contraceptives doesn't by itself bring population growth to a stop. It calls family planning of great benefit to women, children and society.

## Three numbers on America since then
| | Then | Later |
|---|---|---|
| Births per woman | 2.56 in 1967 | 1.63 in 2024 |
| Homes started in the year | 1,291,600 in 1967 | 1,355,800 in 2025 |
| Residents | 198.7 million in 1967 | 341.8 million in 2025 |
| Homes started per 1,000 residents | 6.5 in 1967 | 4.0 in 2025 |
| Median income of men working full time all year, in 2025 dollars | $41,640 in 1955, $69,470 in 1973 | $77,340 in 2025 |

Men's median income grew 67% from 1955 to 1973 and 11% from 1973 to 2025. Every year stands in `tables/`.

## The other warnings
![Births per woman in America, every year from 1960 to 2024: 3.65 in 1960, 2.56 in 1967, 2.01 in 1972, 1.63 in 2024, with marks at 1967, 1972 and 1983](CARD_2.png)

| Year | What |
|---|---|
| 1968 | A Disney cartoon with Donald Duck on family planning, ordered by the Population Council, in at least 24 languages |
| 1971 or later | Paul Ehrlich, The Population Bomb, revised edition: luxury taxes "could be placed on layettes, cribs, diapers", and "responsibility prizes" for each five years of childless marriage |
| March 18, 1972 | The 8-cent stamp "Family Planning": a mother, a father, a girl, a boy |
| March 27, 1972 | The Commission on Population Growth and the American Future "recommends that the nation welcome and plan for a stabilized population" |
| 1983 | The first United Nations Population Award, to Indira Gandhi and Qian Xinzhong |
| 2025 | Population Connection, founded as Zero Population Growth, writes that it trains over 10,000 teachers a year |

Births per woman fell below 2.1, the usual line at which children replace their parents, in 1972. In the 52 years from 1973 to 2024 they were at or above it in 2006 and 2007 only.

## What the other side says
- **The world was still growing fast.** In 1983 women in the world had 3.6 births each. The cartoon, the award and most of Davis's article are about the world and not about America.
- **Fewer births can be a free choice.** Contraception, schooling and work for women are the usual explanations, and Davis himself names them.
- **The commission asked for free choice, too.** It wanted stabilization through conditions in which people "can exercise genuine free choice". Births were already falling when it reported.

## What speaks against a big reading
- **No plan and no cause is shown here.** Nothing on this page shows that anybody carried out the list, or that these conditions caused the fall in births.
- **The fit isn't complete.** The list also has low wages in the country, starved city transit, unemployment and political arrests.
- **Homes.** 1967 was a weak year for building. In 42 of the 66 years from 1960 to 2025 fewer homes were started per resident than in 1967, in the other 24 as many or more. Mobile homes aren't in the count.
- **Men's incomes did grow,** by 35% from 1967 to 2025 after inflation. Most of it came before 1973.

More in `LIMITS.md`.

## Sources
- Kingsley Davis, "Population Policy: Will Current Programs Succeed?", Science 158, November 10, 1967, pages 730 to 739
- U.S. Census Bureau: housing units started, and table P-36
- World Bank: births per woman, and population, December 16, 2026
- The papers on the other warnings, with their exact words: `sources/passages.tsv`

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again from the official files and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
