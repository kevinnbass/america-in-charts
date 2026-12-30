# China makes more electricity than America, the EU and India combined

In 2025 China made 10,696 billion kilowatt-hours. The three together made 9,339. In 1980 America alone made eight times as much as China.

![China's electricity since 1980 as a line. It rises above the stacked areas of America, the EU and India in 2023. In 2025: China 10,696, America 4,523, the EU 2,754, India 2,062 billion kilowatt-hours](CARD.png)

| Billion kilowatt-hours | 1980 | 2000 | 2010 | 2022 | 2023 | 2025 |
|---|---:|---:|---:|---:|---:|---:|
| China | 285 | 1,353 | 4,187 | 8,665 | 9,453 | 10,696 |
| America | 2,290 | 3,802 | 4,127 | 4,292 | 4,257 | 4,523 |
| European Union (27) | 1,667 | 2,573 | 2,882 | 2,703 | 2,647 | 2,754 |
| India | 119 | 614 | 955 | 1,741 | 1,941 | 2,062 |
| The three together | 4,076 | 6,990 | 7,964 | 8,737 | 8,845 | 9,339 |
| World | 8,018 | 15,114 | 21,110 | 28,467 | 29,626 | 31,827 |

Net generation, U.S. Energy Information Administration (EIA). 2025 is preliminary. Sums are made before rounding. All 46 years: `tables/generation_1980_2025.tsv`.

- From 2005 to 2025 America's electricity grew 11.5%, from 4,056 to 4,523. China's grew 4.3 times, from 2,494 to 10,696.
- China's coal plants made 5,848 in 2025, more than half of its electricity. Without its coal plants China makes 4,848, still more than America (`tables/coal_and_nuclear.tsv`).
- China makes 33.6% of the world's electricity, America 14.2% (`tables/share_of_world_2025.tsv`).

## Sources
- EIA, International Energy Statistics, release of November 19, 2026. The main count: https://www.eia.gov/international/data/world
- EIA, "Global electricity generation more than doubled from 2000 to 2025", November 27, 2026: https://www.eia.gov/todayinenergy/detail.php?id=68525
- EIA, "After more than a decade of little change, U.S. electricity consumption is rising again", May 13, 2025: https://www.eia.gov/todayinenergy/detail.php?id=65264
- World Bank, population: https://api.worldbank.org/v2/country/USA;CHN;WLD;IND;EUU;JPN;RUS/indicator/SP.POP.TOTL?format=json&per_page=2000&date=1960:2026
- Second count: Ember and Energy Institute, compiled by Our World in Data: https://github.com/owid/energy-data
- Second count: National Bureau of Statistics of China, February 28, 2026: https://www.stats.gov.cn/english/PressRelease/202602/t20260228_1962661.html
- Second count: United Nations, Energy Statistics Yearbook 2023, table 33: https://unstats.un.org/unsd/energystats/pubs/yearbook/2023/t33.pdf

EIA's pages and data were read in copies kept by the Internet Archive. The address, day and checksum of every file, Eurostat's too: `sources.tsv`. The files are in `sources/`.

## How to check
```
python3 build/build.py --check
sha256sum -c MANIFEST.sha256
```

It makes the tables again from the saved files, counts each main number a second way (`tables/second_count.tsv`) and looks for the numbers in this page. It needs Python 3 and pdftotext. `python3 build/build.py` draws the card (needs Pillow).

To see it yourself, open EIA's article of November 27, 2026. It prints 10.7 trillion kilowatt-hours for China, 4.5 for America and 2.1 for India. It doesn't print the EU.

## What speaks against a big reading
- Per person America makes far more: 13,232 kilowatt-hours against 7,604 in China, 1.74 times as much. China has about four times as many people. (China has been ahead of the EU per person since 2022, now 7,604 to 6,093.)
- 54.7% of China's electricity comes from coal.
- America got more efficient. EIA says growing demand was "offset by efficiency improvements and other structural changes in the economy, such as the transition from manufacturing to service sectors". Efficiency comes first in that sentence.
- America did build. From 2005 to 2025 its coal power fell from 2,013 to 737, and other power more than filled the gap. Its output is growing again, about 2% a year since 2020.
- EIA calls its China figure net, but it lies close to China's own gross one. With 6% taken off China's own total (our assumption) and the EU counted gross, China is still 494 ahead of the three.
- More electricity isn't the same as a better life or a stronger country. This page counts kilowatt-hours.

More: [LIMITS.md](LIMITS.md).
