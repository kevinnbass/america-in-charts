# Recalled baby formula was still for sale at over 175 places in 36 states

**On November 11, 2025, all ByHeart baby formula was recalled because of an outbreak of infant botulism. In over 4,000 checks at stores, the FDA and state and local officials found it still for sale at over 175 places in 36 states. Nine days after the full recall, state officials in Arkansas saw it on the shelf of a Target under a "Sale!" sign, $2 off. Two years earlier, officials were still finding recalled fruit pouches at Dollar Tree 51 days after the notice.**

![The FDA's sentence on the sale sign at a Target in Arkansas with the key words marked, under the number 9 days](CARD.png)

## Five chains

| Chain | Days from the notice of the full recall to the last day it was found on a shelf | Days from the first notice | States |
|---|---:|---:|---:|
| Dollar Tree | 51 | 51 | not given |
| Walmart | 15 | 18 | 21 |
| Target | 9 | 12 | 20 |
| Kroger | 8 | 11 | 10 |
| Albertsons | 8 | 11 | 11 |

Dollar Tree is about WanaBana apple cinnamon pouches, recalled on October 29, 2023 because of lead. The other four are about ByHeart formula: a first recall of two lots on November 8, 2025, and the recall of everything on November 11. The dates are in `tables/1_days_on_the_shelf.tsv`.

![Days from the notice of the full recall to the last day officials found the food on a shelf: Dollar Tree 51, Walmart 15, Target 9, Kroger 8, Albertsons 8](CARD_2.png)

## The other numbers

| What | Number |
|---|---:|
| Checks at stores after the formula recall, over | 4,000 |
| Places where the recalled formula was still for sale, over | 175 |
| States with such places | 36 |
| Days from the full recall to the sale sign at a Target in Arkansas | 9 |
| Discount on that sign, dollars | 2.00 |
| Days from the full recall to the sale of a can at a Target in New Hampshire, as an FDA investigator was told | 5 |
| Days from the block on the cans to the day the investigator was told | 9 |
| Babies ill in the outbreak | 48 |
| Confirmed cases | 28 |
| Probable cases | 20 |
| Babies in hospital | 48 |
| Deaths | 0 |
| ByHeart's share of baby formula sold in the United States, percent, about | 1 |
| Days from the notice to Dollar Tree to the last day pouches were found there | 51 |
| Days from that notice to the first check by Dollar Tree's outside auditor | 45 |

Each number stands with its sentence in `tables/2_the_other_numbers.tsv` and `sources/passages.tsv`.

## What it means

A recall tells a company to stop selling a food. It doesn't take the food off the shelf. Somebody in each store has to do that.

**Formula came back and went out again.** The FDA to the food industry, December 15, 2025:

> In several cases, recalled product returned by consumers was placed back on shelves.

It doesn't name the stores.

**A block at the register isn't a cleared shelf.** In Washington State a parent complained to the Kitsap Public Health District about a Dollar Tree. The FDA's letter to Dollar Tree retells it:

> In this complaint, the consumer noted that they were shopping with their child at the Dollar Tree store and let their child eat a food pouch off the shelf before paying; the store had an active recall for the food (but had not taken the food off of the shelf) and would not let the consumer pay for the food because of the stop sale in place at the register.

**The FDA did look.** In November 2025 it and the states checked the shelves, on December 12 it warned Target, Walmart, Kroger and Albertsons, and it published the letters. It had warned Dollar Tree in June 2024.

## What the other side says

- **Target** told the FDA that it had put an electronic block on the cans on November 8 and on the sticks on November 11, 2025.
- **Store workers of all four chains** gave reasons, as the FDA lists them: they didn't know of the recall, they weren't sure which lots it covered, they hadn't removed everything, or new deliveries came in after the notice.
- **Dollar Tree** told the FDA that it had ordered its stores on November 22, 2023 to remove and destroy the pouches, and it hired an outside auditor. The FDA writes that Dollar Tree gave it information on corrective actions after their calls.
- **The letters ask for an answer** within 15 working days, and a company that believes it broke no law may say so and why.
- **ByHeart** writes that the brand has been discontinued and isn't coming back.

## What speaks against a big reading

- **No illness is tied to a can left on a shelf.** The FDA's papers listed here don't say that formula sold after the recall made a baby ill. No baby in the outbreak died.
- **175 places aren't 175 of 4,000.** One is a count of places, the other of checks, and a store may have been checked more than once. Neither says how many of America's stores still had the formula.
- **The days are for a whole chain.** They don't say that one store had the food all that time, or that every store had it.
- **One store had the sale sign**, as far as the letter says, and the can in New Hampshire is what an investigator was told.
- **These are the FDA's findings**, not a court's.

More in `LIMITS.md`.

## How to check

- `python3 build/count.py --check` counts the days again from the sentences in `sources/passages.tsv`, tests the tables, the cards and this page, and stops on a changed digit.
- Save the nine pages under the names in `sources.tsv` and add `--papers FOLDER`: it looks up every sentence in its paper.
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. FDA, Warning Letter to Target Corporation, December 12, 2025: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/target-corporation-720399-12122025
2. FDA, Warning Letter to Walmart, Inc., December 12, 2025: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/walmart-inc-720400-12122025
3. FDA, Warning Letter to The Kroger Company, December 12, 2025: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/kroger-company-720464-12122025
4. FDA, Warning Letter to The Albertsons Companies Incorporated, December 12, 2025: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/albertsons-companies-incorporated-720465-12122025
5. FDA, Warning Letter to Dollar Tree Inc., June 11, 2024: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/dollar-tree-inc-674301-06112024
6. FDA, letter to the food industry, December 15, 2025: https://www.fda.gov/food/recalls-outbreaks-emergencies/fda-calls-food-industry-leaders-strengthen-recall-compliance-and-ensure-recall-effectiveness
7. FDA, news release, December 15, 2025: https://www.fda.gov/news-events/press-announcements/fda-takes-action-improve-recall-effectiveness-following-infant-botulism-outbreak-investigation
8. FDA, page on the outbreak, June 3, 2026: https://www.fda.gov/food/outbreaks-foodborne-illness/outbreak-investigation-infant-botulism-infant-formula-november-2025
9. ByHeart, home page: https://byheart.com/
