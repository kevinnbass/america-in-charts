# Young men didn't move right. Young women moved left.

In 1999, 24% of American men aged 18 to 29 called themselves liberal. In 2023 it was 25%. Among women of the same age it went from 29% to 40%.

The gap between them grew from 5 points to 15.

![Share of Americans aged 18 to 29 who call themselves liberal, 1999 to 2023: men 24 to 25 percent, women 29 to 40 percent](CARD.png)

| Ages 18 to 29, Gallup | | 1999 | 2023 |
|---|---|---:|---:|
| Men | liberal | 24% | 25% |
| Men | conservative | 33% | 29% |
| Women | liberal | 29% | 40% |
| Women | conservative | 26% | 21% |

Every year: `tables/1_gallup_ages_18_29_1999_2023.tsv`. Women passed one third in 2015 and peaked at 44% in 2020 and 2021.

**Another start year.** From any start between 1999 and 2015 to 2023, liberal men changed by -3 to +2 points and conservative men by -7 to 0. Liberal women gained 6 to 13. From 2016 the picture is weaker: men 4 points less liberal, women 4 points more. All start years: `tables/2_every_start_year_to_2023.tsv`.

**A newer count.** PRRI asked in 2025: 25% of the young men and 40% of the young women said liberal, 33% and 23% conservative.

## Not college, and not just a word
- Gallup compared 2008-2016 with 2017-2024. Liberals grew by 8 points among young women with college and by 9 among those without.
- Gallup compared answers on 54 questions about issues. Young women stood closer to liberals aged 30 and older than to conservatives on 63% of the 49 used for 2001-2007 and on 87% in 2017-2024. For young men it was 47% and 50%, with 57% in between.

## What speaks against a big reading
**The General Social Survey sees young men turn right after 2018.** It asks another question, on a scale of seven points, and has far fewer young people.

| Surveys | Men liberal | Men conservative | Women liberal | Women conservative |
|---|---:|---:|---:|---:|
| 1974 to 1978 | 45% | 20% | 40% | 20% |
| 1985 to 1989 | 31% | 34% | 29% | 27% |
| 1996 to 2000 | 28% | 31% | 31% | 26% |
| 2014 to 2018 | 34% | 24% | 34% | 24% |
| 2022 and 2024 | 26% | 37% | 44% | 17% |

Conservative men rose by 13 points after 2014-2018, with a margin of 9. Against 1996-2000 the rise is 6 points, inside its margin. Against the 1970s young men did move right, and most of that had happened by the late 1980s.

**The Cooperative Election Study sees no wider gap.** A Berkeley analysis of that large online survey found the gap between young women and men flat from 2006 to 2022.

**The party is another matter.** Pew's count of those who are or lean Republican or Democrat:

| Year | Men Republican | Men Democrat | Women Republican | Women Democrat |
|---|---:|---:|---:|---:|
| 2020 | 40% | 50% | 34% | 60% |
| 2024 | 53% | 45% | 44% | 47% |
| 2026 | 49% | 44% | 27% | 66% |

**So is the vote.** 56% of male voters under 30 chose Trump in 2024. In November 2026, 59% chose a Democrat for the House and 37% a Republican. Among young women 58% chose Harris in 2024 and 70% a Democrat in 2026.

**PRRI has the men less liberal, too.** From 2013 to 2025 liberal men fell from 31% to 25%, conservative men went from 31% to 33%, and liberal women rose from 34% to 40%.

## Sources
- Gallup, February 7, 2024: https://news.gallup.com/poll/609914/women-become-liberal-men-mostly-stable.aspx
- Gallup, September 12, 2024: https://news.gallup.com/poll/649826/exploring-young-women-leftward-expansion.aspx
- PRRI, September 2, 2026: https://prri.org/spotlight/young-americans-partisanship-and-ideology-updated-numbers-from-the-2025-prri-american-values-atlas/
- General Social Survey 1972-2024, release 3a: https://gss.norc.org/us/en/gss/get-the-data/stata.html
- Pew Research Center, July 14, 2026: https://www.pewresearch.org/politics/fact-sheet/party-affiliation-fact-sheet-npors/
- CIRCLE, the vote of 2024: https://circle.tufts.edu/2024-election
- CIRCLE, the vote of 2026: https://circle.tufts.edu/latest-research/youth-shifts-defined-2026-midterm-elections
- Berkeley Initiative for Young Americans, February 13, 2024: https://youngamericans.berkeley.edu/2024/02/are-the-ideologies-of-young-women-and-young-men-in-the-us-diverging/

All addresses with days and checksums: `sources.tsv`.

## How to check
```
python3 build/count.py --check
python3 build/count.py --papers FOLDER
sha256sum -c MANIFEST.sha256
```
The first makes the tables again and tests the numbers on this page. The second compares the files here with the saved originals. `python3 build/draw.py` draws the card (needs Pillow).

By hand: open Gallup's page of February 7, 2024 and go to the chart for ages 18 to 29. It has a button for men and one for women.

More: [LIMITS.md](LIMITS.md).
