# Wives got two of every three American divorces in the 20 years after the Civil War

**From 1867 to 1886, American courts granted 328,716 divorces. 216,176 of them, two of every three, went to the wife.** From 1887 to 1906 it was 66.6%, in 1924 it was 68.5%.

![Of every 100 divorces, granted to the wife and to the husband: 66 and 34 in 1867 to 1886, 67 and 33 in 1887 to 1906, 69 and 31 in 1924](CARD.png)

| Years | Divorces | Granted to the husband | Granted to the wife |
|---|---|---|---|
| 1867 to 1871 | 53,574 | 19,125 (35.7%) | 34,449 (64.3%) |
| 1872 to 1876 | 68,547 | 23,130 (33.7%) | 45,417 (66.3%) |
| 1877 to 1881 | 89,284 | 30,786 (34.5%) | 58,498 (65.5%) |
| 1882 to 1886 | 117,311 | 39,499 (33.7%) | 77,812 (66.3%) |
| 1867 to 1886 | 328,716 | 112,540 (34.2%) | 216,176 (65.8%) |
| 1887 to 1906 | 945,625 | 316,149 (33.4%) | 629,476 (66.6%) |
| 1906 | 72,062 | 23,455 (32.5%) | 48,607 (67.5%) |
| 1916 | 108,702 | 33,809 (31.1%) | 74,893 (68.9%) |
| 1922 | 147,775 | 47,359 (32.0%) | 100,416 (68.0%) |
| 1923 | 164,479 | 52,999 (32.2%) | 111,480 (67.8%) |
| 1924 | 168,312 | 52,984 (31.5%) | 115,328 (68.5%) |

## What it means
Wives getting most of the divorces is not something of our time. It was so in the first five years that the government counted, 1867 to 1871, before the telephone was patented in 1876. The Census Bureau in 1909, on the years 1887 to 1906: "In other words, divorces obtained by the wife are twice as numerous as those obtained by the husband."

## Why more divorces went to wives
To whom a divorce was granted isn't the same as who wanted the marriage to end. The report of 1909 gives a partial explanation, which it calls probable: "without any reference to the question of which party is the more frequently responsible for the marital unhappiness that leads to divorce the wife has a legal ground for divorce more frequently than the husband."

Its first example is money: "Notably there is nonsupport or neglect to provide, which, for the husband seeking divorce, is not ordinarily an available ground, although the present investigation found 6 cases in the state of Utah in which the husband obtained a divorce for neglect to provide."

![Divorces for neglect to provide alone, 1887 to 1906: 34,664 granted to the wife, 6 to the husband](CARD_2.png)

| Ground, 1887 to 1906 | Granted to the husband | Granted to the wife |
|---|---|---|
| Adultery | 90,890 | 62,869 |
| Cruelty | 33,178 | 173,047 |
| Desertion | 156,283 | 211,219 |
| Drunkenness | 3,436 | 33,080 |
| Neglect to provide | 6 | 34,664 |
| Combinations of these causes | 14,330 | 74,519 |
| All other causes, with unknown | 18,026 | 40,078 |

Husbands got more divorces than wives on one of the common grounds, adultery.

The report for 1924 adds a second explanation: "where each party desires divorce, the wife probably more often than the husband makes the application, since a cause for which she would be granted a divorce might reflect less unfavorably upon the characters of the parties than would a charge brought by the husband."

## The South
"In four of the Southern states more divorces were granted to the husbands than to the wives." From 1887 to 1906 the husband got 52.1% in Virginia, 58.2% in North Carolina, 57.4% in Alabama and 58.4% in Mississippi. South Carolina had repealed its divorce laws in 1878.

## A newer count, of something else
For 1987 the National Center for Health Statistics counted who **filed**, in 31 states and Washington, D.C.: the wife in 60.7% of the divorces, the husband in 32.7%, both together in 6.5%. In 1975, the first year of that table, it was the wife in 67.2%. Who filed and who was granted the divorce are two measures, so the two series aren't one line. Every year: `tables/4_who_filed_1975_to_1987_percent.tsv`.

## What speaks against a big reading
- Granted isn't wanted. The courts' records name who got the decree, not who left or whose fault it was.
- The law shaped the count: wives had more grounds to sue on.
- Divorce was rare. 328,716 in 20 years is about 16,000 a year for the whole country.
- It was not so everywhere: 53.1% to the wife in the South Atlantic states, 72.3% in the West (1887 to 1906).

More in `LIMITS.md`.

## Sources
- **1867 to 1906:** Census Bureau, Marriage and Divorce, 1867-1906, Part I, 1909, pages 24 to 28, 86 to 88 and 94: https://archive.org/details/isbn_0313206961_1
- **1916:** Census Bureau, Marriage and Divorce, 1916, 1919, table 5: https://archive.org/details/cu31924081073839
- **1922 to 1924:** Census Bureau, Marriage and Divorce, 1924, page 20, table 10: https://archive.org/details/marriagedivorce100unit_0
- **1975 to 1987:** National Center for Health Statistics, Supplements to the Monthly Vital Statistics Report: Advance Reports, 1987, September 1990, divorce report, page 5 and table 12 on page 15: https://www.govinfo.gov/content/pkg/GOVPUB-HE20_6200-PURL-gpo106054/pdf/GOVPUB-HE20_6200-PURL-gpo106054.pdf

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` adds husband and wife in every row, adds the single years and the grounds up to the printed totals, works out each percentage again and stops on any changed digit. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open the 1909 report at page 24.
