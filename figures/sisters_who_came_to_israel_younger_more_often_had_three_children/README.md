# Sisters who came to Israel younger more often had three children or more

**Girls came to Israel from the Soviet Union in 1990 and 1991, at ages from seven to 17. Compared with her own sister, a girl who was ten years younger on arrival was about nine points more likely to have three children or more by 35, and about 33 points more likely to be married to somebody born in Israel. She had her first child 1.7 years later.**

![Sisters who came from the Soviet Union as girls, what changes by 35 for the one who was ten years younger: chance of three or more children up 9 points, chance of a husband born in Israel up 33 points, first child 1.7 years later; children per woman when they left: Soviet Union about 2, Israel about 3](CARD.png)

| Ten years younger on arrival, by 35 | Who is compared | Change | Range |
|---|---|---:|---:|
| Three or more children | sisters | +9.4 points | 4.9 to 13.9 |
| Three or more children | all women who came as girls | +6.0 points | 3.8 to 8.2 |
| Married to somebody born in Israel | sisters | +32.9 points | 28.6 to 37.2 |
| First child later | sisters | 1.7 years | 1.3 to 2.1 |
| Number of children | sisters | +0.21 | 0.11 to 0.31 |
| Number of children | all women who came as girls | +0.05 | |
| Number of children by 39 | all women who came as girls, 11 to 17 years old | +0.12 | 0.02 to 0.22 |

The study gives the change for one year. We multiplied by ten, as its authors do in their text. Women born in Israel in the same years are the yardstick, without the ultra-Orthodox: 35 percent of them had three children or more by 35. More rows: `tables/1_ten_years_younger_at_arrival.tsv`.

In the late 1980s the rate was about two children per woman in the Soviet Union and about three in Israel (page 3 of the study).

## The language
Among the women who took the test for the university, each year younger on arrival meant 0.42 points more with three or more children by 35. With the language of the test counted in, that is gone (-0.30, which can't be told from zero). The study concludes that knowing Hebrew "plays an important role" in family formation and births (pages 23 to 25, table A4).

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the card (needs Pillow). Addresses and checksums: `sources.tsv`.

What speaks against a big reading: `LIMITS.md`.
