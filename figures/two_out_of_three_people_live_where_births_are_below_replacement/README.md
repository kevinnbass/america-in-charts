# Two out of three people now live where too few babies are born to replace the parents

In 1960 one person in 25 lived in a country with fewer than 2.1 births per woman, the level at which children replace their parents. In 2023, the newest year of estimates, it was two out of three. Every country and every year is counted from the United Nations' own file.

![Share of the world's people who live in countries with fewer than 2.1 births per woman, every year from 1950 to 2023: one in 25 in 1960, two out of three in 2023.](CARD.png)

## The numbers

- [1_share_by_year_1950_2026.tsv](proof/tables/1_share_by_year_1950_2026.tsv): the line of the card: for every year the number of countries below 2.1 and the share of the world's people who live there
- [2_every_country_1950_1960_2023.tsv](proof/tables/2_every_country_1950_1960_2023.tsv): every country with its births per woman in 1950, 1960 and 2023 and its people

## What this page does not show

- 2023 is the newest year of estimates; the later years in the UN's file are projections and aren't used.
- India decides the last step: it stands at 1.98 births per woman. Without it the share would be about half.
- 2.1 is a rule of thumb. Where many children die the true level is higher. By the stricter measure, daughters who live to replace their mothers, it is 4.3% in 1960 and 71.4% in 2023.
- Too few is said of births, not of today's head count: the world's population still grows, and a country can grow by immigration or because many of its people are young.
- The count takes in territories that are no members of the UN. Of the 193 members it was 5 in 1960 and 98 in 2023.
- The World Bank's series, used for the second count, comes in large part from the UN, too.

The same as a file: [LIMITS.md](LIMITS.md)

## Sources

- United Nations, World Population Prospects 2024, demographic indicators: https://population.un.org/wpp/
- World Bank, births per woman, for the second count: https://data.worldbank.org/indicator/SP.DYN.TFRT.IN

The saved files that the programs read lie in `proof/`; the full address, the day and the sha256 of each stand in [sources.tsv](sources.tsv).

## How to check it

```
python3 proof/make.py --check
sha256sum -c MANIFEST.sha256
```

The check counts every printed number again from the saved files, some a second way, with controls that must fail. `proof/make.py` without `--check` makes tables and card anew (Python 3 with matplotlib; the check alone needs only the standard library).
