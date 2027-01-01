# 1 in 22 teenage boys was obese in the late 1970s. In 2021 to 2023 it was more than 1 in 4.

**In the survey of 1976-1980, 4.5% of American boys aged 12 to 17 were obese. In the survey of August 2021 to August 2023 it was 26.8%. No survey between them is lower than the one before it.**

![Share of boys aged 12 to 17 who are obese: 4.5% in 1976-1980, 26.8% in 2021-2023](CARD.png)

| Ages 12 to 17 | 1976-80 | 1988-94 | 1999-02 | 2003-06 | 2007-10 | 2011-14 | 2017-Mar 2020 | Aug 2021-Aug 2023 |
|---|---|---|---|---|---|---|---|---|
| Boys | 4.5% | 12.0% | 17.5% | 18.2% | 20.1% | 20.1% | 22.7% | 26.8% |
| Girls | 5.4% | 10.2% | 14.7% | 16.8% | 16.6% | 22.5% | 20.8% | 19.0% |

Obese means a body mass index at or above the 95th percentile of the federal growth charts of 2000 for the same age and sex. The same line is used for all years. The boys were weighed and measured, not asked.

## Three federal goals
![The same share, with the federal goals of 5% for 2010 and 5% for 2030](CARD_2.png)

| Goal | For the year | For whom |
|---|---|---|
| 5% (health department, Healthy People 2010, set in 2000) | 2010 | ages 12 to 19 |
| 5% (White House task force, May 11, 2010) | 2030 | children |
| 15.5% (health department, Healthy People 2030) | 2030 | ages 2 to 19 |

The page of the last goal compares 17.8% for all children aged 2 to 19 in 2013-16 with 21.1% in 2021-23, and marks that as "Getting worse". The card leaves this goal out, because it is for other ages and the page doesn't say when it was set.

## Older surveys
In 1966-1970 the share of boys aged 12 to 17 was 4.5%, too. In 1971-1974 it was 6.1% for ages 12 to 19. These two stand in a copy of a report of the National Center for Health Statistics (`sources/earlier_surveys_boys.tsv`), and the post doesn't use them.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). Addresses, days and checksums: `sources.tsv`.

What speaks against a big reading: `LIMITS.md`.
