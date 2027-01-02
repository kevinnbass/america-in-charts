# America filed the most patent applications abroad in 2025: 220,183. China was third with 135,541

**Applicants based in the United States filed at least 220,183 patent applications at foreign patent offices in 2025, more than those of any other country. Japan came second with 178,719 and China third with 135,541. America has led this list since 2013, says the World Intellectual Property Organization (WIPO), the United Nations agency for innovation and intellectual property.**

![Bar chart of patent applications filed at foreign patent offices in 2025, the top 10 countries: United States 220,183, Japan 178,719, China 135,541, South Korea 109,905, Germany 65,859, Switzerland 31,444, United Kingdom 27,427, France 27,204, Canada 19,774, Netherlands 17,521](CARD.png)

[The table behind this chart](tables/filed_abroad_2025.tsv) · [The chart in words](ALT.txt) · [What this page does not show](LIMITS.md)

## Two years side by side

| Filed abroad by applicants based in | 2024, as printed in the 2025 report | 2025, as printed in the 2026 report |
| --- | ---: | ---: |
| United States (at least) | 231,536 | 220,183 |
| Japan | 181,963 | 178,719 |
| China | 123,714 | 135,541 |
| South Korea | 99,936 | 109,905 |
| Germany | 68,378 | 65,859 |
| Switzerland | 29,907 | 31,444 |
| United Kingdom | 29,290 | 27,427 |
| France | 27,976 | 27,204 |
| Canada | 19,844 | 19,774 |
| Netherlands | 17,466 | 17,521 |

The same ten countries stood in the same order in both years. The tables: [2025](tables/filed_abroad_2025.tsv), [2024](tables/filed_abroad_2024.tsv).

## Why count the ones filed abroad
WIPO writes in the 2026 report: “Filing patents in multiple jurisdictions is costly and time-consuming, so applicants tend to be selective about filing outside their domestic jurisdiction.” A count of all applications, those at home included, gives another order:

| 2025 | All applications | At home | Abroad |
| --- | ---: | ---: | ---: |
| China | 1,910,431 | 1,774,890 | 135,541 |
| United States | 489,766 | 269,583 | 220,183 |
| Japan | 466,301 | 287,582 | 178,719 |

## What speaks against a big reading
- **America's number is falling and China's is rising.** WIPO gives –5.5% for America in 2025, its third yearly fall in a row, and +8.7% for China. China's filings abroad grew 3.3-fold from 2015 to 2025.
- **In all applications China is far ahead:** 1,910,431 against America's 489,766.
- **These are applications.** An application isn't a patent yet.
- **The count by country has gaps.** About 48,300 applications of 2025 came without a country. That is less than America's lead over China, 84,642, and more than its lead over Japan, 41,464. WIPO itself ranks America first.

More: [LIMITS.md](LIMITS.md).

## Sources

| Paper | Day | For |
| --- | --- | --- |
| [WIPO, World Intellectual Property Indicators 2026](https://www.wipo.int/edocs/pubdocs/en/wipo-pub-941-2026-en-world-intellectual-property-indicators-2026.pdf) | 2026, opened January 2, 2027 | the numbers for 2025: printed page 12, figure 1.4; printed page 11; table A62, from printed page 57; the cost: printed page 17, note 4 |
| [WIPO, World Intellectual Property Indicators 2025](https://www.wipo.int/edocs/pubdocs/en/wipo-pub-941-2025-en-world-intellectual-property-indicators-2025.pdf) | November 12, 2025, opened January 2, 2027 | the numbers for 2024: printed page 13; table A60 |

The checksum of each copy: [sources.tsv](sources.tsv). Every quotation with its page: [tables/quotations.tsv](tables/quotations.tsv). Both reports are WIPO's, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); the chart and the tables here are ours. The Secretariat of WIPO assumes no liability or responsibility with regard to the transformation or translation of the original content.

## How to check it

```
python3 -IB build/count.py --check
python3 -IB build/count.py --check --papers FOLDER
python3 -IB build/draw.py OUT.png
sha256sum -c MANIFEST.sha256
```

The first holds every number of this page, of the limits and of the chart in words against the tables, and draws the chart again. The second also reads the two reports, saved under the names in `sources.tsv`: it takes all twenty numbers out of WIPO's sentences, takes five countries of each year a second way out of its country table, and looks up every quotation. It needs `pdftotext`. The third draws the chart and needs Pillow.

By hand: open the 2026 report at table A62 and take the row “United States of America”. 489,766 applications in all, less 269,583 at home, leaves 220,183.
