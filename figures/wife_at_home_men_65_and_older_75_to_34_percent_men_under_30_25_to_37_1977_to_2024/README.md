# On wives at home, young men answered like old men by 2024

**In 1994 and 1996, 75% of American men 65 and older agreed that it's much better if the man works outside the home and the woman takes care of the home and family. Of the men under 30, 25% did. In 2022 and 2024 it was 34% of the older men and 37% of the young men.**

![Two lines, 1977 to 2024: men 65 and older fall from 91% to 34%, men under 30 go from 51% down to 25% and up to 37%, and the lines meet](CARD.png)

The statement, word for word: "It is much better for everyone involved if the man is the achiever outside the home and the woman takes care of the home and family."

Percent who agree or strongly agree. In brackets: how many people answered.

| Surveys | Men under 30 | Men 65 and older | Women under 30 | Women 65 and older |
|---|---|---|---|---|
| 1977 | 50.9 (171) | 91.1 (95) | 43.9 (192) | 86.1 (133) |
| 1985 and 1986 | 33.1 (311) | 77.4 (191) | 26.4 (356) | 74.6 (365) |
| 1988 and 1989 | 25.7 (211) | 79.6 (139) | 24.4 (253) | 70.8 (235) |
| 1990, 1991 and 1993 | 31.8 (267) | 71.0 (207) | 22.0 (322) | 71.6 (348) |
| 1994 and 1996 | 25.0 (356) | 74.9 (267) | 20.7 (473) | 67.9 (430) |
| 1998 and 2000 | 27.3 (312) | 72.9 (213) | 20.3 (353) | 67.4 (379) |
| 2002 and 2004 | 26.6 (177) | 77.6 (120) | 29.8 (193) | 59.3 (188) |
| 2006 and 2008 | 31.8 (261) | 61.1 (244) | 20.9 (318) | 49.4 (326) |
| 2010 and 2012 | 36.9 (224) | 58.1 (212) | 23.8 (267) | 38.8 (322) |
| 2014 and 2016 | 22.3 (263) | 47.3 (312) | 30.0 (310) | 39.1 (428) |
| 2018 and 2021 | 25.1 (218) | 36.9 (514) | 16.9 (270) | 27.3 (552) |
| 2022 and 2024 | 36.8 (314) | 33.9 (504) | 22.9 (359) | 31.0 (552) |

Few people of one age and sex are asked in one year, so neighboring surveys are put together. Every survey by itself is in `tables/2_every_survey.tsv`.

## What it means
- **The gap between young and old men closed.** It was 50 points in 1994 and 1996. In 2022 and 2024 the two numbers, 37 and 34, are a tie.
- **Most of the change was among the older men.** They went down 41 points, and the young men went up 12.
- **Most young men disagree.** In 2022 and 2024, 63% of them did.
- **Young men and young women came apart.** In 1994 and 1996 it was 25% and 21%, too close to call different. In 2022 and 2024 it was 37% and 23%, a gap of 14 points with a standard error of 5.

## Young men and the women their own age
![Bars for 1994 and 1996 and for 2022 and 2024: women under 30 21% and 23%, men under 30 25% and 37%, men 65 and older 75% and 34%](CARD_2.png)

## Men of every age
| Men | 1994 and 1996 | 2022 and 2024 |
|---|---|---|
| men under 30 | 25.0 | 36.8 |
| men 30 to 44 | 35.9 | 27.6 |
| men 45 to 64 | 42.5 | 30.7 |
| men 65 and older | 74.9 | 33.9 |

In the 1990s agreement rose with age. In 2022 and 2024 the four groups lie between 28% and 37%.

## The same generation, later in life
Men born from 1947 to 1959 were the young men of 1977. In that survey 49% of them agreed. In 2022 and 2024, aged 63 to 77, 32% of them did. The survey asks new people each time, so this follows a generation and not single men. All years: `tables/4_men_born_1947_to_1959.tsv`.

## What the other side says
Richard Reeves of the American Institute for Boys and Men reads the same statement in the same survey as steady progress: "Almost in lockstep, American men and women are continuing to move away from the traditional view about gender roles in the family." His lines are smoothed and show men and women, not age groups. Among the older men and the older women, the long fall is there in this count, too.

## What speaks against a big reading
- **The young men's line jumps.** It was already 37% in 2010 and 2012, then 22% in 2014 and 2016. It is no steady rise.
- **Young women were ahead once.** In 2014 and 2016, 30% of them agreed and 22% of the young men.
- **The groups are small.** 314 young men answered in 2022 and 2024.
- **The way of asking changed.** Since 2021 many people answer online. More in `LIMITS.md`.

## Sources
- **The answers:** NORC at the University of Chicago, General Social Survey 1972-2024, release 3a, July 2026, question FEFAM: https://gss.norc.org/content/dam/gss/get-the-data/documents/stata/GSS_stata.zip
- **The words in 2024:** GSS 2024, ballot 1: https://gss.norc.org/content/dam/gss/get-documentation/pdf/quex/GSS2024_Ballot1_English.pdf
- **The words in 1977:** GSS 1977 questionnaire: https://gss.norc.org/content/dam/gss/get-documentation/pdf/quex/1977%20GSS%20Quex.pdf
- **The other reading:** Richard Reeves, What gender war?, May 22, 2026: https://ofboysandmen.substack.com/p/what-gender-war

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts the answers in `sources/` again and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: in the survey's file take SEX = 1, AGE 18 to 29 or 65 and up, FEFAM 1 or 2 out of 1 to 4, weight WTSSPS.
