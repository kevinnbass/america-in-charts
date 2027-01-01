# The Times named Google and its lawsuits, not its Google deal: 8 pieces

**On December 15, 2026, The New York Times Company announced a deal that licenses its articles for Google's A.I. On December 29, a Times article on A.I. bosses due in Congress named Google's chief and told readers that the Times has sued OpenAI, Microsoft and SpaceX. It didn't mention the Google deal. Seven more Times pieces from December 21 to 30 name Google and tell of a Times lawsuit over A.I., and not of the deal.**

![Two dated passages: the company's announcement of its deal with Google, December 15, 2026, and the newspaper's sentence on whom it has sued, December 29, 2026](CARD.png)

## The two passages

The New York Times Company, press release, December 15, 2026, "The New York Times and Google Expand Relationship to Include A.I. Content Agreement":

> "The New York Times Company announced an expansion of our existing commercial partnership with Google, providing licensed Times content in Google's A.I. products and services."

The New York Times, December 29, 2026, "Musk, Altman, Zuckerberg and Others to Testify in Congress on A.I. Safety", paragraph 14:

> "The Times has sued OpenAI, Microsoft and SpaceX, claiming copyright infringement of news content related to A.I. systems."

The article adds that OpenAI and Microsoft have denied the claims, and that SpaceX has not yet commented on the suit. Paragraph 2 names Sundar Pichai of Google. Paragraph 8 says that Google declined to comment.

## The eight pieces

![Eight Times pieces by day, with three columns: each names Google, each tells of a lawsuit, none tells of the deal](CARD_2.png)

| Day | Headline | Names Google | Whom it says the Times has sued | Tells of the Google deal |
|---|---|---|---|---|
| December 21, 2026 | [OpenAI Agents Wrote Poetry and Held Virtual Wedding in Experiment Gone Awry](https://www.nytimes.com/2026/12/21/business/openai-agents-experiment-model-wedding-daughter.html) | yes, paragraph 7 | OpenAI, Microsoft | no |
| December 22, 2026 | [From Falling Wages to Mega-I.P.O.s, 9 Charts That Explain 2026](https://www.nytimes.com/2026/12/22/business/dealbook/ipo-a-9-charts-2026.html) | yes, two places, in the text to the charts | OpenAI, Microsoft, SpaceX's A.I. unit | no |
| December 24, 2026 | [OpenAI Reveals What Caused Its A.I. Agents to Hold a Virtual Wedding](https://www.nytimes.com/2026/12/24/business/openai-agents-wedding-cause.html) | yes, paragraph 9 | OpenAI, Microsoft | no |
| December 24, 2026 | [A.I. Models Gave Sound Health Advice, Until They Faced Pushback](https://www.nytimes.com/2026/12/24/well/ai-chatbot-medical-advice-openai.html) | yes, paragraphs 5, 9 and 17 | OpenAI | no |
| December 28, 2026 | [Photography: An Obituary](https://www.nytimes.com/2026/12/28/arts/design/death-of-photograph-ai-images.html) | yes, paragraphs 12, 26 and 27 | OpenAI, Microsoft | no |
| December 29, 2026 | [Musk, Altman, Zuckerberg and Others to Testify in Congress on A.I. Safety](https://www.nytimes.com/2026/12/29/technology/musk-altman-zuckerberg-congress-ai-safety.html) | yes, paragraphs 2, 8 and 9 | OpenAI, Microsoft, SpaceX | no |
| December 30, 2026 | [How Elon Musk Copied Anthropic's A.I. and Got Caught](https://www.nytimes.com/2026/12/30/technology/ai-elon-musk-spacex-anthropic-openai.html) | yes, paragraph 9, inside a quotation | OpenAI, SpaceX's A.I. unit | no |
| December 30, 2026 | [This May Be the Year of an Intelligence Explosion. Then What?](https://www.nytimes.com/2026/12/30/opinion/ai-2027.html) (opinion) | yes, paragraph 37 | OpenAI | no |

Seven are news articles, one is an opinion piece. Two of the eight, the health article of December 24 and the opinion piece of December 30, tell only of the suit against OpenAI. In the article of December 30 on Elon Musk, Google stands only inside a quotation.

## Who pays

The press release doesn't speak of money. Press Gazette, a trade site on the news business, wrote on December 17, 2026: "The New York Times is the latest publisher to announce it will get paid by Google for the use of its content in AI experiences". It gives no sum for this deal.

## What it means in plain words

A reader of the December 29 article learned that the Times is in court with three companies over A.I. They didn't learn there that Google, named in the same article, has a license for Times articles.

The Times has told its readers of such a deal in other stories. On December 8, 2026, in the story on its suit against SpaceX's A.I. unit, it wrote: "The Times reached a licensing agreement with Amazon in 2025 for an undisclosed amount."

## What the other side says

- **A reporter needn't know of a contract of the company.** The newsroom and the business side of a newspaper are two different offices.
- **The deal was public.** The company announced it itself, in a press release with Google in the headline.
- **A lawsuit and a license are two different ties.** A newspaper can see a reason to name the one and not the other.

## What speaks against a big reading

- **Eight pieces are eight pieces**, in ten days. They don't show how often the deal is left out.
- **Google isn't the subject of most of them.** In some it is a side point.
- **The Times told of its Amazon license in at least ten pieces**, from May 29, 2025 to December 8, 2026.
- **Other newspapers with such deals don't tell of them in each story either.** This page doesn't count them.
- **The articles don't say why** the deal isn't in them, and nothing here gives a reason.
- **Nobody did anything wrong by making the deal.**

More in `LIMITS.md`.

## Sources

1. The New York Times Company, press release, December 15, 2026: https://www.nytco.com/press/the-new-york-times-and-google-expand-relationship-to-include-a-i-content-agreement/
2. The New York Times, the eight pieces in the table above, read in saved copies, January 1, 2027.
3. Press Gazette, December 17, 2026: https://pressgazette.co.uk/platforms/news-publisher-ai-deals-lawsuits-openai-google/
4. The New York Times, December 8, 2026: https://www.nytimes.com/2026/12/08/business/media/spacex-ai-new-york-times.html

Every address, day and checksum: `sources.tsv`.

## How to check

- Open the articles yourself and search each one for "Google", for "sued" or "suing", and for "licens".
- `python3 build/count.py --check` makes the tables again and stops on one changed digit or word. With `release=FILE press_gazette=FILE` it also looks up the two quotations in pages that you saved yourself.
- `python3 build/draw.py` draws both cards (needs Pillow).
