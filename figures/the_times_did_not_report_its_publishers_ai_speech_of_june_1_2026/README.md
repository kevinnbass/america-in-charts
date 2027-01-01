# The Times didn't report its own publisher's A.I. speech

**On June 1, 2026, A.G. Sulzberger, the publisher of The New York Times, accused the big A.I. companies of "brazen theft" in a speech in Marseille, France. Of Anthropic, the maker of the chatbot Claude, his prepared text says that it "has been unwilling to pay for the high-quality journalism it uses in its products." On June 20 the journalist Mark Hertsgaard wrote in The New Republic: "The Times itself didn't report on the speech. Instead, the business side of the paper issued a press release containing the text."**

![The publisher's sentence on Anthropic of June 1, 2026, and below it Mark Hertsgaard's sentence of June 20, 2026: The Times itself didn't report on the speech](CARD.png)

His words "unwilling to pay" carry a link to the Times's story on the settlement with BOOK authors, not to a story on journalism.

## The speech and the report

| Day | Who | Exact words |
|---|---|---|
| June 1, 2026 | A.G. Sulzberger, prepared text | "Even Anthropic, often held up for its commitment to ethical A.I. development, has been unwilling to pay for the high-quality journalism it uses in its products." |
| June 1, 2026 | A.G. Sulzberger, prepared text | "Our profession has been too quiet" |
| June 20, 2026 | Mark Hertsgaard, The New Republic | "The Times itself didn't report on the speech." |
| June 20, 2026 | Mark Hertsgaard, on a view of "newsroom traditionalists" | "We (almost) never report on ourselves." |

## What the Times did print

![Three pieces in the Times with charges of other people against Anthropic, and between them the publisher's speech](CARD_2.png)

| Day | Headline | What it tells, in our words |
|---|---|---|
| June 4, 2025 | [Reddit Sues Anthropic, Accusing It of Illegally Using Data From Its Site](https://www.nytimes.com/2025/06/04/technology/reddit-anthropic-lawsuit-data.html) | News. What the website Reddit accuses Anthropic of |
| August 6, 2025 | [New York Times Revenue Jumps 9.7% From Subscriptions and Ads](https://www.nytimes.com/2025/08/06/business/media/new-york-times-earnings.html) | News. The Times on its own earnings |
| September 5, 2025 | [Anthropic Agrees to Pay $1.5 Billion to Settle Lawsuit With Book Authors](https://www.nytimes.com/2025/09/05/technology/anthropic-settlement-copyright-ai.html) | News. The settlement, and what the authors accused the company of |
| December 5, 2025 | [New York Times Sues A.I. Start-Up Perplexity Over Use of Copyrighted Work](https://www.nytimes.com/2025/12/05/technology/new-york-times-perplexity-ai-lawsuit.html) | News. The Times on its own lawsuit |
| August 24, 2026 | [The Original Sin of Anthropic's Claude](https://www.nytimes.com/2026/08/24/opinion/claude-pirated-books-ai.html) | Opinion. An author who had sued Anthropic writes that it "had stolen our books" |

## What it means

A newspaper's publisher made a speech on a fight that the paper itself covers. A reader of the paper could learn what authors and Reddit said about Anthropic. What the publisher said stood on the press page of The New York Times Company.

## What the other side says

- **It's an old habit.** Hertsgaard explains the missing report with a view "long held by newsroom traditionalists": "We (almost) never report on ourselves."
- **The text was public.** The New York Times Company put it on its press page on the same day.
- **Anthropic**, on the lawsuit of Reddit: "We disagree with Reddit's claims and will defend ourselves vigorously."

## What speaks against a big reading

- **It's one speech.** The Times does report on itself: its earnings and its lawsuits are in the table.
- **The Times printed hard words about Anthropic**, in its news and on its opinion page. Nothing here says that the Times favors Anthropic.
- **Anthropic wasn't the only one.** The same passage names Meta, Perplexity and OpenAI, and the speech says why the Times took OpenAI, Microsoft and Perplexity to court.
- **The Times wasn't the only one that was quiet.** Hertsgaard writes of "little other coverage" and names a few exceptions.
- **The sentence on Anthropic is of June 2026.** Press Gazette lists a content license between the Associated Press and Anthropic under November 6, 2026, first reported by Adweek.

More in `LIMITS.md`.

## How to check

- Open the articles yourself: the addresses stand in the table above and in `sources.tsv`.
- Open the speech and look for "unwilling to pay". Open the column and look for "didn't report".
- `python3 build/count.py --check` makes the tables again and stops on a change. With `speech=FILE hertsgaard=FILE gazette_list=FILE` it also looks up the quotations in pages that you saved as text.
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. The New York Times Company, prepared text of the speech, June 1, 2026: https://www.nytco.com/press/a-i-journalism-and-the-uncertain-future-of-the-public-square/
2. Mark Hertsgaard, The New Republic, June 20, 2026: https://newrepublic.com/article/212095/sulzberger-big-tech-thief-liar
3. Press Gazette, story on the speech, June 2026: https://pressgazette.co.uk/news/new-york-times-chief-how-and-why-publishers-should-fight-ai-tsunami/
4. Press Gazette, list of lawsuits and licenses, December 17, 2026: https://pressgazette.co.uk/platforms/news-publisher-ai-deals-lawsuits-openai-google/
5. The five articles of The New York Times in the table above.
