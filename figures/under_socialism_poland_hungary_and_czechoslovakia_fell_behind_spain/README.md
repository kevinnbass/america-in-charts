# Under socialism they fell behind Southern Europe. Then they dropped it

In 1950 Poland, Hungary and Czechoslovakia were richer than Spain, Portugal and Greece. After 40 years of socialism they were poorer than all three. Today Poland, Hungary, Czechia and Slovakia are richer than Greece.

![Income per person in Czechoslovakia, Poland, Hungary and the Soviet Union, 1950 to 2018, with the average of Spain, Portugal and Greece as 100. Poland goes from 119 in 1950 to 53 in 1989 and 100 in 2018](CARD.png)

| Income per person, 2011 dollars | 1950 | 1989 | 2018 |
|---|---:|---:|---:|
| Spain | 3,464 | 18,359 | 31,497 |
| Portugal | 3,325 | 16,533 | 27,036 |
| Greece | 3,052 | 16,117 | 23,451 |
| **Czechoslovakia** | 5,581 | 13,976 | 29,601 |
| **Hungary** | 3,953 | 11,003 | 25,623 |
| **Poland** | 3,900 | 9,060 | 27,455 |
| **Soviet Union** | 4,529 | 11,336 | 19,539 |

For states that broke up, the source adds up the successors. The picture measures against the average of the three southern countries. Against Spain alone:

| Percent of Spain's income | 1929 | 1950 | 1973 | 1989 |
|---|---:|---:|---:|---:|
| Poland | 81 | 113 | 73 | 49 |
| Hungary | 95 | 114 | 77 | 60 |
| Czechoslovakia | 116 | 161 | 96 | 76 |

The newest edition of the same database, of 2023, has the same crossing (`tables/edition_of_2023.tsv`). In 2022 Poland had 95 percent of Spain's income in it.

Poland lost 16 percent of its income from 1989 to 1991. Then it climbed:

| European Union = 100 | 1995 | 2025 |
|---|---:|---:|
| Czechia | 78 | 92 |
| Poland | 44 | 80 |
| Hungary | 52 | 75 |
| Slovakia | 49 | 75 |
| Spain | 91 | 93 |
| Portugal | 81 | 82 |
| Greece | 85 | 71 |

## What speaks against a big reading
- **Spain was still down from its civil war in 1950.** In 1929 it was ahead of Poland and Hungary. All three socialist countries still lost ground to it from 1929 to 1989, as the table shows.
- **Incomes in planned economies are estimates.** Four of the five Maddison series we compared show the crossing, the newest among them. The fifth (2018, multiple benchmarks) doesn't, at either end: it puts Poland and Hungary behind Spain already in 1950, and Czechoslovakia and the Soviet Union ahead of all three southern countries in 1989.
- **It is no law about every socialist country.** Romania gained on Southern Europe before 1989 in the edition used here. Yugoslavia stood at 69 percent of the southern average in 1950, 73 in 1980 and 58 in 1989: its loss came in the 1980s.
- **East Germany has no number of its own in the source.** By one estimate it was ahead of Spain in 1950, by another a little behind. By both it was behind at the end. See LIMITS.md.
- **The south had state control, too.** Portugal's constitution of 1976 speaks of "a path towards a socialist society", and the country had nationalised property after April 1974.
- **The first years after socialism were a deep fall,** and Greece's fall since 2009 is part of why it is behind today.
- **A chart shows no cause.** The reasons given are the World Bank's: "near-complete state ownership", and firms with "little reason to use inputs efficiently" (1996, page 5).

More: [LIMITS.md](LIMITS.md).

## Sources
- Income: Maddison Project Database 2020, University of Groningen, by Jutta Bolt and Jan Luiten van Zanden: https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2020
- The 2023 edition, as published by Our World in Data: https://ourworldindata.org/grapher/gdp-per-capita-maddison-project-database
- European Union = 100: Eurostat, prc_ppp_ind_1, updated Dec. 17, 2026: https://ec.europa.eu/eurostat/databrowser/view/prc_ppp_ind_1/default/table
- World Bank, "World Development Report 1996: From Plan to Market", pages 4 and 5: https://documents.worldbank.org/curated/en/917191468155732199/text/158920REPLACEMENT0WDR01996.txt
- World Bank, income per person, 2021 dollars: https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.PP.KD?format=json&per_page=20000
- The end of the dictatorships in Spain, Portugal and Greece: https://european-union.europa.eu/principles-countries-history/history-eu/1970-79_en
- Portugal's constitution, 2005 version: https://www.constituteproject.org/service/html?cons_id=Portugal_2005&lang=en

The database asks that the original papers be cited when its numbers are drawn. Its sheet "Sources" names these for the countries on this page:
- Spain, 1850 to 2016: Prados de la Escosura, L. (2017), Spanish Economic Growth, 1850-2015.
- Czechoslovakia, 1833 to 1938: Prados de la Escosura, L. (2009), "Lost Decades? Economic Performance in Post-Independence Latin America", Journal of Latin America Studies 41 (updated data).
- Greece, 1833 to 1913: Kostelenos, G., et al. (2007), Gross Domestic Product 1830-1939.
- Poland, 1409 to 1913: Malinowski, M. and Van Zanden (2017), "National income and its distribution in preindustrial Poland in a global perspective", Cliometrica 11(3).
- Soviet Union, 1885 to 1913: Gregory, P. R. (1982), Russian National Income, 1885-1913. 1913 to 1928: Markevich, A. and Harrison, M. (2011), "Great War, Civil War, and Recovery", Journal of Economic History 71(3).
- Soviet Union, Yugoslavia and Bulgaria, 1952 to 2008: Milanovic (2011), estimates provided to the Maddison Project.
- Romania, 1862 to 1995: Axenciuc, V. (2012), Produsul intern brut al Romaniei, vol. 1.

Every address, day and checksum: `sources.tsv`. Of the World Bank's report of 1996 only the passages we used are kept, in `sources/world_bank_from_plan_to_market_1996_extract.txt`.

## How to check
```
python3 build/build.py --check
sha256sum -c MANIFEST.sha256
```

It makes every table again from the saved files, counts the main numbers a second way and looks for the quotations. `python3 build/build.py` draws the card (needs Pillow).

By hand: open `sources/mpd2020.xlsx`, sheet "GDP pc", rows 1950 and 1989, columns POL, HUN, CSK, ESP, PRT, GRC.
