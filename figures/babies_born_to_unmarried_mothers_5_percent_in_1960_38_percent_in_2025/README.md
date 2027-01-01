# 1 in 19 babies had an unmarried mother in 1960. In 2025 it was almost 4 in 10.

**In 1960, 5.3% of the babies born in America had an unmarried mother. In 2025 it was 38.3%. The highest year was 2009 with 41.0%.**

![Share of babies born to unmarried mothers, 1940 to 2025: 5% in 1960, 38% in 2025](CARD.png)

| | 1940 | 1960 | 1980 | 1996 | 2009 | 2025 |
|---|---|---|---|---|---|---|
| Babies born to unmarried mothers | 3.8% | 5.3% | 18.4% | 32.4% | 41.0% | 38.3% |
| Babies born to a married mother | | 4.03 million | 2.95 million | 2.63 million | 2.44 million | 2.23 million |

"Unmarried" is what the birth certificate says at the time of the birth. Divorced and widowed mothers count as unmarried.

## Babies with a married mother
![Babies born to a married mother, 1960 to 2025: 4.0 million in 1960, 2.2 million in 2025](CARD_2.png)

## Four answers
- **Hard times.** In 1940, at the end of the Great Depression, the share was 3.8%.
- **Teenage mothers.** In 2025, 92% of the babies of unmarried mothers had a mother of 20 or older.
- **The parents live together.** From 2014 to 2018, 26% of all babies had a mother who lived with a partner, and 16% a mother who lived with none (mothers under 40). That's about 6 in 10 of the babies of unmarried mothers. In a study of births of 1998 to 2000 in big cities, 45% of the couples who lived together at the birth weren't a couple five years later.
- **It's coming down.** True since 2009, by 2.7 points. 2025 is the lowest share since 2005.

## What Congress wrote in 1996
The Personal Responsibility and Work Opportunity Reconciliation Act begins with the finding "Marriage is the foundation of a successful society". One of its goals is to "prevent and reduce the incidence of out-of-wedlock pregnancies". It says that "if the current trend continues, 50 percent of all births by the year 2015 will be out-of-wedlock". In 2015 it was 40.3%. The share was level with 1996 in 1997 and has been above it in every year since 1998.

## Where the numbers come from
- **1940 to 2013:** Congressional Research Service, from the tables of the National Center for Health Statistics.
- **1980 to 2023:** the federal children's report, America's Children. In all 34 shared years it prints the same percent.
- **2023 to 2025:** the birth reports of the National Center for Health Statistics.
- **Babies with a married mother:** all births minus births to unmarried women. For 2013 to 2022 it is worked out from the printed percent and good to about 2,000 babies.

Addresses, days and checksums: `sources.tsv`. Every year: `tables/`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).

What speaks against a big reading: `LIMITS.md`.
