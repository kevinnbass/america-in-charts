# The publisher's A.I. speech, and where the Times told of it

**Corrected on January 1, 2027. An earlier version of this page, its two cards and its folder name said that The New York Times didn't report the A.I. speech of its own publisher. That is what the journalist Mark Hertsgaard wrote on June 20, 2026, nineteen days after the speech. It didn't stay so: on August 10, 2026 the Times's newsletter The World told its readers of it, quoted it and linked to it.**

On June 1, 2026, A.G. Sulzberger, the publisher of The New York Times, accused the big A.I. companies of "brazen theft" in a speech in Marseille, France. Of Anthropic, the maker of the chatbot Claude, his prepared text says that it "has been unwilling to pay for the high-quality journalism it uses in its products." Those words carry a link to the Times's story on the settlement with BOOK authors, not to a story on journalism.

## Where the Times told of it

| Day | Where | What it tells |
|---|---|---|
| June 1, 2026 | [Press page of The New York Times Company](https://www.nytco.com/press/a-i-journalism-and-the-uncertain-future-of-the-public-square/) | The prepared text of the speech |
| June 20, 2026 | [Mark Hertsgaard in The New Republic](https://newrepublic.com/article/212095/sulzberger-big-tech-thief-liar) | "The Times itself didn't report on the speech." |
| August 10, 2026 | [The World, newsletter of the Times](https://www.nytimes.com/2026/08/10/world/journalism-us-colombia-quake.html) | Calls the text "an essay", links to it and quotes it: "Tech giants strip-mine news websites without permission or compensation". It names the lawsuit against OpenAI and Microsoft, not Anthropic |
| September 18, 2026 | [Opinion, by A.G. Sulzberger](https://www.nytimes.com/2026/09/18/opinion/nyt-175-anniversary-sulzberger.html) | An essay of his own. It says that journalism "is stolen and repurposed at unprecedented scale by the tech giants behind artificial intelligence" |

## What the Times printed of other people's charges, and of itself

| Day | Headline | What it tells, in our words |
|---|---|---|
| June 4, 2025 | [Reddit Sues Anthropic, Accusing It of Illegally Using Data From Its Site](https://www.nytimes.com/2025/06/04/technology/reddit-anthropic-lawsuit-data.html) | News. What the website Reddit accuses Anthropic of |
| August 6, 2025 | [New York Times Revenue Jumps 9.7% From Subscriptions and Ads](https://www.nytimes.com/2025/08/06/business/media/new-york-times-earnings.html) | News. The Times on its own earnings |
| September 5, 2025 | [Anthropic Agrees to Pay $1.5 Billion to Settle Lawsuit With Book Authors](https://www.nytimes.com/2025/09/05/technology/anthropic-settlement-copyright-ai.html) | News. The settlement, and what the authors accused the company of |
| December 5, 2025 | [New York Times Sues A.I. Start-Up Perplexity Over Use of Copyrighted Work](https://www.nytimes.com/2025/12/05/technology/new-york-times-perplexity-ai-lawsuit.html) | News. The Times on its own lawsuit |
| August 24, 2026 | [The Original Sin of Anthropic's Claude](https://www.nytimes.com/2026/08/24/opinion/claude-pirated-books-ai.html) | Opinion. An author who had sued Anthropic writes that it "had stolen our books" |

## What is left of it

Only the timing. In the first weeks the speech stood on the press page of The New York Times Company, and by Mark Hertsgaard's account not in the newspaper; ten weeks after it the Times told its readers of it in a newsletter. `CARD.png` and `CARD_2.png` in this folder belong to the earlier version. Their heading, and the words "What his newspaper reported of it", are wrong as the record stands today. They stay here only so that an address that somebody saved still opens.

## How to check

- Open the articles yourself: the addresses stand in the table above and in `sources.tsv`.
- Open the speech and look for "unwilling to pay". Open the newsletter of August 10, 2026 and look for "essay".
- `python3 build/count.py --check` makes the tables again and stops on a change. With `speech=FILE hertsgaard=FILE gazette_list=FILE` it also looks up the quotations in pages that you saved as text.
- `python3 build/draw.py` draws the two cards of the earlier version (needs Pillow).

## Sources

1. The New York Times Company, prepared text of the speech, June 1, 2026: https://www.nytco.com/press/a-i-journalism-and-the-uncertain-future-of-the-public-square/
2. Mark Hertsgaard, The New Republic, June 20, 2026: https://newrepublic.com/article/212095/sulzberger-big-tech-thief-liar
3. Press Gazette, story on the speech, June 2026: https://pressgazette.co.uk/news/new-york-times-chief-how-and-why-publishers-should-fight-ai-tsunami/
4. Press Gazette, list of lawsuits and licenses, December 17, 2026: https://pressgazette.co.uk/platforms/news-publisher-ai-deals-lawsuits-openai-google/
5. The five articles of The New York Times in the table above.
6. The New York Times, the newsletter of August 10, 2026 and the essay of September 18, 2026 in the first table.
