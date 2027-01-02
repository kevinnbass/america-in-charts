# About nine in ten hero medals went to men and boys

**Since 1904 the Carnegie Hero Fund in Pittsburgh has given its medal to 10,615 people in the United States and Canada who risked their lives to save somebody else. In 400 award texts drawn by lot, 369 were on men and boys and 31 on women and girls.**

![One hundred medals, 92 of them marked for men and boys, 8 for women and girls](CARD.png)

## Who got the medal
| | Count | Of | Percent | Margin (95%) |
|---|---|---|---|---|
| Medals to men and boys | 369 | 400 | 92% | 89% to 94% |
| Medals to women and girls | 31 | 400 | 8% | 6% to 11% |
| Men and boys, deeds of 1904 to 1929 | 82 | 87 | 94% | 87% to 98% |
| Men and boys, deeds of 1930 to 1959 | 71 | 77 | 92% | 84% to 96% |
| Men and boys, deeds of 1960 to 1989 | 104 | 117 | 89% | 82% to 93% |
| Men and boys, deeds of 1990 to 2026 | 112 | 119 | 94% | 88% to 97% |

The fund prints no number by sex. So 400 of the 10,469 different addresses in its own page list were drawn by lot, and each award text was read: "he" or "she", "schoolboy" or "schoolgirl", "Miss" or "Mrs.", and the first name where a text has nothing else.

A second count by another way, the first names of everybody on the list, sorted by American birth records: 984 clearly women's names and 8,886 clearly men's, so 10% women. 599 names were unclear or not in the birth records.

## How many died doing it
| | Count | Of | Percent | Margin (95%) |
|---|---|---|---|---|
| Died, all | 81 | 400 | 20% | 17% to 24% |
| Died, men and boys | 77 | 369 | 21% | 17% to 25% |
| Died, women and girls | 4 | 31 | 13% | 5% to 29% |

The fund itself says: "About 20 percent of the Medals are awarded posthumously."

## Whom they went in for
![Of 100 medals that men and boys got: 63 for going in after a child or a woman, 37 after men only](CARD_2.png)

| | Count | Of | Percent | Margin (95%) |
|---|---|---|---|---|
| Men and boys went in for a child under 18 | 143 | 349 | 41% | 36% to 46% |
| Men and boys went in for a woman | 95 | 349 | 27% | 23% to 32% |
| Men and boys went in for a man | 150 | 349 | 43% | 38% to 48% |
| Men and boys went in for a child or a woman | 220 | 349 | 63% | 58% to 68% |
| Women and girls went in for a child under 18 | 18 | 29 | 62% | 44% to 77% |
| Women and girls went in for a woman | 7 | 29 | 24% | 12% to 42% |
| Women and girls went in for a man | 6 | 29 | 21% | 10% to 38% |
| Women and girls went in for a child or a woman | 24 | 29 | 83% | 66% to 92% |

One deed can count in two or three rows, because some went in for several people. 16 texts only point to another case and don't say how old the person in danger was, and 6 are about a crowd; these 22 are left out here.

## What it takes to get one
"The rescuer must be a civilian who knowingly and voluntarily risks death or serious physical injury to an extraordinary degree." People whose job it is to help "must have acted beyond the line of duty". The fund gets about 800 names a year, and about 11 percent get the medal.

## Four deeds out of the lot, in the fund's words
- **Canby, Oregon, January 7, 1914.** "Hagen hurried the sister to the end of the trestle and then started back for Alma, who was still 65 feet from the end. The train was then within 350 feet of her, moving at a speed of 35 m.p.h. Hagen reached Alma, but before he could help her from the track, both were struck and hurled from the trestle and killed." He was 18, a farmhand; she was 16.
- **Porter's Lake, Pennsylvania, July 8, 1905.** "Miss Ernst, though having a fever blister on her lip, repeatedly sucked the venom from a rattlesnake bite on Harry's arm near the shoulder." She was 20, he was 16.
- **Whitney, Texas, April 4, 1954.** Two sisters, 8 and 5, were in deep water. "Thomas, 30, aircraft factory assistant supervisor, who had only one arm, ran to the bank, jumped fully clothed into the water, and swam to the older girl, who seized his arm." He brought her to the bank and went back for the younger one. Both lived.
- **Port Severn, Ontario, July 15, 1961.** A boy of 4 had fallen into the water, and his mother jumped in after him. "None of the group could swim." "Miss Harvey, 38, factory worker, at once jumped into the water without removing any of her attire." The boy and both women died.

## What speaks against a big reading
- It counts who was honored, not everybody who ever helped. Somebody has to send the name in, and the fund decides.
- Some of it happened at work, on railroads, in mines, wells and workshops. Who was near decides who could go in.
- It says nothing on who is braver. Women and girls are on the list from its first year on: the fund's first group of 1905 had its first female medalist, and the youngest person it ever honored was a girl of 7.
- The share by sex is an estimate from a lot, with a margin of about 3 points. More in `LIMITS.md`.

## Sources
- **How many medals:** Carnegie Hero Fund Commission, Latest Award Announcements, the last of 2026: https://www.carnegiehero.org/heroes/latest-award-announcements/
- **All who got one:** https://www.carnegiehero.org/heroes/search-heroes/ and the page list https://www.carnegiehero.org/sitemap_index.xml
- **The rules:** https://www.carnegiehero.org/nominate/investigative-process/
- **The founding, and medals after death:** https://www.carnegiehero.org/about/mission/
- **The first female medalist and the youngest:** https://www.carnegiehero.org/about/history/historical-timeline/
- **The first names:** Social Security Administration, baby names by state, births to 2005: https://www.ssa.gov/oact/babynames/limits.html

The address of each of the 400 award texts, with what was read in it: `sources/lot_400.tsv`. Days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts the lot again and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open any address in `sources/lot_400.tsv` and read the text. The lot can be drawn again: `sources/page_list.txt` has the 10,469 different names of the page list, sorted, and the lot is `random.Random(20270102).sample(names, 400)`. The check does that, too.
