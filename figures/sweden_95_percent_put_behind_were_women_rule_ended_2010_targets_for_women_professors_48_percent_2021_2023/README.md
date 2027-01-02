# Sweden ended a tie-break that put women behind in 95 percent of the cases, and two years later set new targets for women professors

**Swedish universities could break ties between applicants with equal marks in favor of the sex in short supply. A law center counted 5,375 cases in the admissions of 2009 in which that put an applicant behind. In 95 percent of them it was a woman. The government ended the tie-break on August 1, 2010. In March 2012 the government of the same prime minister set new targets for the share of women among newly hired professors, at 36 universities and colleges. The average target was 18 percent in 1997-1999 and 48 percent in 2021-2023.**

![Sweden in 2010 and 2012: the tie-break that put women behind in 95 percent of the cases ends, and 36 universities and colleges get targets for women professors](CARD.png)

## The tie-break for students

| | |
|---|---|
| Cases counted in the admissions of spring and fall 2009 | 5,375 |
| Share of them in which a woman was put behind | 95% |
| Universities and colleges in the count | 35 |
| Of these, with rules that allowed the tie-break | 29 |
| Women in the lawsuit over the veterinary school | 44 |
| Places in their admissions group, 2006 and 2007 | 3 + 5 = 8 |
| Of these, given to men | 8 |
| Damages for each woman | 35,000 kronor |

The government named medicine, veterinary medicine, dentistry and, at some universities, psychology: many more applicants than places, most of them with the highest possible marks. At all of these, most applicants were women. So a man with top marks had a better chance than a woman with the same marks.

At the veterinary school about 15 percent of the applicants were men. In each draw between a man and a woman the man got an 85 percent chance.

## What was said

All translations from Swedish are ours. The originals stand in `sources/passages.tsv`.

> "The education system should open doors, not slam them in the face of young women eager to study"

Tobias Krantz, minister for higher education and research, in Dagens Nyheter, quoted by Realtid on January 12, 2010.

> "It is the government's view that the provision in the Higher Education Ordinance on sex as a tie-breaker between equal merits has had unwanted effects."

The government to parliament, March 18, 2010, signed by Fredrik Reinfeldt and Tobias Krantz.

> "The universities and colleges have been given a target to increase the share of women among newly recruited professors in the period 2012-2015."

Parliament's Committee on Education, February 12, 2013, on the government's decision of March 2012.

## The targets for women professors

![Average target for women among newly hired professors in six periods, 18 percent in 1997-1999 and 48 percent in 2021-2023, beside the share actually hired, 20 and 39 percent](CARD_2.png)

| Period | Universities and colleges with a target | Average target | Women among new professors |
|---|---|---|---|
| 1997-1999 | 16 | **18.2%** | 19.9% |
| 2001-2004 | 24 | 24.1% | 22.2% |
| 2005-2008 | 38 | 26.8% | 24.2% |
| 2009-2011 | none | | |
| 2012-2015 | 36 | 35.7% | 30.3% |
| 2017-2019 | 33 | 46.4% | 36.1% |
| 2021-2023 | 33 | **48.2%** | 38.7% |

The averages are those of the universities with one fixed number, weighted by how many professors each hired. The others had a range. The targets go on: the government's letter to Lund University of December 19, 2024 sets 48 percent women for 2025-2028.

## What it means in plain words
In both cases one sex was in short supply. Among the students of the most wanted programs it was men, and the help for them ended. Among professors it was women, and the help for them came back after a pause and grew. In 2023-24, men were 39 percent of Sweden's students, counted in full-time places.

## What the other side says
- **The women had the same marks and were treated unfairly.** That is true, and two courts said so. The men had the same marks as well.
- **A tie-break and a target are two tools.** A tie-break decides between two persons. A target tells a university what share to aim for, and the universities mostly missed theirs: 3 of 33 reached it in 2021-2023.
- **The government gave a principle, not the sex of those who lost.** It wrote that selection should go by merit and that nobody should be shut out because of their sex.

## What speaks against a big reading
- **The count comes from one side.** The law center, Centrum för rättvisa, represented the women in court.
- **"Put behind" isn't "would have got in".** With equal marks nobody can say who would have won a fair draw.
- **The courts forced the matter.** A government inquiry of 2011 calls the end of the tie-break a consequence of the judgments.
- **The targets weren't new in 2012.** They began in 1997, paused after 2008 and came back.

More in `LIMITS.md`.

## Sources
1. Government of Sweden, Skr. 2009/10:186, March 18, 2010: https://data.riksdagen.se/dokument/GX03186.html
2. Ergo, December 21, 2009: https://ergo.nu/nyheter/20091221-universitetet-stoppar-positiv-sarbehandling
3. Kifinfo, news site of a Norwegian government committee, August 13, 2010: https://kifinfo.no/en/2016/05/sweden-ends-use-preferential-treatment
4. Svea Court of Appeal, RH 2009:90, December 21, 2009: https://lagen.nu/dom/rh/2009:90
5. Realtid, January 12, 2010: https://www.realtid.se/bors-finans/konskvotering-vid-hogskolor-avskaffas/
6. Swedish National Agency for Higher Education, Rapport 2012:24 R, p. 8, and the other papers: addresses, days and checksums in `sources.tsv`

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: table 7 on p. 17 of the authority's report has all twelve percentages, and the plain average of the 29 fixed targets of 2021-2023 in its table 16 is 48.4.
