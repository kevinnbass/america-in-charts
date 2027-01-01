# Free or reduced-cost school meals in better-off families: 6% in 2016, 18% in 2025

**Among American children aged 6 to 17 in families with at least four times the poverty-line income, the share whose family got free or reduced-cost school meals in the past 12 months was 6.1% in 2016 and 18.2% in 2025. The peak was 22.2% in 2022.**

![Share of children aged 6 to 17 in families at four times the poverty line or more whose family got free or reduced-cost school meals: 6% in 2016, 22% in 2022, 18% in 2025](CARD.png)

Share of children aged 6 to 17 whose family got free or reduced-cost breakfasts or lunches at school in the past 12 months:

| Year | At least four times the poverty line | Below the poverty line | All incomes |
|---|---|---|---|
| 2016 | 6.1% | 77.6% | 39.8% |
| 2017 | 6.3% | 76.7% | 38.3% |
| 2018 | 6.3% | 74.2% | 36.8% |
| 2019 | 5.9% | 72.6% | 36.1% |
| 2020 | 8.8% | 70.6% | 39.7% |
| 2021 | 16.8% | 74.9% | 44.8% |
| 2022 | 22.2% | 76.4% | 48.0% |
| 2023 | 14.5% | 75.1% | 41.6% |
| 2024 | 17.1% | 74.0% | 43.5% |
| 2025 | 18.2% | 71.7% | 42.0% |

From 2022 on, the form has a line of its own for school meal debit or EBT cards, right after the question on meals. The line on meals reads the same in the forms of 2016, 2018, 2021, 2022 and 2025.

## What it means
- A parent or another caregiver answers. The question: "At any time during the past 12 months, even for one month, did anyone in your family receive free or reduced-cost breakfasts or lunches at school?" So the yes can stand for a brother or sister, and one month is enough.
- Better-off here means a family income, before taxes, of at least four times the federal poverty line. That line depends on the size and make-up of the family.
- Income is that of the year before the survey: 2015 in the 2016 survey, 2024 in the 2025 survey.
- A yes does not mean that somebody broke a rule. Schools in the Community Eligibility Provision serve free meals to all enrolled students, without household applications.

## Poor families still get them most
![Share of children whose family got free or reduced-cost school meals. Below the poverty line: 78% in 2016, 72% in 2025. At least four times the poverty line: 6% and 18%](CARD_2.png)

## What speaks against a big reading
- It was no steady rise. The share was flat to 2019, peaked at 22.2% in 2022, fell to 14.5% in 2023 and rose again. Measured from 2022, it is down.
- Below the poverty line the share is four times as high: 71.7% in 2025.
- Across all incomes little changed: 39.8% in 2016, 42.0% in 2025.
- Nothing here says why it changed, or that poorer children lost a meal to others.
- It is a survey, answered from memory. More in `LIMITS.md`.

## Sources
- **U.S. Census Bureau, National Survey of Children's Health**, public files of 2016 to 2025: https://www.census.gov/programs-surveys/nsch/data/datasets.html
- **Forms of the survey**, 2016, 2018, 2021, 2022 and 2025: the words of the question
- **Census Bureau, questions and answers on the 2025 survey**, October 5, 2026: who is covered, and when it was asked
- **USDA, Community Eligibility Provision**, final rule, September 26, 2023, 88 FR 65778: https://www.govinfo.gov/content/pkg/FR-2023-09-26/pdf/2023-20294.pdf

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again from `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/read_survey.py FOLDER` makes the two files in `sources/` from the ten official files (needs numpy). `python3 build/draw.py` draws the cards (needs Pillow).
