# At Eindhoven, men's applications spent six months at the bottom of the pile, and women got 33 of the first 35 jobs

**In July 2019 Eindhoven University of Technology, in the Netherlands, opened every new job for full, associate and assistant professors to women only for the first six months. In the university's own words, "for the first six months the applications of male candidates lie at the bottom of the pile". Of the first 35 jobs, 33 went to women. In July 2020 the Netherlands Institute for Human Rights called the goal legitimate and the policy unlawful. In 2021 it accepted a smaller version. Over the whole stretch from July 2019 to December 2024, men got 178 of 328 such jobs, 54 percent.**

![The university's sentence with the pile, marked; the two ways around it for a man; 33 of the first 35 jobs went to women](CARD.png)

## The rule of July 2019

| | |
|---|---|
| Jobs it was planned to cover until the end of 2020 (ruled unlawful in July 2020) | all openings for full, associate and assistant professors |
| Open to women only | the first 6 months |
| When a job was opened to men and women | if no woman had been interviewed in those 6 months |
| Ways around the wait for a man | being "exceptionally qualified", or being the "talented male life partner" of a woman hired through the program |
| Cap on both ways together | 10% of the jobs |
| Extra research money for each woman hired | 100,000 euros |

## The first 35 jobs

| Jobs opened from July 1, 2019 | Filled by women | Became open to men |
|---|---|---|
| 35 | **33** (94%) | 2 (6%) |

![35 circles, 33 of them filled for women; below, a bar with all hires from July 2019 to December 2024, 150 women and 178 men](CARD_2.png)

## All hires, July 2019 to December 2024

| Rank | Women | Men | Share of men |
|---|---|---|---|
| Assistant professor | 128 | 150 | 54.0% |
| Associate professor | 5 | 14 | 73.7% |
| Full professor | 17 | 14 | 45.2% |
| **All three** | **150** | **178** | **54.3%** |

## What the papers say

Translations from Dutch are ours. The originals stand in `sources/passages.tsv`.

> "for the first six months the applications of male candidates lie at the bottom of the pile"

The university, quoted in the ruling, par. 6.16.

> "male candidates have no real chance of being appointed as full, associate or assistant professor"

The Institute, par. 6.23.

> "Eindhoven University of Technology makes a forbidden distinction on grounds of sex."

The Institute, par. 7.

> "We're aware that we are suffering from an implicit gender bias."

The university's rector, June 17, 2019.

> "Women have had a 1-0 disadvantage at our university for many years, and we want to turn that situation around in a short period of time and give them a 1-0 advantage."

The rector on the program, quoted by the university's news site on March 4, 2021.

## What came after

- **2021.** The Institute found that a smaller version no longer made a forbidden distinction. It covered only ranks with under 30 percent women, and 30 to 50 percent of the openings there. It began on May 1, 2021.
- **2024.** The university decided to go on, in departments that "do not yet have enough women". All new women scientists in those departments are to get a starting package of 100,000 euros.

## What it means in plain words
The university named a hidden bias against women and answered with an open preference for them. The Institute's ruling says that the goal was fair, that the lag was serious, and that men still had a right to be looked at.

## What the other side says
- **Women were rare there.** In 2018 they were 13.9 percent of the full professors, 12.6 percent of the associate professors and 24.3 percent of the assistant professors. The Institute took it as settled that the university had the lowest share of women scientists in the Netherlands and in Europe.
- **Milder steps had been tried since 2010**, such as women on every hiring committee and a third of the shortlist for women. The Institute answered that those steps hadn't been enforced.
- **It worked.** The number of women on the permanent academic staff went from 134 to 208 in five years, from 22 to 29 percent.
- **Dutch law allows a preference for women** under strict conditions. The first version didn't meet them, the second one did.

## What speaks against a big reading
- **33 of 35 is the first year, not the whole story.** Through 2024, men got 54 percent of the jobs.
- **It is one university** with nine departments.
- **The Institute is an equality body, not a court.**

More in `LIMITS.md`.

## Sources
1. Netherlands Institute for Human Rights, ruling 2020-53, July 2, 2020: https://oordelen.mensenrechten.nl/oordeel/2020-53
2. Eindhoven University of Technology, June 17, 2019: https://www.tue.nl/en/news-and-events/news-overview/17-06-2019-tue-vacancies-for-academic-staff-exclusively-for-women-for-the-time-being
3. Cursor, the university's news site, March 4, 2021: https://www.cursor.tue.nl/en/news/2021/maart/week-1/irene-curie-fellowship-program-makes-comeback-in-substantially-modified-form/
4. Eindhoven University of Technology, Gender Equality Plan, December 16, 2025, pp. 8 and 32: https://assets.w3.tue.nl/w/fileadmin/content/Our_University/Community/Diversity%20and%20Inclusion/TUe%20GEP%202026-2030v1.2.pdf
5. The other pages, with days and checksums: `sources.tsv`

## How to check
`python3 build/count.py --check` counts again and stops on any changed number. With `ruling=FILE` it also finds each Dutch passage in a copy of the ruling that you saved yourself. `python3 build/count.py` writes the tables, `python3 build/draw.py` draws the cards (needs Pillow). By hand: open the ruling and search it for "onderop de stapel" and "35 vacatures".
