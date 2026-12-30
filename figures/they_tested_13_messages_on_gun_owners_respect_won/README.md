# They tested 13 messages on gun owners. Respect won.

![Title: They tested 13 messages on gun owners. Respect won. The question was what gets a gun owner to speak up for gun laws. Panel 1, cut out of the study: "The main policy implication is that communication with firearm owners must consist of first expressing respect for their decision to own a gun, which should improve their feeling of alienation and build a bridge, allaying perceived animosity." Beside it: $599,413 awarded for the project by the Robert Wood Johnson Foundation; 1,550 gun owners in the test, 840 of them Republicans and 389 Democrats. Panel 2, a bar chart: after the respect message they were more willing to do eight things, compared with gun owners who read statistics. contact a public official 0.36, talk to friends or family 0.35, attend a meeting of health advocates 0.32, testify at a public hearing 0.26, win over other gun owners 0.26, write a comment online 0.23, win over people without guns 0.23, write a letter to the editor 0.18. Giving money did not rise. The foot: the authors want fewer gun deaths and say that most gun owners support such laws already; willing is not the same as doing.](CARD.png)

Researchers tested 13 messages on 1,550 gun owners to learn what gets them to speak up for gun laws. [The study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9527730) calls the one that showed respect for the decision to own a gun "The most effective message". [The Robert Wood Johnson Foundation awarded $599,413 for the project](https://www.evidenceforaction.org/grant/identifying-shared-values-support-inclusive-culture-health-around-firearms-what-communication), at the Boston University School of Public Health.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

## The study's advice

> The main policy implication is that communication with firearm owners must consist of first expressing respect for their decision to own a gun, which should improve their feeling of alienation and build a bridge, allaying perceived animosity.

The message also proposed to "take any proposal to ban guns or any specific types of guns off the table".

[Every quotation, with who says it, the document, the address, the exact words and the day](tables/quotations.tsv)

## What rose after the respect message

Three quarters of the gun owners read the respect message, one quarter read statistics on gun violence. The number is the difference between the two groups in how much the answer changed, as Table 5 of the study prints it. The p value says how easily chance alone would give such a difference.

| Willing to | Difference | p value |
| --- | ---: | ---: |
| Contact a public official | 0.36 | under 0.01 |
| Talk to friends or family | 0.35 | under 0.01 |
| Attend a meeting of health advocates | 0.32 | under 0.01 |
| Testify at a public hearing | 0.26 | 0.01 |
| Win over other gun owners | 0.26 | 0.01 |
| Write a comment online | 0.23 | 0.01 |
| Win over people without guns | 0.23 | 0.03 |
| Write a letter to the editor | 0.18 | 0.03 |
| All nine questions, average | 0.26 | under 0.01 |

The ninth thing was giving money to a gun violence prevention organization. The study names it as the one exception. [The table, with the standard errors and the statistics group](tables/after_the_respect_message.tsv)

## All 13 messages

| | About | Who read it | What changed |
| --- | --- | --- | --- |
| 1 | Belonging | one of five groups, by chance | more: willingness to speak up (0.17) |
| 2 | Reciprocity | one of five groups, by chance | less: support for background checks (-0.07); more: support for keeping guns from domestic abusers (0.09); more: support for keeping guns from people who are a danger (0.07); more: support for stand-your-ground laws (0.09) |
| 3 | Freedom | one of five groups, by chance | less: support for background checks (-0.06); more: support for police discretion over carry permits (0.07) |
| 4 | Care | one of five groups, by chance | no significant change |
| 5 | Loyalty | one of five groups, by chance | more: support for keeping guns from domestic abusers (0.13); more: support for keeping guns from people who are a danger (0.11); more: willingness to speak up (0.33) |
| 6 | Background checks, written for the first group | 387 gun owners, sorted by reasons and habits | no significant change |
| 7 | Background checks, written for the second group | 403 gun owners, sorted by reasons and habits | no significant change |
| 8 | Background checks, written for the third group | 237 gun owners, sorted by reasons and habits | more: support for keeping guns from people who are a danger (0.09) |
| 9 | Background checks, written for the fourth group | 130 gun owners, sorted by reasons and habits | no significant change |
| 10 | Background checks, written for the fifth group | 223 gun owners, sorted by reasons and habits | more: support for keeping guns from domestic abusers (0.06); more: support for keeping guns from people who are a danger (0.08); less: willingness to speak up (-0.15) |
| 11 | Background checks, written for the sixth group | 170 gun owners, sorted by reasons and habits | no significant change |
| 12 | Facts and numbers on gun violence | 25% of the gun owners, by chance | the comparison for the respect message |
| 13 | Respect for the decision to own a gun | 75% of the gun owners, by chance | more willing to do eight of nine things; the ninth is giving money |

Listed are the changes that Tables 3 to 5 of the study print as statistically significant. [The 13 messages as a table](tables/thirteen_messages.tsv) · [What was counted in the whole set, each with its rule](tables/counted.tsv)

Message 5 is the one told by a man who remembers hunting with his father. Message 8 went to the group with the most members of the National Rifle Association, 39%.

## What speaks against a big reading

1. **Most gun owners back such laws already.** The study says that "gun owners overwhelmingly support policies such as universal background checks", and that "the majority of gun owners are reluctant to publicly express their views". The aim was to get those people to speak up.
2. **The authors want fewer deaths.** They chose the laws "because of their effectiveness in homicide prevention". They also write that "public health professionals must still respect the decision that gun owners have made to protect themselves and their families."
3. **Willing is not the same as doing.** The study measured answers in a survey. It doesn't report that anybody called an official or testified.
4. **That respect won is the authors' verdict, not one race of 13.** The respect message was compared with one other message, the statistics. The other 11 were tested in two earlier rounds, each against the answers before it. In the first round the hunting message raised the average willingness by 0.33, and the respect message's average is 0.26. The two numbers are measured in different ways.
5. **It wasn't respect alone.** The same message took gun bans off the table and proposed that "people who pose a high risk of violence based on their criminal history should not be allowed to possess guns".
6. **It shows no change of mind on a law.** After the third round "the policy measures at the end of experiment 3 could not be repeated", so the respect message's effect on support for laws is not known.
7. **The money paid for more than this test.** The project ran for 36 months and produced other publications, among them a national survey of gun owners.

## Check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. To find every quotation again and read the three tables of results again, save the two pages of [sources.tsv](sources.tsv) under the file names given there and add `--papers FOLDER`. A website may change, and then the hashes differ. The passages on the card are cut out of the saved page of the study, drawn in a browser. The marks are ours, and so are the short labels on the bars.

The study is by Claire Boine, Michael Siegel and Abdine Maiga, Injury Epidemiology 9:30 (2022), published under [CC BY 4.0](http://creativecommons.org/licenses/by/4.0/).
