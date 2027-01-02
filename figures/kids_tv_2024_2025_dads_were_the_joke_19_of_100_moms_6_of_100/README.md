# Kids' TV laughed at Dad three times as often as Mom

**In American children's shows from 2024 and 2025, 19 of every 100 dads were the butt of the joke. For moms, it was 6 of every 100.**

![Two bars: 19 of every 100 dads and 6 of every 100 moms were the butt of the joke](CARD.png)

| Measure | Dads, percent | Moms, percent | Dads, of 162 | Moms, of 157 |
|---|---|---|---|---|
| Butt of the joke | 19.1 | 5.7 | 31 | 9 |
| Warm | 58.0 | 64.3 | 94 | 101 |
| Funny | 17.3 | 11.5 | 28 | 18 |
| Fun | 28.4 | 25.5 | 46 | 40 |
| Strict | 4.9 | 6.4 | 8 | 10 |
| Did at least one task of care | 74.1 | 74.5 | 120 | 117 |

The percentages are printed in the report. The last two columns are worked out from them: each is the only whole number that gives the printed percentage.

## What it means
The Geena Davis Institute, a nonprofit that studies who is shown on screen and how, watched 149 episodes of 63 American shows made for children. It noted each mom and dad with a part in the story, once an episode. "Butt of the joke" means ridiculed, mocked or laughed at. Of the six measures in the table, that is the only one where the report marks the gap between dads and moms as larger than chance would explain.

The report's examples are physical: "Fathers were shown getting electrocuted, slipping on ice, falling from the sky, pushed off a cliff, tripping, and more." One dad "tripped while he was chasing after his son and fell into a bowl of mashed potatoes."

It also names a type, the "Doofus Dad": easily fooled, clumsy, lazy, clueless or embarrassing, but usually warm. 19 of the 85 different dads were clear examples.

## Family sitcoms, 1980 to 2017
![Three bars: a dad looked foolish while parenting 18% of the time in the 1980s, 31% in the 1990s and just over 50% from 2000 to 2017](CARD_2.png)

| Years | Dad looked foolish, share of his parenting moments in scenes with put-down jokes |
|---|---|
| 1980s | 18% |
| 1990s | 31% |
| 2000 to 2017 | just over 50% |

Erica Scharrer of the University of Massachusetts Amherst and her co-authors took 34 top-rated family sitcoms, two episodes of each, and 578 scenes in which a dad made a put-down joke or was the target of one. Parenting means giving advice, setting rules, or praising and correcting. Foolish means poor judgment, incompetence or childish behavior.

## The cream cheese ad
In Britain, ads "must not include gender stereotypes that are likely to cause harm, or serious or widespread offence". On August 14, 2019, the Advertising Standards Authority upheld 128 complaints about an ad for Philadelphia. Two new dads choose their lunch while their babies ride off on a restaurant's conveyor belt. One says: "Let's not tell mum".

The ruling: "We therefore concluded that the ad perpetuated a harmful stereotype, namely that men were ineffective at childcare, and was in breach of the Code." The ad was not to appear again in that form.

## What the other side says
- **The maker of the ad, Mondelez,** said that the ad showed "a positive image of men with a responsible and active role in childcare", and that the dads were only distracted for a moment.
- **The children's shows were kind to dads in other ways.** Dads were on screen as often as moms, and the report calls them equally warm. They shone at teaching and play.

## What speaks against a big reading
- About four in five dads weren't the joke.
- In the sitcoms, dads were not the target of a larger share of all the jokes over the years. What rose was how often they looked foolish while parenting. Dads also had fewer parenting moments in the newer sitcoms.
- The British rule covers ads, not shows. It covers stereotypes of women in the same way: an ad for Volkswagen was banned the same day for how it showed a woman.
- Nothing here shows what the jokes do to children, or why they were written. More in `LIMITS.md`.

## Sources
- **Children's shows:** Geena Davis Institute, Present but Punchlines: Fathers in Children's Television, November 2026, pp. 2-3, 8-14 and 20: https://geenadavisinstitute.org/wp-content/uploads/2026/10/GDI-2026_Present-but-Punchlines-Fathers-in-Childrens-Television.pdf
- **Sitcoms, the percentages:** Erica Scharrer, Why are sitcom dads still so inept?, June 16, 2020: https://www.scholarsandstorytellers.com/blog/what-sitcom-dads-tell-us-about-american-fatherhood
- **Sitcoms, the summary of the paper:** Scharrer and co-authors, Disparaged dads?, Psychology of Popular Media 10(2), 2021, pp. 275-287: https://doi.org/10.1037/ppm0000289
- **The ad:** Advertising Standards Authority, ruling on Mondelez UK Ltd, August 14, 2019, G19-1023670: https://www.asa.org.uk/rulings/mondelez-uk-ltd-G19-1023670.html
- **The Volkswagen ad of the same day:** Global News, August 2019: https://globalnews.ca/news/5774235/uk-bans-gender-stereotype-ads

Days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts again and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open the report and go to Table 4 on p. 13.
