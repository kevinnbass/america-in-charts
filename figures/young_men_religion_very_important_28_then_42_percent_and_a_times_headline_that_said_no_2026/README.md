# Young men turned to religion. A New York Times headline said no.

**In 2022-2023, 28% of American men aged 18 to 29 told Gallup that religion is "very important" in their life. In 2024-2025 it was 42%. The share who say they go to services at least once a month went from 33% to 40%. In January 2026 an Opinion headline in The New York Times, over an interview, read: "No, Young Men Are Not Returning to Church". In April 2026 its news pages reported the 42 percent.**

![Share of men and women aged 18 to 29 at religious services at least once a month: young men 45% in 2000-2001, 33% in 2022-2023, 40% in 2024-2025](CARD.png)

## The two headlines

| Day | Where | Words |
|---|---|---|
| January 22, 2026 | The New York Times, Opinion, over an interview | "No, Young Men Are Not Returning to Church" |
| April 16, 2026 | The New York Times, news | "More Young Men Say Religion Is 'Very Important' to Them, Poll Finds" |
| April 16, 2026 | from the same article | The poll "seems to confirm that young men are indeed becoming more religious" |

## Every period of the poll, ages 18 to 29

| Years | Men, "very important" | Women, "very important" | Men, services at least monthly | Women, services at least monthly |
|---|---|---|---|---|
| 2000-2001 | 41% | 53% | 45% | 52% |
| 2002-2003 | 41% | 57% | 45% | 54% |
| 2004-2005 | 40% | 51% | 45% | 54% |
| 2006-2007 | 38% | 52% | 46% | 51% |
| 2008-2009 | 35% | 47% | 42% | 48% |
| 2010-2011 | 41% | 48% | 39% | 48% |
| 2012-2013 | 41% | 51% | 44% | 48% |
| 2014-2015 | 35% | 39% | 37% | 44% |
| 2016-2017 | 35% | 40% | 34% | 42% |
| 2018-2019 | 32% | 41% | 33% | 36% |
| 2020-2021 | 34% | 29% | 33% | 33% |
| 2022-2023 | 28% | 32% | 33% | 36% |
| 2024-2025 | 42% | 29% | 40% | 39% |

![Share of men and women aged 18 to 29 who say religion is very important in their life, 2000-2001 to 2024-2025: young men 41% at the start, 28% in 2022-2023, 42% in 2024-2025; the two headlines of the Times at January and April 2026](CARD_2.png)

## Who went more often

At least monthly, ages 18 to 29, from 2022-2023 to 2024-2025: Republican men 45% to 52%, Democratic men 23% to 26%, Republican women 50% to 58%, Democratic women 30% to 31%. Those who lean to a party are counted with it. Over the longer run attendance among young Democratic men has generally gone down (40% in 2000-2001).

## What it means

Young men are about where they stood in 2000-2001 when they say how much religion matters to them. Gallup asked in 2024 and 2025, before the headline of January 2026. It published the result after it, on April 16, 2026.

## What the other side says

"Returning to church" and "religion is very important" are two questions. The headline is about the first. And when it ran, the newest large report on the subject, by the Pew Research Center on December 8, 2025, was on its side: recent polls "show no clear evidence that this kind of nationwide religious resurgence is underway".

## What speaks against a big reading

- **Pew doesn't see a general return.** On October 28, 2026, it wrote of "mixed signals" and that "there is no clear evidence in Pew Research Center surveys that any birth cohort of Americans that can be tracked over time has become more religious in recent years".
- **Pew has no lead of young men on importance.** Men born 2004 to 2008: 37% "very important", women 36%. Men born 2000 to 2003: 29%, women 27%.
- **Pew does have one on attendance.** Of men born 2004 to 2008, 47% say they go at least monthly, of women 35%. "This is something we have not seen before in our surveys." The ranges are wide: 38% to 55% and 28% to 43%. Of men born 2000 to 2003 it is 31%.
- **Gallup's 42% rests on 295 young men**, with a margin of 7 points either way. Attendance rests on 1,905, with a margin of 3.
- **Young men are back, not at a new height.** At services at least monthly they were 45% in 2000-2001 and are 40%.
- **Naming a religion hardly moved:** 61% of young men in 2022-2023, 63% in 2024-2025.

More in `LIMITS.md`.

## Files and how to check

- `tables/1_young_men_and_women_2000_2025.tsv`: the table above. `tables/2_change_from_2022_2023_to_2024_2025.tsv`: the change for every age and party group.
- `sources/`: Gallup's three tables, Pew's rows by birth years with their ranges, the quotations. `sources.tsv`: addresses, days, checksums.
- `python3 build/count.py --check` counts again and stops on one changed digit. With `gallup=FILE pew26=FILE pew25=FILE` it looks up each row and quotation in a page that you saved yourself.
- `python3 build/draw.py` draws the cards (needs Pillow).

## Sources

1. The New York Times, "Opinion | No, Young Men Are Not Returning to Church", January 22, 2026: https://www.nytimes.com/2026/01/22/opinion/interesting-times-ryan-burge.html
2. The New York Times, "More Young Men Say Religion Is 'Very Important' to Them, Poll Finds", April 16, 2026: https://www.nytimes.com/2026/04/16/us/politics/young-men-religion-importance-poll.html
3. Gallup, "Rise in Young Men's Religiosity Realigns Gender Gaps", April 16, 2026: https://news.gallup.com/poll/708410/rise-young-men-religiosity-realigns-gender-gaps.aspx
4. Pew Research Center, "Religion Remains Stable in the U.S., With Mixed Signals for Young Adults", October 28, 2026: https://www.pewresearch.org/religion/2026/10/28/religion-remains-stable-in-the-us-with-mixed-signals-for-young-adults/
5. Pew Research Center, "Religion Holds Steady in America", December 8, 2025: https://www.pewresearch.org/religion/2025/12/08/religion-holds-steady-in-america/
