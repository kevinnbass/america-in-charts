# Faith changed sides among young Americans: the women left, the men came back

**In Gallup's polls of 2000 and 2001, religion was "very important" in the life of 53% of American women aged 18 to 29 and 41% of the men. In the polls of 2024 and 2025 it was 29% of the women and 42% of the men. At services at least once a month, young women went from 52% to 39% and young men from 45% to 40%.**

![Two lines, ages 18 to 29, religion is very important: young women 53% in 2000-2001 and 29% in 2024-2025, young men 41% and 42%](CARD.png)

## Every period, ages 18 to 29

Gallup puts the polls of two years together. The gap is women minus men, in points.

| Years | Women, "very important" | Men, "very important" | Gap | Women, services at least monthly | Men, services at least monthly | Gap |
|---|---|---|---|---|---|---|
| 2000-2001 | 53% | 41% | +12 | 52% | 45% | +7 |
| 2002-2003 | 57% | 41% | +16 | 54% | 45% | +9 |
| 2004-2005 | 51% | 40% | +11 | 54% | 45% | +9 |
| 2006-2007 | 52% | 38% | +14 | 51% | 46% | +5 |
| 2008-2009 | 47% | 35% | +12 | 48% | 42% | +6 |
| 2010-2011 | 48% | 41% | +7 | 48% | 39% | +9 |
| 2012-2013 | 51% | 41% | +10 | 48% | 44% | +4 |
| 2014-2015 | 39% | 35% | +4 | 44% | 37% | +7 |
| 2016-2017 | 40% | 35% | +5 | 42% | 34% | +8 |
| 2018-2019 | 41% | 32% | +9 | 36% | 33% | +3 |
| 2020-2021 | 29% | 34% | -5 | 33% | 33% | +0 |
| 2022-2023 | 32% | 28% | +4 | 36% | 33% | +3 |
| 2024-2025 | 29% | 42% | -13 | 39% | 40% | -1 |

![Two lines, ages 18 to 29, services at least once a month: young women 52% in 2000-2001 and 39% in 2024-2025, young men 45% and 40%](CARD_2.png)

## The other ages

| Group | "Very important", 2000-2001 | 2024-2025 | Points | Services, 2000-2001 | 2024-2025 | Points |
|---|---|---|---|---|---|---|
| Women 18 to 29 | 53% | 29% | -24 | 52% | 39% | -13 |
| Women 30 to 49 | 62% | 47% | -15 | 59% | 41% | -18 |
| Women 50 to 64 | 68% | 53% | -15 | 62% | 44% | -18 |
| Women 65 and older | 73% | 64% | -9 | 69% | 51% | -18 |
| Men 18 to 29 | 41% | 42% | +1 | 45% | 40% | -5 |
| Men 30 to 49 | 51% | 42% | -9 | 50% | 36% | -14 |
| Men 50 to 64 | 51% | 48% | -3 | 53% | 42% | -11 |
| Men 65 and older | 68% | 50% | -18 | 60% | 44% | -16 |

On "very important", young women fell the most of the eight groups, and young men are the only one that didn't end lower than it began. From 30 up, women are still ahead of men. Gallup: "This reversal is unique to those aged 18 to 29."

## Men and women around the world

The Pew Research Center compared men and women in 84 countries, in surveys from 2008 to 2015, all ages together. Religion was "very important" to more women than men in 36, to more men than women in two (Israel by 5 points, Mozambique by 4), and to about equal shares in 46.

## What it means in plain words

Young women used to be the more religious half of young America. On this question they no longer are. The surer half of the turn is theirs: a fall of 24 points over 24 years. The men's half is one step, from 28% in 2022-2023 to 42%, back to about where they stood in 2000-2001.

It changes who can find whom. If there were as many young women as young men, then for every 100 women who called religion very important there were 77 such men in 2000-2001. In 2024-2025, for every 100 such men there were 69 such women. This is arithmetic on Gallup's shares (`tables/3_matched_up_ages_18_29_very_important.tsv`), and it carries their wide margins.

## Republicans and Democrats

Services at least monthly, ages 18 to 29, from 2000-2001 to 2024-2025, people who lean to a party counted with it:

| Group | 2000-2001 | 2022-2023 | 2024-2025 |
|---|---|---|---|
| Republican women | 63% | 50% | 58% |
| Democratic women | 50% | 30% | 31% |
| Republican men | 55% | 45% | 52% |
| Democratic men | 40% | 23% | 26% |

Inside each party young women still go more often than young men. But in 2024-2025, 60% of young women were or leaned Democratic and 27% Republican; of young men it was 41% and 48%. Gallup gives attendance by party, not importance.

## What the other side says

Young people of both sexes are less religious than older people, and the young men's 42% could be a blip. Gallup says so itself: "Future Gallup polling will indicate whether this is a temporary phase or a lasting change".

## What speaks against a big reading

- **Pew doesn't see young men ahead on this question.** In its surveys of 2025 and 2026, at ages 18 to 29, "roughly equal shares of young men and women say religion is very important to them", while "more young men than women attend services regularly". Both pollsters have the young women's old lead gone.
- **Pew sees no return to religion.** It writes of "no clear evidence" that any birth group it can follow has become more religious in recent years. Over the long run it finds both sexes less religious, "with women's religious engagement declining more".
- **The samples on importance are small.** 2024-2025: 145 young women, margin 10 points either way, and 295 young men, margin 7. Gallup calls the men's lead statistically significant.
- **Young women's attendance rose at the end,** from 33% in 2020-2021 to 39%. Young men and young women are statistically tied there.

More in [LIMITS.md](LIMITS.md).

## Files and how to check

- `tables/`: every period, every age, and the matched-up shares. `sources/`: Gallup's three tables, Pew's rows, the passages word for word. `sources.tsv`: addresses, days, checksums.
- `python3 build/count.py --check` counts again and stops on one changed digit. With `gallup=FILE pew16=FILE pew16a=FILE pew26=FILE` it looks up each row and passage in a page that you saved yourself.
- `python3 build/draw.py` draws the cards (needs Pillow).

## Sources

1. Gallup, "Rise in Young Men's Religiosity Realigns Gender Gaps", April 16, 2026: https://news.gallup.com/poll/708410/rise-young-men-religiosity-realigns-gender-gaps.aspx
2. Pew Research Center, "The Gender Gap in Religion Around the World", March 22, 2016, chapter 4: https://www.pewresearch.org/religion/2016/03/22/religion-is-equally-or-more-important-to-women-than-men-in-most-countries/
3. Pew Research Center, "Religion Remains Stable in the U.S., With Mixed Signals for Young Adults", October 28, 2026: https://www.pewresearch.org/religion/2026/10/28/religion-remains-stable-in-the-us-with-mixed-signals-for-young-adults/
