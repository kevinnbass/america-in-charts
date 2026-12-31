# To teach computers hate speech, they collected Fox News readers

![A passage from a report: 1,528 comments, 435 of them labeled as hateful, all from ten discussions on the Fox News website in August 2016. Below, a table of searches for tweets. Tweets to The New Yorker, 8.3 percent offensive in a trial run, were dropped. Tweets to Breitbart, 31.6 percent offensive in the finished collection, stayed. Tweets with the word liberals were offensive more often than tweets with MAGA, 38.0 against 27.7 percent. At the bottom, four collections and where they went: Fox News, The_Donald, The_Donald again, Breitbart.](CARD.png)

**A second card, one point only:**

![To teach computers hate speech, researchers collected Fox News readers' comments](CARD__v2.png)

[That card in words](ALT__v2.txt). Draw it again: `python build/bigcard.py build/card_v2.json CARD__v2.png`.

**A third card: the Texas collection alone.**

![Title: 1,528 comments to teach computers hate speech. All from Fox News readers. Collected by researchers at Texas A&M University for a report of 2017. A bar to scale shows 1,528 comments from the Fox News website: 435 marked hateful, 1,093 not marked hateful. From any other news site: 0. Below it, the passage on page 3 of their report: 'Certain user screen names indicate hatefulness, which imply that comments posted by these users are likely to contain hate speech. In the following example, commie is a slur for communists.' Foot: 'The report's example is a comment by nocommie11 that speaks of 'unwashed masses'.'](CARD__v3.png)

[That card in words](ALT__v3.txt). The report has a section on screen names, page 3. Its example, whole:

> Certain user screen names indicate hatefulness, which imply that comments posted by these users are likely to contain hate speech. In the following example, commie is a slur for communists. (6)nocommie11: Blah blah blah. Israel is the only civilized nation in the region to keep the unwashed masses at bay.

Draw it again: `python3 -IB build/card_v3/draw.py OUT.png`.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

Four teams of researchers built collections of comments and tweets that can train AI to find hate or offensive speech. They took from Fox News, from The_Donald, the Reddit forum of Trump's supporters, and from Breitbart. None of the four ended up with a news site or a forum of the left. One tried The New Yorker and dropped it.

## The four collections

| Who | Year | Where they went | How much | Marked as hateful |
| --- | --- | --- | --- | --- |
| [A university in Texas](https://arxiv.org/pdf/1710.07395) | 2017 | Fox News: ten articles with discussions popular in August 2016 | 1,528 comments | 435 |
| [UC Santa Barbara and Intel](https://arxiv.org/pdf/1909.04251) | 2019 | ten Reddit forums, The_Donald among them; and Gab, another network | 22,324 Reddit comments and 33,776 Gab posts | 5,257 and 14,614 |
| [A Greek university](https://arxiv.org/pdf/2006.08328v2) | 2021 | The_Donald, three other Reddit forums and YouTube | 998 comments | 433 |
| [A team of six from four countries](https://aclanthology.org/N19-1144.pdf) | 2019 | Twitter: tweets sent to Breitbart, and searches for everyday and political words | 14,100 tweets | 33% (offensive, not hateful) |

[The same table with what came of a site of the left](tables/four_collections.tsv). [Every quotation with its team, document, address, place and day](tables/quotations.tsv).

**A university in Texas.** All the comments come from [ten discussions on one website](https://arxiv.org/pdf/1710.07395):

> The Fox News User Comments corpus consists of 1528 annotated comments (435 labeled as hateful) that were posted by 678 different users in 10 complete news discussion threads in the Fox News website.

> The 10 threads were manually selected and represent popular discussion threads during August 2016.

**UC Santa Barbara and Intel.** [They write](https://arxiv.org/pdf/1909.04251):

> we referenced the list of the whiniest most low-key toxic subreddits

> we collect data from ten subreddits: r/DankMemes, r/Imgoingtohellforthis, r/KotakuInAction, r/MensRights, r/MetaCanada, r/MGTOW, r/PussyPass, r/PussyPassDenied, r/The_Donald, and r/TumblrInAction

> We collect data from all the Gab posts in October 2018.

**A Greek university.** Its report describes [one of its four Reddit forums](https://arxiv.org/pdf/2006.08328v2) like this:

> The_Donald, a subreddit where the participants create discussions and memes supportive of U.S. President Donald Trump. This channel has been described as hosting conspiracy theories and racist, misogynous, Islamophobic, and antisemitic content.

**The fourth team.** It looked at [an outlet on each side](https://aclanthology.org/N19-1144.pdf):

> We included left (@NewYorker) and far-right (@BreitBartNews) news accounts because there tends to be political offense in the comments for such accounts.

> We excluded some keywords that were not high in offensive content during the trial annotation such as 'they are' and 'to:NewYorker'.

## Every search for tweets by the fourth team

| Search | Offensive | Part |
| --- | ---: | --- |
| medical marijuana | 0.0% | trial run, then dropped |
| they are | 5.9% | trial run, then dropped |
| to:NewYorker | 8.3% | trial run, then dropped |
| you are | 21.0% | finished collection |
| she is | 26.6% | finished collection |
| to:BreitBartNews | 31.6% | finished collection |
| he is | 32.4% | finished collection |
| gun control | 34.7% | finished collection |
| -filter:safe | 58.9% | finished collection |
| conservatives | 23.2% | finished collection |
| antifa | 26.7% | finished collection |
| MAGA | 27.7% | finished collection |
| liberals | 38.0% | finished collection |

"to:" means a tweet sent to that account. "-filter:safe" means tweets that Twitter had flagged as unsafe. The first three numbers come from the trial run and the others from the finished collection, so 8.3% and 31.6% weren't measured on the same set. [The table as a file](tables/searches_for_tweets.tsv).

## The whole catalogue

All four are in the [Hate Speech Dataset Catalogue](https://hatespeechdata.com/). It says what its collections are for:

> This page catalogues datasets annotated for hate speech, online abuse, and offensive language. They may be useful for e.g. training a natural language processing system to detect this language.

| What was counted | Number |
| --- | ---: |
| entries in the catalogue | 123 |
| entries whose document was opened | 98 |
| entries that name only the right | 7 |
| entries that name only the left | 6 |
| entries that name both sides | 15 |
| entries that name no side | 70 |
| entries that took from Fox News or The_Donald | 5 |
| entries that tried both sides and dropped the left one | 2 |
| entries from a white supremacist forum | 1 |
| entries that took from a news site or forum of the left alone | 0 |

[Each number with its rule](tables/what_was_counted.tsv). [All 123 entries](tables/whole_catalogue.tsv).

## What speaks against a big reading

1. **They went where the hate was.** Two reports say so. The Reddit forums came from a list of toxic ones, and the fourth team chose accounts where "there tends to be political offense in the comments". In the trial run The New Yorker's tweets had little of it, 8.3%, and that is the reason the report gives for dropping them. It dropped "they are" and "medical marijuana" for the same reason.
2. **Tweets with the word "liberals" were offensive more often than tweets with "MAGA".** It was 38.0% against 27.7%. Tweets with "antifa" had 26.7% and tweets with "conservatives" 23.2%. So the finished collection of the fourth team isn't aimed at one side.
3. **The collections are old and small.** They are from 2017 to 2021. One has 998 comments and one has 1,528. The two larger ones have 14,100 tweets and 56,100 posts and comments. No document here shows that a system of today learns from them.
4. **The trial was tiny.** It had 300 tweets for nine searches, so the 8.3% for The New Yorker rests on a few dozen tweets at most if they were spread evenly. The report doesn't give the number for each search.
5. **The catalogue as a whole isn't one-sided.** Of the 98 entries whose document was opened, 7 name only the right, 6 only the left, 15 both and 70 neither.
6. **Others took care.** One team that also used Reddit wrote that it was [removing forums](https://aclanthology.org/2021.naacl-main.182.pdf) that "had a clear political ideology".
7. **Politics is only a part of it.** Three of the four took from other places, too: Gab, YouTube, and forums that aren't about a party. In the fourth collection half of the tweets come from searches that have nothing to do with politics.
8. **The fourth team marked offensive tweets.** That is wider than hate speech and includes plain swearing. Insults against groups are one part of it.
9. **The Texas team marked every comment.** It didn't look for bad ones: "there is no biased data selection and all comments in each news comment thread were annotated". Of its 1,528 comments, 1,093 were not marked as hateful.
10. **The UC Santa Barbara collection has a second purpose.** It was also made to write answers to hateful posts.

## Check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved documents, `--papers FOLDER` finds every quotation in its document and reads the table of tweets again; that needs `pdftotext`. [Addresses, days and file hashes](sources.tsv). Both passages on the card are cut out of the PDF pages. The next sentence on the last line of the first one is left white. The marks are ours.
