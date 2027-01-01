# Abortion: 73 million a year. All deaths from every cause: 61 million

**The World Health Organization puts abortion at around 73 million a year. In 2023, 61 million people died of all causes together.**

![Abortion at 73 million a year beside the ten largest causes of death and all deaths, 61 million](CARD.png)

| | Millions a year |
|---|---|
| **Abortion** (yearly average, 2015 to 2019) | **73** |
| Coronary heart disease (ischaemic) | 9.5 |
| Stroke | 6.8 |
| Chronic obstructive pulmonary disease | 3.6 |
| Lower respiratory infections | 2.7 |
| Alzheimer's and other dementias | 2.1 |
| Diabetes | 2.0 |
| Lung cancer | 1.8 |
| Hypertensive heart disease | 1.6 |
| Kidney diseases | 1.4 |
| Diarrhoeal diseases | 1.2 |
| The ten together | 33 |
| **All deaths, every cause** (2023) | **61** |

- Abortion is more than twice the ten largest causes of death together.
- In the years of the abortion estimate, 2015 to 2019, 55 million people a year died.
- The year with the most deaths in the table (2000 to 2023) is 2021, with 67 million.
- 73.3 million a year is 200,000 a day, and a billion in 14 years (13.6).

## How sure is the 73 million?
It is an estimate, not a count. It comes from a statistical model by Bearak and others, published in The Lancet Global Health on July 22, 2020. Its middle value for 2015 to 2019 is 73.3 million a year, and its 80% range goes from 66.7 to 82.0 million. WHO still prints "around 73 million" in its fact sheet of December 8, 2025. It names this study as the source.

## Sources
- WHO, "Abortion", fact sheet, December 8, 2025.
- WHO, "The top 10 causes of death", fact sheet, October 2, 2026.
- WHO, Global Health Estimates, deaths by cause 2000 to 2023, released October 2026. Rows for the whole world.
- Bearak and others, 2020, read in the abstract.
- Second count: United Nations, World Population Prospects 2024, 61.7 million deaths in 2023, through Our World in Data.

Addresses, days and checksums: `sources.tsv`. The sentences used, word for word: `sources/sentences.tsv`.

## How to check
`python3 build/count.py --check` makes the tables again from `sources/`, compares them and tests every number used. It fails when one has changed. `python3 build/draw.py` draws the card (needs Pillow).

## What speaks against a big reading
WHO doesn't count an abortion as a death. Calling it the end of a human life is our judgment, and the numbers don't decide it. See `LIMITS.md`.
