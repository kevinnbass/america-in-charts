# Family, friends or church: from 52% of couples to 27%

**Of the couples who met in the 1950s, 51.5% met through family, friends or church. Of those who met from 2015 to 2022, it was 27.1%. Through family alone it went from 22.6% to 5.4%.**

![Share of couples who met through family, friends or church, by the years they met: 52% in the 1950s, 27% from 2015 to 2022](CARD.png)

| Met through | 1950s | 1960s | 1980s | 2000s | 2015 to 2022 |
|---|---|---|---|---|---|
| Family, friends or church (each couple once) | 51.5% | 54.2% | 48.2% | 43.6% | 27.1% |
| Family | 22.6% | 24.8% | 17.2% | 12.7% | 5.4% |
| Friends | 34.2% | 33.9% | 32.9% | 32.2% | 20.8% |
| Church | 6.1% | 6.5% | 6.9% | 6.6% | 4.1% |
| School (before college) | 22.2% | 19.8% | 11.3% | 8.4% | 4.9% |
| Work | 6.7% | 13.6% | 20.7% | 14.9% | 12.6% |
| Online | 0.0% | 0.4% | 0.6% | 16.5% | 36.3% |

A couple can have met in more than one way, so the lines add up to more than 100. All periods and ways: `tables/1_how_couples_met_by_years_they_met.tsv`.

![Share of couples who met through the family of either one: 23% in the 1950s, 5% from 2015 to 2022](CARD_2.png)

## Only people who met their partner before 30
People meet later in life now. Among those who met their partner before they turned 30, the three together went from 51.9% to 32.4%, and family alone from 22.6% to 4.4% (`tables/2_only_people_who_met_their_partner_before_30.tsv`).

## Sources
- Stanford University, "How Couples Meet and Stay Together": survey of 2009 (file 3.04), and survey of 2017 with its follow-ups of 2020 and 2022 (file 2.2). People wrote down how they met their partner; the researchers sorted the stories. Our count, with the surveys' weights.
- Michael Rosenfeld, Reuben Thomas and Sonia Hausen, "Disintermediating your friends: How Online Dating in the United States displaces other ways of meeting", 2019.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). `build/read_sources.py` makes the counts in `sources/` again from Stanford's two files (needs numpy).

What speaks against a big reading: `LIMITS.md`.
