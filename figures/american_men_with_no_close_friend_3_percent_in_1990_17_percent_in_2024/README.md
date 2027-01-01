# 3% of American men had no close friend in 1990. In 2024 it was 17%

**In January 1990, 3% of American men told Gallup they had no close friend. In 2024, 17% said so to the Survey Center on American Life. The share of men with six or more close friends went from 55% in 1990 to 27% in 2021.**

![Of 100 men, 3 had no close friend in 1990 and 17 in 2024](CARD.png)

| No close friend | Men | Women | All adults |
|---|---|---|---|
| Gallup, January 1990, by phone | 3% | 2% | 3% |
| Survey Center on American Life, May 2021, online | 15% | 10% | 12% |
| Pew Research Center, July 2023, online | 9% | 8% | 8% |
| Survey Center on American Life, 2024 | 17% | 16% | 17% |
| Pew Research Center, September 2024, mostly online | 20% | 17% | 18% |

## Six or more close friends
![Of 100 men, 55 had six or more close friends in 1990 and 27 in 2021](CARD_2.png)

Men: 55%, then 27%. Women: 41%, then 24%. All adults: 47% in 1990, 54% in 2001 and 45% in 2003 (Gallup), 25% in 2021 (Survey Center), 24% in 2023 (Pew).

## Men with and without a college degree
In 2024, 11% of men with a degree had no close friend, and 21% of men without one.

## The surveys were taken in different ways
- **Gallup, 1990, by phone:** "Not counting your relatives, about how many close friends would you say you have?"
- **Survey Center, 2021, online:** "Now, thinking only about friends you are close to, not counting your relatives, about how many close friends would you say you have?" It came after 34 questions on feelings and friends.
- **Pew, 2023, online:** "Not counting your family, how many close friends do you have?" 9% of men said none.
- **Pew, 2024, mostly online:** "Not counting your family, do you have any close friends?" 20% of men said no.

The four later counts of men run from 9% to 20%. The lowest is above 1990.

Addresses, days and checksums: `sources.tsv`. Every number with its source: `sources/close_friends_every_number.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).

What speaks against a big reading: `LIMITS.md`.
