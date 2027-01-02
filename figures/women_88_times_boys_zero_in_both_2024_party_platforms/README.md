# The 2024 platforms of both parties: women 88 times, boys zero

**The Democratic platform of 2024 has 92 pages. The word "women" stands in it 82 times, "girls" 6 times, "mothers" 5 times and "men" 4 times. The Republican platform of 2024 has 28 pages: "women" 6 times, "girls" once, "mothers" once, "men" 5 times. Boys, fathers, sons and husbands stand in neither.**

![Bars for eight words in both platforms. Women 82 and 6, girls 6 and 1, mothers 5 and 1, men 4 and 5; boys, fathers, sons and husbands 0 and 0](CARD.png)

## Every word, both parties

| Word | Democrats, 92 pages | Republicans, 28 pages | Both |
|---|---|---|---|
| women | 82 | 6 | 88 |
| girls | 6 | 1 | 7 |
| mothers | 5 | 1 | 6 |
| men | 4 | 5 | 9 |
| boys | 0 | 0 | 0 |
| fathers | 0 | 0 | 0 |
| sons | 0 | 0 | 0 |
| husbands | 0 | 0 | 0 |

One rule for both: each whole word on each page, in headings, contents and names of laws, too. "Women's" counts as "women". The singulars: "woman" 4 times in the Democratic platform; "girl", "mother", "man", "boy", "father", "son" and "husband" 0 times in both. "Male" and "dad" are 0 in both as well.

## Every place where "men" stands

The page is the page of the PDF. In the Democratic platform the printed number is one lower.

| Party | Page | Sentence |
|---|---|---|
| Democrats | 47 | "While President Biden has sought to appoint judges who look like America, three-quarters of Trump's judicial appointees were men and 84 percent were white." |
| Democrats | 57 | "He reversed Trump's un-American ban on transgender servicemembers and ended the disgraceful and discriminatory ban on blood donation by gay and bisexual men." |
| Democrats | 76 | "He disparages the brave men and women who wear our uniform and protect our democracy and national security." |
| Democrats | 78 | "And, he repeatedly disrespected the brave men and women in the U.S. military." |
| Republicans | 2 | "To the Forgotten Men and Women of America" |
| Republicans | 4 | "Our Nation's History is filled with the stories of brave men and women who gave everything they had to build America into the Greatest Nation in the History of the World." |
| Republicans | 7 | "KEEP MEN OUT OF WOMEN'S SPORTS" |
| Republicans | 20 | "Our ranks include men and women from every Faith and Tradition, and we respect the Right of every American to follow his or her deeply held Beliefs." |
| Republicans | 21 | "We will keep men out of women's sports, ban Taxpayer funding for sex change surgeries, and stop Taxpayer-funded Schools from promoting gender transition, reverse Biden's radical rewrite of Title IX Education Regulations, and restore protections for women and girls." |

![The nine lines with the word men, cut out of the two PDFs](CARD_2.png)

`tables/2_every_sentence_with_men.tsv` also has the words that only contain a male word: "boyfriend" (Democrats, pages 40 and 44, both on the "boyfriend loophole" and keeping guns from domestic abusers), "airmen", "Guardsmen", "middlemen" and "fiancés".

## Where "women" stands

The Democratic platform has a section "Women's Rights" (pages 51 to 53) and a section "Violence Against Women" (pages 44 and 45). Page 52 names the "Million Women in Construction Initiative". The word stands on 25 of its 92 pages:

| Pages of the PDF | "women" |
|---|---|
| 3, 5, 6, 7, 12, 34, 45, 49, 54, 58, 74, 76, 78 | once on each |
| 40, 77 | 2 on each |
| 20, 47, 56, 61 | 3 on each |
| 44 | 4 |
| 51, 53, 90 | 8 on each |
| 50 | 10 |
| 52 | 15 |

In the Republican platform: once on pages 2, 4, 7 and 20, twice on page 21.

## Suicide

The Democratic platform promises to "expand mental health and suicide prevention services for LGBTQI+ people" (page 58) and, for veterans, to "expand suicide prevention" (page 77). For everybody it wants to expand 988, the crisis line (page 73). It doesn't say how many of the dead are men and boys. In 2023, by the OECD's table, 49,246 Americans died by suicide: 38,986 male and 10,260 female, so 79 of 100 were male.

## What it means

A platform is the list of what a party says it will do, and for whom. Both platforms name girls, women and mothers. Neither names boys or fathers.

## What the other side says

Both platforms write about children, students and parents, and that means boys and fathers, too. The Democratic platform has "children" 50 times, "students" 26 times and "parents" 14 times, the Republican one 6, 7 and 2 times.

## What speaks against a big reading

- The Democratic platform is more than three times as long in pages, and about seven times as long in words. A word count between the two parties shows length, too.
- A word count isn't a budget. Veterans, workers, parents and families hold men and boys.
- The Democrats did name one thing done for some men: the end of the ban on blood donation by gay and bisexual men.
- "Mom-and-pop businesses" stands once in the Democratic platform (page 11). It means small family firms and is counted neither as a mother nor as a father.

More in `LIMITS.md`.

## How to check

- Open each PDF and search for "women", "men", "boys" and "fathers". A search for "men" also hits "women" and "government": count whole words.
- `python3 build/count.py --check` makes the three tables again and stops on a changed digit. With `democrats=FILE.pdf republicans=FILE.pdf` it counts the PDFs themselves (needs pypdf).
- `python3 build/crops.py DEMOCRATS.pdf REPUBLICANS.pdf` cuts the nine lines (needs PyMuPDF and Pillow), `python3 build/draw.py` draws the cards (needs Pillow).

## Sources

1. Democratic National Committee, "2024 Democratic Party Platform": https://democrats.org/where-we-stand/party-platform/
2. Republican National Committee, "2024 Republican Platform", linked from https://gop.com/about-our-party/ : https://prod-static.gop.com/media/RNC2024-Platform.pdf . The count was made on a copy of it, 28 pages: https://files-scs.pstatic.net/2024/11/15/w1CLT4AR9l/RNC2024-Platform.pdf
3. OECD, "Causes of mortality", United States, 2023, intentional self-harm: https://sdmx.oecd.org/public/rest/data/OECD.ELS.HD,DSD_HEALTH_STAT@DF_COM,/USA............?startPeriod=2022&format=csvfilewithlabels
