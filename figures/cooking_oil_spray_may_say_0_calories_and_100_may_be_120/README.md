# A spray can of pure oil may say 0 calories, and food labeled 100 may average 120

**The food label rule of the Food and Drug Administration (FDA) sets one serving of spray oil at 0.25 gram. Pure oil of that weight has 2.25 calories and 0.25 gram of fat. The same rule lets anything under 5 calories be printed as zero and says that fat under 0.5 gram shall be printed as zero. For all other food, a mixed sample of 12 packages from one lot may have up to 20 percent more calories than the label says: 120 where it says 100. In 1993 the FDA was asked to put a warning about that margin on labels, and refused.**

![Spray oil in the food label rule: 0 calories a serving allowed on the label, about 20 calories in a 3-second spray by arithmetic, with the three passages of the rule](CARD.png)

## Every number

| What | Number | Where |
|---|---|---|
| One serving of spray oil | 0.25 g | 21 CFR 101.12(b), table 2 |
| One serving of other oil | 1 tablespoon | 21 CFR 101.12(b), table 2 |
| Calories in a gram of fat | 9 | 21 CFR 101.9(c)(1)(i)(B) |
| Calories in one serving of pure spray oil | 2.25 | 0.25 × 9 |
| Calories that may be printed as zero | less than 5 | 21 CFR 101.9(c)(1) |
| Fat that shall be printed as zero | less than 0.5 g | 21 CFR 101.9(c)(2) |
| One spray of a common cooking spray | about 1/3 second, 0.3 g | Department of Agriculture, SR Legacy, food 171430 |
| Packages in the sample | 12, mixed | 21 CFR 101.9(g)(2) |
| Calories allowed above the label | up to 20 percent | 21 CFR 101.9(g)(5) |

### Seconds of spray (arithmetic, not a measurement)

| Seconds | Servings | Pure oil | Calories | Fat | Calories by the Department of Agriculture's weights |
|---|---|---|---|---|---|
| 1/3 | 1 | 0.25 g | 2.25 | 0.25 g | 2.38 |
| 1 | 3 | 0.75 g | 6.75 | 0.75 g | 7.13 |
| 2 | 6 | 1.5 g | 13.5 | 1.5 g | 14.26 |
| 3 | 9 | 2.25 g | 20.25 | 2.25 g | 21.38 |
| 5 | 15 | 3.75 g | 33.75 | 3.75 g | 35.64 |

The last column takes 0.3 gram a spray and 792 calories in 100 grams, from one cooking spray that isn't pure oil (78.69 percent fat).

## The 20 percent

![Food labeled 100 calories can average 120 and pass; the rule's 20 percent and the FDA's answer of 1993](CARD_2.png)

A food is "misbranded" if the mixed sample "is greater than 20 percent in excess of the value for that nutrient declared on the label". The same limit holds for total sugars, total fat, saturated fat, trans fat, cholesterol and sodium. More label numbers and their limits: `tables/2_what_passes_at_20_percent.tsv`.

## From which year each part is

| Part | Year | Page |
|---|---|---|
| 12 packages, 20 percent for calories and fat | 1973 | 38 FR 6960, March 14, 1973 |
| One serving of spray oil is 0.25 g | 1993 | 58 FR 2296, January 6, 1993 |
| Under 5 calories may be zero | 1993 | 58 FR 2175 |
| Under 0.5 g of fat shall be zero | 1993 | 58 FR 2176 |
| 20 percent, for more nutrients | 1993 | 58 FR 2183 |

The rule of 1973 printed calories up to 20 in steps of 2, and fat to the nearest gram.

## What the FDA answered in 1993

One comment "suggested that all food labels carry a warning of the 20 percent margin of error permitted for calories." The FDA (58 FR 2161):

> "The agency rejects the suggestions that declared values be qualified by statements that they reflect tolerance levels or margins of error. Such statements on the label informing consumers of the possible variation between labeled and analytical values would cause great confusion with no real benefit."

## What the other side says

- Food varies with season, soil, weather and processing. An exact number is "highly desirable" but "impractical", the FDA wrote in 1993.
- "These variances will tend to balance out over the entire day's diet."
- The FDA also turned down industry comments that wanted looser limits: "consumers rely on the declared values, and the accuracy of those values is important."
- The serving of 0.25 gram stands for the amount that people customarily use at one time. The label also has to give it as seconds of spray, and that line tells a reader how short it is.

## What speaks against a big reading

- **20 percent is a ceiling, not the usual error.** The rule doesn't say how far labels are off in practice.
- **It is an average of 12 packages from one lot.** It isn't a promise about one package.
- **Labels may be too high as well.** Fewer calories than printed are acceptable within good manufacturing practice, without a fixed number.
- **Zero calories is allowed, not required.** Only the zero for fat is a "shall".
- **About 20 calories is small** beside a tablespoon of oil, about 125.
- **Not all food is under this rule.** Meat and poultry have rules of the Department of Agriculture.

More in `LIMITS.md`.

## Sources

1. 21 CFR Part 101, Food Labeling, edition of April 1, 2026: https://www.govinfo.gov/content/pkg/CFR-2026-title21-vol2/xml/CFR-2026-title21-vol2-part101.xml
2. Federal Register, January 6, 1993, pages 2161, 2175, 2176, 2183 and 2296: https://www.govinfo.gov/link/fr/58/2229
3. Federal Register, March 14, 1973, page 6960: https://www.govinfo.gov/link/fr/38/6951
4. Department of Agriculture, FoodData Central, SR Legacy, April 2018: https://fdc.nal.usda.gov/fdc-datasets/FoodData_Central_sr_legacy_food_csv_2018-04.zip

Addresses, days and checksums: `sources.tsv`. Scans of five pages and the passages: `sources/`.

## How to check

`python3 build/count.py --check` takes the numbers out of the passages, counts again and stops on any changed digit. With `rule=FILE` it also looks up each passage in a copy of the rule that you saved yourself. `python3 build/draw.py` draws the cards (needs Pillow).
