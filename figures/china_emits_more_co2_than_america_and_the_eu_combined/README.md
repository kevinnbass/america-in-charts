# China emits more CO2 than America and the European Union combined

In 2024 China emitted 13.1 billion tons of CO2. America and the European Union together emitted 7.1. Charged for what they buy, it is 10.9 against 8.7. From 2000 to 2024 the yearly emissions of America and the EU fell by 2.4 billion tons, 25%, and China's rose by 9.5.

![Yearly CO2 emissions from 1970 to 2024, two lines. China rises from 0.9 to 13.1 billion tons and passes America and the EU combined in 2010. America and the EU together stand at 8.1 in 1970, 9.5 in 2000 and 7.1 in 2024.](CARD.png)

## The numbers

- [co2_1970_2024.tsv](proof/tables/co2_1970_2024.tsv): the two lines of the card, every year from 1970 to 2024, with America and the EU apart, in million tons
- [co2_by_buyer.tsv](proof/tables/co2_by_buyer.tsv): CO2 by what is bought, China against America and the EU, every year from 1990 to 2024, in million tons
- [co2_per_person.tsv](proof/tables/co2_per_person.tsv): CO2 per person in China, America and the EU, every year from 1970 to 2024, in tons

## What this page does not show

- An American still emits more than a Chinese person: 13.6 tons against 9.3 in 2024. In the EU, 5.5. America and the EU together are at 9.0 tons a person.
- Counted by what is bought, the order per person turns around: 11.0 tons a person in America and the EU, 7.7 in China (2024).
- Over the whole record America and the EU have each emitted more than China. From 1850 to 2025: America 439 billion tons, the EU 303, China 298 (Global Carbon Budget).
- "Over three tons for every ton they cut" belongs to the start year 2000. It is 6.3 from 1990, 2.8 from 2005, 2.3 from 2007.
- The quarter is the two together, and it is what they emit at home. America alone cut 22%, the EU 31%. By what they buy, the two cut 16.5%.
- It is the EU's 27 countries of today, not Europe. With all of Europe, Russia and Britain included, America and Europe are ahead by what is bought: 11.1 billion tons against China's 10.9 (2024).
- China's CO2 grew 0.1% in 2025, and the Global Carbon Budget projects a decrease of 0.9% in 2026.
- The card ends in 2024, the newest year in the World Bank's file. The Global Carbon Budget has 12.4 billion tons against 7.4 in 2025.
- The two sources differ on the year China went ahead. In the Global Carbon Budget it passes them in 2011, not 2010; by what is bought, for good in 2018.
- What each country buys is an estimate from trade figures, not a measurement. That series runs from 1990 to 2024.
- It is CO2 alone, without other greenhouse gases and without forests and land use. The Global Carbon Budget leaves fuel for international ships and flights out of every country's figure.
- The World Bank takes its figures from EDGAR, the European Commission's database. Its description names EDGAR's 2024 edition, though the file itself has figures for 2024.

The same as a file: [LIMITS.md](LIMITS.md)

## Sources

- World Bank, CO2 emissions without land use, by country, file updated Dec. 16, 2026: https://api.worldbank.org/v2/country/all/indicator/EN.GHG.CO2.MT.CE.AR5?format=json&per_page=20000
- World Bank, the same per person, file updated Dec. 16, 2026: https://api.worldbank.org/v2/country/all/indicator/EN.GHG.CO2.PC.CE.AR5?format=json&per_page=20000
- World Bank, description of the series: https://api.worldbank.org/v2/indicator/EN.GHG.CO2.MT.CE.AR5?format=json
- Global Carbon Budget 2026, the page with the data: https://globalcarbonbudget.org/data-hub/the-latest-gcb-data-2026/
- Global Carbon Budget 2026, national fossil carbon emissions, workbook (Friedlingstein et al. 2026): https://globalcarbonbudget.org/download/3703/?tmstv=1793961822
- Global Carbon Budget, news of Nov. 10, 2026: https://globalcarbonbudget.org/fossil-co2-emissions-decrease-in-2026/

The saved files that the programs read lie in `proof/`; the full address, the day and the sha256 of each stand in [sources.tsv](sources.tsv).

## How to check it

```
python3 proof/build.py --check
sha256sum -c MANIFEST.sha256
```

The check counts every printed number again from the saved files, some a second way, with controls that must fail. `proof/build.py` without `--check` makes tables and card anew (Python 3 with Pillow).
