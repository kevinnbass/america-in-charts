# Baptisms and funerals: Catholic Church in Germany, 1953 to 2025, and three other churches

**In 1964 the Catholic Church in Germany counted 513,500 baptisms and 259,700 funerals, almost two baptisms for every funeral. In 2025 it counted 109,047 baptisms and 203,527 funerals, almost two funerals for every baptism.**

![Baptisms and funerals in the Catholic Church in Germany, every year from 1953 to 2025: 513,500 baptisms and 259,700 funerals in 1964, 109,047 and 203,527 in 2025](CARD.png)

| Year | Baptisms | Funerals | Baptisms per 100 funerals |
|---|---|---|---|
| 1953 | 372,919 | 234,163 | 159 |
| 1960 | 473,226 | 262,000 | 181 |
| 1964 | 513,500 | 259,700 | 198 |
| 1970 | 368,518 | 295,800 | 125 |
| 1973 | 272,288 | 293,059 | 93 |
| 1980 | 257,584 | 288,135 | 89 |
| 1990 | 299,796 | 297,860 | 101 |
| 2000 | 232,920 | 268,611 | 87 |
| 2010 | 170,339 | 252,965 | 67 |
| 2019 | 159,043 | 233,937 | 68 |
| 2024 | 116,274 | 213,046 | 55 |
| 2025 | 109,047 | 203,527 | 54 |

Every year: `tables/1_catholic_baptisms_and_funerals_germany_1953_2025.tsv`.

## What it means in plain words
- **Baptisms fell by 79% from 1964 to 2025, funerals by 22%.** So the gap didn't open because there were more funerals.
- **The lines crossed in 1973.** From 1988 to 1991 there were a few more baptisms than funerals again. Since 1992 funerals have been ahead in every year.
- **Two things went down together.** Germany had 1,357,304 births in 1964 and 677,117 in 2024, half as many. And for every 100 births there were 38 Catholic baptisms in 1964 and 17 in 2024 (`tables/3_catholic_baptisms_per_100_births_germany.tsv`).

## Four churches, all ages
![Funerals for every 100 baptisms: Protestant Church in Germany 197, Catholic Church in Germany 187, Church of England 142, Catholic Church in the United States 62](CARD_2.png)

| Church | Year | Baptisms, all ages | Funerals | Funerals per 100 baptisms |
|---|---|---|---|---|
| Protestant Church, Germany | 2024 | 113,586 | 223,465 | 197 |
| Catholic Church, Germany | 2025 | 109,047 | 203,527 | 187 |
| Church of England | 2025 | 58,000 | 82,200 | 142 |
| Catholic Church, United States | 2024 | 565,733 | 350,028 | 62 |

- **Church of England:** 423,000 baptisms in 1960 (412,000 infants and 11,000 others), 58,000 in 2025. For children under five alone it's 39,600 baptisms in 2025, and 2.08 funerals for each.
- **Catholics in America:** 1,089,000 baptisms of infants in the column for 1970. In the column for 2025 it's 471,717 infants and 59,515 older children, 531,232 together. Weddings went from 426,309 to 107,271. People who call themselves Catholic in surveys went from 54.1 to 73.7 million. Each column holds the baptisms, weddings and funerals of the year before.

## What the other side says
- **The gap is mostly people leaving, not missing babies.** In 2025, 307,149 people left the Catholic Church in Germany, more than three times the number of funerals minus baptisms (94,480). Parents who left don't ask for a baptism.
- **More adults are being baptized.** In the Church of England it was 7,300 in 2019 and 9,900 in 2025. Its report says that the number in 2025 may well be the highest ever.

## What speaks against a big reading
- **1964 is the top of the baby boom.** It has the most baptisms of all 73 years. In 1953 it was 159 baptisms for 100 funerals, in 1960 about 181.
- **Funerals are of people baptized long ago.** They say how large the church once was, and baptisms say how many come in.
- **These are church acts, not births and deaths.** A falling number of baptisms isn't a falling number of children by itself. Births in Germany halved, and baptisms fell further.
- **The Catholic Church in America still has more baptisms than funerals.**
- **No cause is shown here.** The tables count baptisms and funerals. They don't say why parents came or didn't come.

More in `LIMITS.md`.

## Sources
- fowid (Forschungsgruppe Weltanschauungen in Deutschland), Kirchliches Leben der katholischen Kirche 1953-2024, August 19, 2025: https://fowid.de/meldung/kirchliches-leben-katholischen-kirche-1953-2024
- German Bishops' Conference, Zahlen und Fakten 2025/26, July 2026, pages 76 and 77, and its table of baptisms 1990 to 2025
- German Bishops' Conference, Statistische Daten 1998, 2003 and 2005, section 1.5 and figure 7
- Evangelical Church in Germany, Die Äußerungen des kirchlichen Lebens 2024, workbook, time series 1
- Church of England, Statistics for Mission 2025, tables 4 and 10; Church Statistics 2002, table 17
- Center for Applied Research in the Apostolate (CARA) at Georgetown University, Frequently Requested Church Statistics, sheet US

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again from the rows in `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
