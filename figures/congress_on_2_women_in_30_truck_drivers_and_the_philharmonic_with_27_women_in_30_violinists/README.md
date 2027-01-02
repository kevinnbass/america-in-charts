# Two women among 30 truck drivers was a case for Congress

**In the infrastructure law of 2021 Congress called women "underrepresented" among truck drivers, where they were 6.6 percent, about 2 in every 30, and ordered an advisory board to bring more of them in. A year later the New York Philharmonic had 30 violinists, and 27 of them were women.**

![30 trucks, 2 for women and 28 for men, with the words of Congress that women are underrepresented in the truck-driving workforce, above 30 violins, 27 for women and 3 for men](CARD.png)

## The numbers

| Group | Year | Women | Men | Women's share | Who counted |
|---|---|---|---|---|---|
| New York Philharmonic, all players | 2022 | 45 | 44 | 50.6% | The New York Times |
| Its violinists | 2022 | 27 | 3 | 90.0% | The New York Times |
| Truck drivers | 2021, in the law | not given | not given | 6.6% | Congress, Public Law 117-58 |
| Truck drivers and driver/sales workers | 2022 | 301,575 | 3,543,629 | 7.8% | Census Bureau survey |
| Truck drivers and driver/sales workers | 2025 | 337,948 | 3,460,344 | 8.9% | Census Bureau survey |

## How the orchestra got there

For decades women were kept out of America's great orchestras. Claudia Goldin and Cecilia Rouse, two economists, went through the rosters. Each of the five highest-ranked orchestras had at most 12 percent women until about 1980. The Philharmonic's share was 35 percent when the study came out in 2000, the highest of 11 orchestras, after being the lowest "(generally at zero) for decades".

In the 1970s and 1980s most major American orchestras changed how they audition. Many put up a screen, so that the jury hears the player and doesn't see who it is. The Philharmonic's own letter to violin applicants of December 2, 2016, says:

> "Live auditions, including the first part of the finals, will be held behind a screen on stage at David Geffen Hall."

The women in these chairs won them by playing. Nothing on this page says that there are too many of them.

## The comparison

Section 23007 of the infrastructure law of November 15, 2021, is called "Promoting women in the trucking workforce". Congress found there:

> "given the total number of women truck drivers, women are underrepresented in the truck-driving workforce"

The law ordered a Women of Trucking Advisory Board "To encourage women to enter the field of trucking". It was to report on what keeps women out and on how to recruit and keep more of them. The trucking paper Land Line wrote on January 24, 2025, that the board's work was complete, with 37 recommendations.

## What it means

Two women among 30 truck drivers was written into a law as a shortage of women. Three men among 30 violinists can be the fair result of a fair audition. Then a small share of one sex isn't proof of unfairness in itself, and the same goes for women in trucks. That is an opinion.

## What the other side says

The lopsided violin section didn't go unseen. The Times itself wrote that some sections "remain noticeably divided by gender" and named the violins. And women were shut out of this orchestra for generations; men never were. In trucking Congress told the board to look for barriers, among them any safety risks for women.

## What speaks against a big reading

- **The counts are the newspaper's.** The site Slippedisc gave 44 women and 43 men for the whole orchestra on the same day, and 16 vacancies.
- **Violins aren't the orchestra.** With 27 women among 30 violinists, the other 59 players were 18 women and 41 men.
- **A section of one orchestra and a trade of millions aren't the same thing.** The comparison shows how a small share is read, not why it is small.
- More in `LIMITS.md`.

## Files and how to check

- `tables/`: the orchestra, the truck drivers, and the quotations with their addresses.
- `sources/`: the numbers, the quotations and the rows of the Census tables that the tables are made from. `sources.tsv`: every address with the day and the checksum.
- `python3 build/count.py --check` counts again and stops on a changed digit. `python3 build/draw.py` draws the card (needs Pillow).

## Sources

1. The New York Times, "In a 'Sea Change,' Women of the Philharmonic Now Outnumber the Men", November 22, 2022: https://www.nytimes.com/2022/11/22/arts/music/women-new-york-philharmonic.html
2. Claudia Goldin and Cecilia Rouse, "Orchestrating Impartiality: The Impact of 'Blind' Auditions on Female Musicians", American Economic Review, September 2000, pp. 715-717: https://rmais.colostate.edu/wp-content/uploads/2020/05/selfpromotion-jln18-ref2-goldinrouse2000appbias.pdf
3. New York Philharmonic, letter to violin applicants, December 2, 2016, p. 1: https://allisyar.com/wp-content/uploads/2012/06/2017-nyp-principal-second-and-section-violin-audition-packet-and-master-repertoire-list.pdf
4. Congress, Public Law 117-58, section 23007, 135 Stat. 761-764: https://www.govinfo.gov/content/pkg/PLAW-117publ58/html/PLAW-117publ58.htm
5. Census Bureau, American Community Survey, tables B24114, B24115 and B24116, 2022 and 2025: https://www2.census.gov/programs-surveys/acs/summary_file/2022/table-based-SF/data/1YRData/acsdt1y2022-b24116.dat and https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b24116.dat
6. Land Line, January 24, 2025: https://landline.media/recommendations-of-women-of-trucking-advisory-board-spark-action-from-fmcsa/
7. Slippedisc, November 22, 2022: https://slippedisc.com/2022/11/welcome-to-the-womens-philharmonic-orchestra/
8. Interlude, December 22, 2024, on the first two women of the orchestra: https://interlude.hk/the-only-girl-in-the-orchestra-bass-player-orin-obrien-and-the-new-york-philharmonic/
