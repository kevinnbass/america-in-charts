# Sweden's birth rate is the lowest since 1960, after paid leave and cheap day care

**In 1974, when paid leave for both parents began, Sweden had 1.87 children per woman. In 2025 it had 1.42, the lowest since the table starts in 1960. In between it went up and down. Mothers lose less pay than they did: about 48% over the ten years after a first birth in 1976 to 1980, 34% for first births in 2011 to 2015.**

![Children per woman in Sweden every year, 1960 to 2025: 2.17 in 1960, 1.87 in 1974, 1.42 in 2025](CARD.png)

The rate by year: 1.60 in 1978, 2.13 in 1990, 1.50 in 1998 and 1999, 1.98 in 2010, 1.42 in 2025. It is the total fertility rate: how many children a woman would have at the birth rates of that year.

## What mothers lose in pay
![Pay lost by Swedish mothers over the ten years after the first birth: about 48 percent for first births in 1976 to 1980, 34 percent in 2011 to 2015](CARD_2.png)

| First births | Pay lost by mothers | Children per woman, same years |
|---|---|---|
| 1961 to 1965 | 63% | 2.33 |
| 1966 to 1970 | 57% | 2.11 |
| 1971 to 1975 | 51% | 1.88 |
| 1976 to 1980 | 48% | 1.65 |
| 1981 to 1985 | 43% | 1.65 |
| 1986 to 1990 | 44% | 1.95 |
| 1991 to 1995 | 39% | 1.96 |
| 1996 to 2000 | 38% | 1.53 |
| 2001 to 2005 | 40% | 1.69 |
| 2006 to 2010 | 37% | 1.91 |
| 2011 to 2015 | 34% | 1.89 |

The loss is an average over the ten years after the first birth, against what the women would have earned without the child, as the study estimates it. Leave benefits are not counted. Children per woman is the total fertility rate: how many children a woman would have at the birth rates of that year.

**The yardstick changes between the third and the fourth line of the table.** For first births before 1976 the study takes incomes from pension records, where very small incomes count as zero and high ones are capped; from 1976 on it uses the income and tax register. So the post and the card compare from 1976 on.

## What Sweden offers
- 480 days of paid parental leave for a child (660 for twins), shared by the parents; 390 of them are based on income (Swedish Social Insurance Agency).
- Preschools subsidized by taxes and widely available from the age of one (Swedish Institute).
- Since 2002 a cap on day care fees (IFAU 2008:29, page 8).

## What speaks against a big reading
- Across six countries, parents have slightly bigger families where mothers lose less: 2.2 children and a loss of 21% in Denmark, 1.7 and 51% in Austria (`sources/six_countries_kleven_2019.tsv`).
- A Swedish study found about 5% more births over 18 months after day care got cheaper.
- No table here says what the birth rate would have been without these policies. More in `LIMITS.md`.

## Sources
- Anton Sundberg, The child penalty in Sweden, IFAU Working Paper 2024:12, pages 4, 10, 14, 15 and 24
- Eurostat, total fertility rate 1968 to 2024; World Bank 1960 to 2024; Statistics Sweden 2000 to 2025
- Kleven, Landais, Posch, Steinhauer and Zweimüller, Child Penalties Across Countries, March 2019
- Mörk, Sjögren and Svaleryd, Cheaper childcare, more children, IFAU 2008:29
- Swedish Social Insurance Agency and sweden.se

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
