# South Africa is poorer per person than it was in 2008

After inflation, output per person was $6,010 in 2008 and $5,629 in 2025: down 6 percent. The world went up 31 percent.

![South Africa and the world, output per person, 1960 to 2025: South Africa $6,010 in 2008 and $5,629 in 2025, minus 6 percent; the world plus 31 percent](CARD.png)

| Output per person, 2015 dollars | 1960 | 1994 | 2008 | 2025 | 2008 to 2025 |
|---|---:|---:|---:|---:|---:|
| South Africa | $3,993 | $4,258 | $6,010 | $5,629 | -6.3% |
| World | $3,666 | $6,943 | $9,262 | $12,156 | +31.2% |

- From 1994, the year of the first election for all, to 2008 it rose 41 percent.
- From 2014 to 2025 it fell in nine of 12 years.
- Of 89 countries with more than 10 million people and numbers for both years, 78 got richer from 2008 to 2025. Six more such countries have no numbers for both years.

Every year: `tables/output_per_person.tsv`. Every one of the 89 countries: `tables/countries_over_10_million_2008_to_2025.tsv`.

## Sources
- World Bank, "GDP per capita (constant 2015 US$)", version of December 16, 2026: https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.KD?format=json&per_page=20000
- World Bank, "Poverty headcount ratio at $3.00 a day (2021 PPP)": https://api.worldbank.org/v2/country/ZAF/indicator/SI.POV.DDAY?format=json&per_page=100
- United Nations, National Accounts Main Aggregates, the second count: https://unstats.un.org/unsd/amaapi/api/file/12
- FAnews, "Revised GDP figures released by Stats SA", October 29, 2026: https://www.fanews.co.za/article/economy/43/general/1198/revised-gdp-figures-released-by-stats-sa/45101
- Growth Lab at Harvard University, "Growth Through Inclusion in South Africa", November 2023, pages 20, 49 and 51: https://growthlab.hks.harvard.edu/wp-content/uploads/2023/11/2023-11-cid-wp-434-south-africa-growth-through-inclusion.pdf
- South African Government, "History": https://www.gov.za/about-sa/history

Every address with its day and checksum: `sources.tsv`. Of the web pages and the two reports only the passages we used are kept, in `build/sources/web_passages.tsv`, `build/sources/harvard_growth_through_inclusion_2023_extract.txt` and `build/sources/worldbank_poverty_outlook_south_africa_2023_extract.txt`.

## How to check
```
python3 build/build.py --check
sha256sum -c MANIFEST.sha256
```

It makes the tables again from the saved files, counts each number a second way and looks for the quoted passages in the extracts of the two reports. It needs Python 3. `python3 build/build.py` draws the card (needs Pillow).

By hand: open the World Bank series and compare ZAF and WLD for 2008 and 2025.

## What speaks against a big reading
- **The 6 percent can shrink.** In October 2026 the statistics office found an economy about 5 percent bigger. The new numbers for the years before 2018 come out in 2027. If all of the addition were new since 2008, 2025 would still be about 1 to 2 percent under 2008 (our sum).
- **Output is not how people live.** People under $3 a day fell from 37 percent in 2008 to 17 percent in 2022. Life expectancy rose from 56 in 2008 to 66 in 2024.
- **South Africa is richer than in 1994**, by 32 percent per person.
- **The chart proves no cause.** The Harvard report explains why growth slowed, not why output fell. Electricity is the first thing it points to, not the only one.
- Two of the nine bad years are tiny: 2018 (-0.14 percent) and 2025 (-0.21 percent).

More: [LIMITS.md](LIMITS.md).
