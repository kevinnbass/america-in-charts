# Survey makers dropped the housewife from their list of jobs and kept the street corner drug dealer

**For a national survey of 2012 on the social standing of jobs, the makers started from a list of 740 titles used in 1989. They dropped seven titles that the Census Bureau doesn't classify as occupations, "housewife" among them. They kept two others with the same problem: "panhandler" and "street corner drug dealer".**

![Titles crossed off for the survey of 2012: housewife, retiree, prostitute and four that the report doesn't name. Titles kept: street corner drug dealer and panhandler](CARD.png)

## The sentence in the report
> Third, we dropped seven titles that refer to activities that the Census Bureau does not classify as an occupation (e.g., "housewife," "retiree," and "prostitute") but kept two ("panhandler" and "street corner drug dealer").

NORC, GSS Methodological Report 124, 2015, p. 1. The sentence before it is about three titles that were kept to extend older series. The sentence after it is about "my own occupation" and two similar titles.

![The sentence in large type with housewife, kept two and street corner drug dealer marked, and the same passage on page 1 of the report](CARD_2.png)

| Title | For the survey of 2012 | Average mark in 2012, 1 to 9 |
|---|---|---|
| Housewife | dropped | not on the list |
| Retiree | dropped | not on the list |
| Prostitute | dropped | not on the list |
| Panhandler | kept | 2.1 |
| Street Corner Drug Dealer | kept | 1.9 |

The report gives the other four dropped titles only as a number.

## What the kept titles got
| Title on the card | Average mark, 1 to 9 |
|---|---|
| Surgeon | 7.7 |
| Professional Babysitter | 4.2 |
| Day Care Aide | 3.6 |
| Bartender | 3.6 |
| Panhandler | 2.1 |
| Street Corner Drug Dealer | 1.9 |

The surgeon came in first, the panhandler second to last and the drug dealer last of 860. All titles with their marks are in `sources/titles_860.tsv`.

## From the old list to the new one
| Step | Titles |
|---|---|
| On the list of 1989 | 740 |
| Dropped in all | 99 |
| New titles added | 219 |
| On the list of 2012 | 860 |

## What it means
In 2012, American adults were handed small cards, each with a job on it, and a ladder of nine boxes. The top box was for "the highest possible social standing". A mark is the average box. In 1989 "housewife" had been one of the titles. In 2012 there was no card for it, while two other titles that the survey's other report calls "not recognized occupations" had theirs.

## What the other side says
The list was there to give a mark to every occupation on the Census Bureau's list, and a housewife isn't on that list. That explains why the title went. By both reports, the drug dealer and the panhandler aren't recognized occupations either. Report 124 says that the nine titles outside the Census list "contribute to the replication", that is, to repeating the older surveys. "Housewife" had been in the older survey, too.

## What speaks against a big reading
- It is a choice about a list. It doesn't show what the makers or the adults in the survey think of housewives, and neither report says that it does.
- Seven titles of this kind went and two stayed, so the usual treatment was to drop them. Housewife wasn't singled out.
- One card read "My Own Occupation". A woman at home who drew it could have put herself on the ladder.
- When housewives were rated, they weren't at the bottom. In a 1972 survey with 110 occupations, "housewife" got 51 points, more than waitress (24.4) and babysitter (18.3) and less than practical nurse (56.4). These figures are quoted from a later paper.
- Nothing here says why people have fewer children. More in `LIMITS.md`.

## Sources
- **The dropped and the kept titles:** NORC at the University of Chicago, Prestige and Socioeconomic Scores for the 2010 Census Codes, GSS Methodological Report 124, 2015, pp. 1-2: https://gss.norc.org/content/dam/gss/get-documentation/pdf/reports/methodological-reports/MR124.pdf
- **The 860 titles, the marks and the method:** NORC at the University of Chicago, Measuring Occupational Prestige on the 2012 General Social Survey, GSS Methodological Report 122, October 2014: https://gss.norc.org/content/dam/gss/get-documentation/pdf/reports/methodological-reports/MR122%20Occupational%20Prestige.pdf
- **The survey of 1989:** Computing 1989 Occupational Prestige Scores, GSS Methodological Report 70: https://gss.norc.org/content/dam/gss/get-documentation/pdf/reports/methodological-reports/MR070.pdf
- **The 1972 survey, as quoted in a paper of 2004:** The Gender Division of Labor: "Keeping House" and Occupational Segregation in the United States, note 2: https://www.terpconnect.umd.edu/~pnc/gs04.pdf

Days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts the titles again and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open Report 124 and read the last paragraph on p. 1. Then open Report 122 and read down the titles on pp. 12-31.
