# Kids' reported autism diagnoses nearly doubled: 2.7% in 2016, 5.4% in 2025

**In 2016, 2.7% of American children aged 3 to 17 had a parent or other caregiver who said a doctor or other health care provider had ever told them the child has autism. In 2025 it was 5.4%. That stands for about 1.7 million children in 2016 and 3.3 million in 2025.**

![Share of children aged 3 to 17 with a reported autism diagnosis, every year from 2016 to 2025: 2.7% in 2016, 5.4% in 2025](CARD.png)

| Year | Ever told the child has autism | Has it now | Children, millions (ever told) | Children in the sample |
|---|---|---|---|---|
| 2016 | 2.72% | 2.44% | 1.67 | 43,032 |
| 2017 | 3.27% | 3.14% | 2.01 | 18,582 |
| 2018 | 2.88% | 2.72% | 1.77 | 26,479 |
| 2019 | 3.09% | 2.91% | 1.89 | 25,853 |
| 2020 | 2.94% | 2.69% | 1.80 | 37,255 |
| 2021 | 3.38% | 3.05% | 2.06 | 41,950 |
| 2022 | 3.80% | 3.60% | 2.36 | 45,249 |
| 2023 | 4.38% | 4.11% | 2.68 | 45,451 |
| 2024 | 4.81% | 4.58% | 2.96 | 44,800 |
| 2025 | 5.40% | 5.12% | 3.33 | 39,395 |

Sampling errors and the number of yes answers: `tables/1_children_3_to_17_ever_told_autism_2016_2025.tsv`.

## What it means
The National Survey of Children's Health asks a parent or other caregiver about one child of the household, drawn at random. One question is whether a doctor or other health care provider EVER told them the child has autism or autism spectrum disorder. Asperger's disorder and pervasive developmental disorder (PDD) count. In 2016 about 1 child in 37 had a yes, in 2025 about 1 in 19.

The share moved between 2.7% and 3.3% until 2020 and was higher every year after that. It is a share of all children aged 3 to 17 in homes, not the number of new diagnoses in a year.

## Girls and boys
![Reported autism diagnoses, 2016 and 2025: girls 1.2% and 3.4%, boys 4.2% and 7.3%](CARD_2.png)

| Children 3 to 17 | 2016 | 2025 | Times |
|---|---|---|---|
| Girls | 1.17% | 3.37% | 2.9 |
| Boys | 4.22% | 7.32% | 1.7 |

Boys gained more points, girls grew by a larger factor. Every year: `tables/2_boys_and_girls.tsv`.

## What speaks against a big reading
- **More diagnoses are not the same as more autism.** Screening and recognition affect who gets a diagnosis. These answers can't tell one from the other.
- **Parents' and caregivers' answers, not medical records.**
- **It's a sample.** The rise from 2016 to 2025 is 2.7 points, with a 95 percent range of 2.0 to 3.3. The last step, 2024 to 2025, is 0.6 points and could be no rise at all (-0.1 to 1.3).
- **It didn't rise every year.** 2018 and 2020 were lower than the year before.
- **Many homes don't answer.** The weighted response rate of 2025 was 34.7%. The bureau's own analysis "did not find strong or consistent evidence of nonresponse bias."

Older children don't explain it: with the ages of 2016, 2025 comes out at 5.43%. More in `LIMITS.md`.

## Sources
- Census Bureau, National Survey of Children's Health, public files of 2016 to 2025: https://www.census.gov/programs-surveys/nsch/data/datasets.html
- The questions: questionnaires for children of 2016 to 2025, https://www.census.gov/programs-surveys/nsch/technical-documentation/questionnaires.html
- 2025 Frequently Asked Questions, October 5, 2026, and Comprehensive Analytic Guide, October 1, 2026

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. The check also adds up all children from 0 to 17 and compares them with the totals the Census Bureau prints. `python3 build/count.py` writes the tables. `python3 build/read_survey.py ZIP YEAR FOLDER` makes the rows from an official file (needs numpy). `python3 build/draw.py` draws the cards (needs Pillow).
