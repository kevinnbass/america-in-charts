# Italy was no richer per person in 2019 than in 2000

After inflation, output per person in Italy was 0.2% lower in 2019 than in 2000. In America it was 26% higher. By 2025 America was up 40% on 2000 and Italy 9%.

![Output per person in America and Italy, every year from 1970 to 2025, against the year 2000. In 2019 America stands at plus 26%, Italy at 0%. In 2025 America stands at plus 40%, Italy at plus 9%.](CARD.png)

## The numbers

- [growth_to_2025.tsv](proof/tables/growth_to_2025.tsv): growth to 2025 from every start year, for America, France, Italy, Germany and Britain
- [italy_and_america_against_2000.tsv](proof/tables/italy_and_america_against_2000.tsv): the two lines of the card, every year from 1970 to 2025, with the World Bank's figures beside them
- [share_of_america_1970_2025.tsv](proof/tables/share_of_america_1970_2025.tsv): Italy and France as a share of America, every year, at constant and at each year's own prices
- [western_europe_growth_1990_2025.tsv](proof/tables/western_europe_growth_1990_2025.tsv): growth since 1990 and 1975 in 19 countries

## What this page does not show

- It is output (GDP) per person, not pay or wealth.
- Italy didn't stand still in between: up 4.8% by 2007, down 6.7% by 2014, and since 2020 it has grown again.
- Italy's whole output grew 4.7% from 2000 to 2019; its people grew 4.9%.
- Start years: 2019 is no richer than any year from 2000 to 2008. Against 1995 it is 10.6% up.
- It is Italy, not Europe: from 2000 to 2019 the European Union grew 26.7% per person, America 25.6% (World Bank).
- With each year's own prices Italy was 25% behind America in 2000 and 30% behind in 2025, so that gap grew much less.
- The card shows growth against 2000, not levels: two lines lying together mean equal growth, not equal wealth.
- OECD and Eurostat mark a break in Italy's series at 2010. Eurostat's own figure for 2000 to 2019 is 0.2% down, too.
- No source here names a cause.

The same as a file: [LIMITS.md](LIMITS.md)

## Sources

- OECD, annual national accounts, output per person, volume, constant PPPs, opened Dec. 30, 2026: https://data-explorer.oecd.org/
- World Bank, World Development Indicators, updated Dec. 16, 2026: https://data.worldbank.org/indicator/NY.GDP.PCAP.KD
- Eurostat, table nama_10_pc: https://ec.europa.eu/eurostat/databrowser/view/nama_10_pc/default/table

The saved files that the programs read lie in `proof/`; the full address, the day and the sha256 of each stand in [sources.tsv](sources.tsv).

## How to check it

```
python3 proof/build.py --check
sha256sum -c MANIFEST.sha256
```

The check counts every printed number again from the saved files, some a second way, with controls that must fail. `proof/build.py` without `--check` makes tables and card anew (Python 3 with Pillow).
