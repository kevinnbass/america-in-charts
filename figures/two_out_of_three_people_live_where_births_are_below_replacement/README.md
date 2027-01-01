# Two out of three people now live where too few babies are born to replace the parents

In 1960 one person in 25 lived in a country with fewer than 2.1 births per woman, the level at which children replace their parents. In 2023, the newest year of estimates, it was two out of three. Every country and every year is counted from the United Nations' own file.

![Share of the world's people who live in countries with fewer than 2.1 births per woman, every year from 1950 to 2023: one in 25 in 1960, two out of three in 2023.](CARD.png)

## Which countries: India, China and the United States are all among them

Of the world's 8.1 billion people, 5.4 billion lived in the 130 countries and territories below 2.1 births per woman in 2023. The three most populous countries hold 3.2 billion of them.

![The three most populous countries all have too few babies. People in 2023 in the 130 countries and territories with fewer than 2.1 births per woman, 5.4 billion of 8.1 billion. One bar each, with births per woman: India 1.98, 1,438 million; China 1.00, 1,423 million; United States 1.62, 343 million; Brazil 1.62, 211 million; Russia 1.45, 145 million; Mexico 1.91, 130 million; Japan 1.21, 124 million; Philippines 1.92, 115 million; Vietnam 1.91, 100 million; Iran 1.70, 91 million; the other 120 together, 1,322 million.](CARD__v2.png)

[That card in words](ALT__v2.txt) · [the table behind it](proof/tables/3_people_and_births_2023.tsv)

## The United Nations says it itself

> Today, two thirds of the global population live in a country or area where average fertility is below 2.1 births per woman.

[World Population Prospects 2024, Summary of Results](https://population.un.org/wpp/assets/Files/WPP2024_Summary-of-Results.pdf), July 2024, page 21. The yellow is ours.

![United Nations, World Population Prospects 2024, Summary of Results, page 21, first paragraph of Box 2.2, with one sentence marked in yellow: 'Today, two thirds of the global population live in a country or area where average fertility is below 2.1 births per woman.'](CARD__v3.png)

[That card in words](ALT__v3.txt)

## The numbers

- [1_share_by_year_1950_2026.tsv](proof/tables/1_share_by_year_1950_2026.tsv): the line of the card: for every year the number of countries below 2.1 and the share of the world's people who live there
- [2_every_country_1950_1960_2023.tsv](proof/tables/2_every_country_1950_1960_2023.tsv): every country with its births per woman in 1950, 1960 and 2023 and its people
- [3_people_and_births_2023.tsv](proof/tables/3_people_and_births_2023.tsv): the bars of the second card: all 237 countries and territories in 2023, with births per woman and people, the most populous first

## What this page does not show

- 2023 is the newest year of estimates; the later years in the UN's file are projections and aren't used.
- India decides the last step: it stands at 1.98 births per woman. Without it the share would be about half.
- 2.1 is a rule of thumb. Where many children die the true level is higher. By the stricter measure, daughters who live to replace their mothers, it is 4.3% in 1960 and 71.4% in 2023.
- Too few is said of births, not of today's head count: the world's population still grows, and a country can grow by immigration or because many of its people are young.
- The count takes in territories that are no members of the UN. Of the 193 members it was 5 in 1960 and 98 in 2023.
- The World Bank's series, used for the second count, comes in large part from the UN, too.
- "About half" without India means: if India stood above 2.1, 49% of the world's people would live below it.
- The second card doesn't say that these countries have fewer people each year. India and the United States grew in 2023; China didn't.
- Most populous isn't largest: the order is by people, not by area.
- Indonesia (2.13 births per woman) and Bangladesh (2.16) stand just above the line and aren't counted.
- China is counted as the UN's file has it, without Hong Kong, Macao and Taiwan. They have rows of their own, all below 2.1, and are among "the other 120".
- The UN's file has 343 million people for the United States in 2023, the World Bank's has 337 million. The first three are the same in both.

The same as a file: [LIMITS.md](LIMITS.md)

## Sources

- United Nations, World Population Prospects 2024, demographic indicators: https://population.un.org/wpp/
- United Nations, World Population Prospects 2024, Summary of Results, July 2024, page 21, for the sentence on the third card: https://population.un.org/wpp/assets/Files/WPP2024_Summary-of-Results.pdf
- United Nations, World Population Prospects 2024, Key Messages, July 2024, for what 2.1 means: https://population.un.org/wpp/assets/Files/WPP2024_Key-Messages.pdf
- World Bank, births per woman, for the second count: https://data.worldbank.org/indicator/SP.DYN.TFRT.IN

The saved files that the programs read lie in `proof/`; the full address, the day and the sha256 of each stand in [sources.tsv](sources.tsv).

## How to check it

```
python3 proof/make.py --check
python3 -IB proof/check_v2_v3.py
sha256sum -c MANIFEST.sha256
```

The check counts every printed number again from the saved files, some a second way, with controls that must fail. `proof/make.py` without `--check` makes tables and card anew (Python 3 with matplotlib; the check alone needs only the standard library). The second and third card are drawn again, to the pixel, with Pillow:

```
python3 -IB proof/card_v2.py OUT.png
python3 -IB proof/card_v3.py OUT.png
```
