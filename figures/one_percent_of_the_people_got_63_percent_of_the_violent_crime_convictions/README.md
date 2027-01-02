# 1% of the people got 63% of the violent crime convictions

A study followed people born in Sweden from 1958 to 1980 who lived there at 15, 2.4 million in all, through the conviction records from 1973 to 2004. 24,342 of them, 1%, had three or more violent convictions. Together they had 148,168 of the 234,383 violent convictions, 63%.

By 2004, 96% of all the people followed had no violent conviction on record. A stop after the third could prevent at most 32% of the violent convictions, by our count from the study's table. 40% were first convictions for violence.

![Bar chart titled '1% of people had 63% of violent convictions. 96% had none.' Each bar is a group's share of all violent convictions from 1973 to 2004. Counted are 2.4 million people born in Sweden from 1958 to 1980 and living there at 15. 1.0% of the people, with three or more convictions each: 63.2%. 0.7% of the people, with two each: 14.4%. 2.2% of the people, with one each: 22.4%. 96.1% of the people, with none: 0%. At the foot: convictions, not crimes; sexual crimes are not counted; a stop after the third conviction could prevent at most 32% of the convictions, by our count from the same table. Source: Falk and others, 2014, table 2.](CARD__v2.png)

[This card in words](ALT__v2.txt) · [its four bars as a table](tables/7_four_groups.tsv) · [the whole table](tables/1_people_and_convictions.tsv) · [what this page does not show](LIMITS.md)

It's a count of convictions in Sweden. The authors write that the skew "could be less extreme in societies with a higher base prevalence of violent crime than Sweden" (page 568 of [the study](https://lup.lub.lu.se/search/files/2305791/5268111)).

**The same table as a curve, the most convicted people first:**

![The most convicted 1% of the people hold 63% of the violent crime convictions, 4% hold all of them, 96% have none](CARD.png)

| Violent convictions a person | People | Share of everybody | Convictions | Share of the convictions |
|---|---:|---:|---:|---:|
| None | 2,300,123 | 96.1% | 0 | 0% |
| 1 | 52,385 | 2.2% | 52,385 | 22.4% |
| 2 | 16,915 | 0.7% | 33,830 | 14.4% |
| 3 to 10 | 21,530 | 0.9% | 101,767 | 43.4% |
| 11 to 80 | 2,812 | 0.1% | 46,401 | 19.8% |

Every step from 1 to 25: [the table](tables/1_people_and_convictions.tsv).

## What a stop after the first, second or third conviction could prevent

| Stopped for good at the | People stopped | Of them with no further one by 2004 | Prevented at most, our count | Share of all | The study prints |
|---|---:|---:|---:|---:|---:|
| First | 93,642 | 52,385 | 140,741 | 60% | 78% |
| Second | 41,257 | 16,915 | 99,484 | 42% | 63% |
| Third | 24,342 | 7,907 | 75,142 | 32% | 53% |

**The two sums:** our 32% is 124,447 − 3 × 16,435 = 75,142 of 234,383, only the fourth and later convictions; the study's 53% is 124,447 of 234,383, all the convictions of the 16,435 people with four or more, their first three included.

**Why our count is lower than the study's.** The study says that stopping violent careers after three convictions would prevent 53% of all convictions. That number is 124,447, and in the study's table it is every conviction of everybody with four or more. It includes their first three, 49,305 convictions, and those come before the stop. What comes after the third is 75,142, or 32%. The first row shows it best: 93,642 first convictions are 40% of all, so a stop after the first can prevent 60% at the very most, and the study prints 78%.

## Is it only chance?

When something is rare, a few people hold much of it even by chance. If the same 234,383 convictions had fallen on these people at random, the unluckiest 1% would have had 15% of the convictions. They had 63%.

## The same pattern in Philadelphia

Another kind of record: every police contact of the 13,160 boys born in 1958 who lived in Philadelphia from age 10 through 17. 982 of them, 7.5%, had five or more. They accounted for 61% of all the recorded offenses, 61% of the homicides, 75% of the rapes, 73% of the robberies and 65% of the aggravated assaults. It counts boys and police files, the Swedish study counts men and women and convictions, so the two shares can't be set side by side as one scale.

## Sources
- Örjan Falk, Märta Wallinius, Sebastian Lundström, Thomas Frisell, Henrik Anckarsäter and Nóra Kerekes, "The 1 % of the population accountable for 63 % of all violent crime convictions", Social Psychiatry and Psychiatric Epidemiology 49, 2014, tables 1 and 2: https://lup.lub.lu.se/search/files/2305791/5268111 (doi 10.1007/s00127-013-0783-y). Both cards are drawn from table 2, page 566. Opened December 30, 2026, and again January 1, 2027.
- Paul E. Tracy, Marvin E. Wolfgang and Robert M. Figlio, "Delinquency in Two Birth Cohorts, Executive Summary", U.S. Department of Justice, September 1985, page 10: https://www.ojp.gov/pdffiles1/Digitization/99854NCJRS.pdf. Opened December 30, 2026.
- The same authors, "Delinquency in a Birth Cohort II: A Summary", October 1984, pages 4 and 5, for who was counted: https://www.ojp.gov/pdffiles1/Digitization/96012NCJRS.pdf. Opened December 30, 2026.

All addresses with days and checksums: [sources.tsv](sources.tsv).

## How to check
```
python3 build/count.py --check
python3 build/count.py --papers FOLDER
python3 -IB build/draw_v2.py OUT.png
sha256sum -c MANIFEST.sha256
```
The first makes the tables again from the saved lines, tests the study's table against itself, looks for the Philadelphia numbers in the saved sentences, and compares with the count: every number above the first table of this page, the rows of the first two tables, the line with the two sums, the chance number, and every number in ALT.txt and ALT__v2.txt. That is all it covers. The second compares the saved lines with the three papers in FOLDER. The third draws the card with the bars and compares it with the one here, pixel for pixel; `python3 build/draw.py` draws the curve (both need Pillow).

By hand: in table 2 of the study take the rows 1 and 3. 148,168 divided by 234,383 is 63%. 24,342 divided by 2,393,765 is 1.0%.

## What speaks against a big reading
- Convictions aren't crimes. A crime that nobody was convicted of isn't here, and a person the courts know may be caught more easily.
- The final tally tells us who reached three violent convictions by 2004. Nobody was in the group of 1% before a third conviction, and a third of its people never had a fourth by 2004.
- Some of the people with one or two convictions may have been in prison for long, which kept their number low. The study had no data on sentences served.
- The authors say the skew could be weaker in countries with more violent crime.
- The count ends in 2004.

What this page does not show: [LIMITS.md](LIMITS.md).
