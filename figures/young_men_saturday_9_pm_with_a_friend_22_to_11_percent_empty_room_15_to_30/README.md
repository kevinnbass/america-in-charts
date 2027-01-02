# Saturday, 9 p.m.: young men with a friend went from 22% to 11%, in an empty room from 15% to 30%

**At 9 p.m. on a Saturday in 2003 to 2007, 22% of American men aged 15 to 34 were with a friend and 15% were awake at home with nobody in the room. In 2021 to 2025, 11% were with a friend and 30% were awake at home with nobody in the room.**

![Of 100 men aged 15 to 34 at 9 p.m. on a Saturday: 22 with a friend and 15 awake at home with nobody in the room in 2003 to 2007, 11 and 30 in 2021 to 2025](CARD.png)

| Saturday at 9 p.m., ages 15 to 34 | 2003 to 2007 | 2015 to 2019 | 2021 to 2025 | 2023 to 2025 alone |
|---|---|---|---|---|
| Men with a friend | 22% | 18% | 11% | 12% |
| Men awake at home, nobody in the room | 15% | 21% | 30% | 32% |
| Men in someone else's home | 14% | 13% | 6% | 6% |
| Men who did not leave home from 6 to midnight | 29% | 36% | 48% | 47% |
| Women with a friend | 18% | 16% | 10% | 9% |
| Women awake at home, nobody in the room | 12% | 16% | 20% | 20% |
| Men asked | 2,375 | 1,333 | 885 | 509 |
| Women asked | 3,062 | 1,545 | 979 | 532 |

The 95% margins are about 2 points for the men of 2003 to 2007, and about 4 points (empty room) and 2 points (friend) for 2021 to 2025. 2020 is left out of every group of years.

## What it means
In the first years a young man was more likely to be with a friend at nine on a Saturday than awake at home with nobody in the room. In the last years it was the other way round, by almost three to one. In every single year up to 2015 the friend was ahead, by a hair in 2015; in every year since 2018 the empty room was.

About 12.8 million young men were in an empty room at that minute on an average Saturday in 2021 to 2025, and about 6 million in 2003 to 2007.

Part of it is where they were: 1 in 7 was in someone else's home at nine in the first years, 1 in 16 in the last.

## What were they doing?
| Main thing at nine, men awake at home with nobody in the room | 2003 to 2007 | 2021 to 2025 |
|---|---|---|
| Watching TV or movies | 59% | 39% |
| Playing games | 8% | 23% |
| On the computer for fun, games not counted | 7% | 6% |
| On the phone with a friend or neighbor | 3% | 3% |

These rest on 359 and 262 men. The survey doesn't say here whether a game was played online with friends.

## Was it the pandemic?
![Share awake at home with nobody in the room at 9 p.m. on a Saturday, in eight steps: young men 14% in 2003 to 2005, 24% in 2018 and 2019, 32% in 2023 to 2025; young women 11% and 20%](CARD_2.png)

For young men the share was already 24% in 2018 and 2019. It was 28% in 2021 and 2022 and 32% in 2023 to 2025. For young women there was little change before 2020 (11% to 16%) and a higher level after it (21% and 20%).

## Is nine o'clock a lucky pick?
No hour from 6 p.m. to midnight turns it around: at each full hour fewer young men were with a friend and more were in an empty room in 2021 to 2025 than in 2003 to 2007 (`tables/4_hour_by_hour_men.tsv`).

## Who
It rose in all four age groups, most at 15 to 19 (16% to 37%). Among men with a wife or partner at home it hardly moved (8% to 11%); among the others it went from 19% to 39% (`tables/5_groups_of_men.tsv`).

## What the other side says
- **Alone in the room isn't lonely.** The survey doesn't ask here how people feel. A man can be online with friends, or have his family next door.
- **Women too.** Young women went from 12% to 20% in an empty room, and from 18% to 10% with a friend. This isn't a loss of men only.
- **More young men sleep at nine:** 10% in the first years, 17% in the last. They aren't counted in the empty room.

More in `LIMITS.md`.

## Sources
- **The diaries:** U.S. Bureau of Labor Statistics, American Time Use Survey, 2003-2025 Multi-Year Microdata Files, June 2026: https://www.bls.gov/tus/data/datafiles-0325.htm . They were read from a public copy of these files (American Minute), which carries all 258,954 diaries: https://github.com/sagarvarma1/american_data_time_survey . Which Bureau files it was made from: https://raw.githubusercontent.com/sagarvarma1/american_data_time_survey/main/data/PROVENANCE.json
- **The question "Who was in the room with you?":** Westat for the Bureau of Labor Statistics, American Time Use Survey Web Data Collection, Final Report, July 2015, page 4-4: https://www.reginfo.gov/public/do/DownloadDocument?objectID=60888101

Addresses, days and checksums: `sources.tsv`.

## How it's counted
A diary runs from 4 a.m. to 4 a.m. For each Saturday diary the activity that covers 9 p.m. is taken. "Empty room" means awake, at home, and nobody in the room. "With a friend" means that a friend, neighbor or acquaintance was there, in any place. "Did not leave home" means that no activity between 6 p.m. and midnight was recorded in another place. Each diary counts with the Bureau's weight.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). `python3 build/extract.py DATA_JS DIARY_FILE --check` builds the source table again from the two files of the public copy.
