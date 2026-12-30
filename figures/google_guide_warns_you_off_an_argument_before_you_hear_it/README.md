# Google's guide warns you off an argument before you hear it

![A box from page 8 of the guide, headed EXAMPLE: HUMANS AND CLIMATE CHANGE, with one passage marked: warning people to be skeptical of those who seek to cast doubt on the scientific consensus, without necessarily debating the facts of this specific claim about a petition. Beside it the three steps of prebunking and one of its goals. Below, a line from page 20: consider partnering with a group or creator that has a stronger relationship with that audience.](CARD.png)

Google helped write a guide to "prebunking": warning people about an argument before they meet it. Its box on climate change says to warn people about those who cast doubt, "without necessarily debating the facts of this specific claim about a petition". If the audience may not trust you, it says, consider a partner that the audience is closer to. The guide calls what it works against misinformation. "Warns you off an argument" is our wording.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

The guide is ["A Practical Guide to Prebunking Misinformation"](https://prebunking.withgoogle.com/docs/A_Practical_Guide_to_Prebunking_Misinformation.pdf), 2022, by the University of Cambridge, Jigsaw (a team at Google) and BBC Media Action (the BBC's international development charity).

## The example, page 8

The guide gives this statement:

> "31,000 scientists have signed a petition: many climate scientists disagree over whether human release of greenhouse gasses are harming the Earth's climate."

It says of it:

> This claim is one of many falsehoods that are part of the broader, misleading narrative that there is no scientific consensus on human-caused climate change and that climate change is instead part of Earth's natural cycle.

And then:

> Prebunking can address this broader narrative, warning people to be skeptical of those who seek to cast doubt on the scientific consensus that humans are contributing to climate change, without necessarily debating the facts of this specific claim about a petition.

## How prebunking works

| Step | Words of the guide | Page |
| --- | --- | ---: |
| A warning | "alerting them that they are likely to encounter misleading messages in the near future" | 7 |
| A weak dose, with the answer | "weakened example of the misinformation", and "equipping them with counter-arguments in advance" | 7 |
| Before you're convinced | "Before audiences have been convinced" | 19 |

Among the goals on page 22:

> change their perceptions of an actor spreading misinformation (e.g. trustworthiness of a misinformation source)

## If the audience doesn't trust you, page 20

> If you are concerned about the level of trust an audience has in you, consider partnering with a group or creator that has a stronger relationship with that audience.

[Every passage, with page, address and day](tables/passages.tsv)

## The whole guide, counted

All 36 pages with the reference list. We counted every place where the letters stand, so "trust" is also counted in "trustworthy". Capital letters and spaces don't count.

| Letters | Times | Pages |
| --- | ---: | --- |
| petition | 2 | 8 |
| debating the facts | 1 | 8 |
| climate change | 11 | 5, 8, 9, 21, 33 |
| facts | 2 | 8, 23 |
| transparent | 2 | 25, 30 |
| trust | 13 | 9, 13, 17, 20, 22, 26, 27 |
| brainwash | 1 | 7 |
| YouTube | 2 | 11, 13 |
| Google | 2 | 2 |
| Jigsaw | 9 | 1, 2, 11, 14, 19, 29 |
| sponsor | 0 | none |
| disclos | 0 | none |

[The counts, with the rule](tables/whole_guide_counts.tsv)

## What speaks against a big reading

1. **The petition is the guide's example of a false claim.** The guide calls it "one of many falsehoods". We don't say that the petition is right.
2. **"Without necessarily debating the facts" is about that one claim.** Elsewhere the guide speaks of "a refutation grounded in specific facts" (page 23) and says to "be transparent about where your information comes from" (page 30). One of the three parts of a prebunk is to "explain the narrative/ technique and how it is manipulative" (page 25). Another goal is to teach "accurate statistics" (page 22).
3. **The guide is by three, and Google's part is a team called Jigsaw.** The other two are the University of Cambridge and BBC Media Action.
4. **The ads on YouTube were a study, published in 2022, and it found that people got better at spotting tricks.** The guide speaks of five short videos, shown as ads of 30 or 90 seconds. They "improved people's detection of manipulation attempts" (page 13). They were about manipulation tricks, and the guide doesn't say that they were about climate change.
5. **The guide says that it doesn't want to tell people what to believe.** In its words, prebunking "focuses on how people are commonly manipulated and misled online, rather than directly challenging falsehoods or telling people what they need to believe" (page 6).
6. **Climate change is one of several examples.** Others are vaccines and white supremacist narratives (page 19).

## Check it

Open [the guide](https://prebunking.withgoogle.com/docs/A_Practical_Guide_to_Prebunking_Misinformation.pdf). The page numbers printed in it are the ones used here.

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the PDF of the guide in a folder, saved as `google_prebunking_guide.pdf`, `--papers FOLDER` finds every passage on its page and counts the words again. That needs `pdftotext`. [Address, day and file hashes](sources.tsv). The two cuttings on the card are prints of pages 8 and 20. The marks are ours.
