# The Times guide to Google's A.I. agent doesn't mention its Google deal

**On December 23, 2026, The New York Times ran a guide that shows readers how to give Google's new A.I. agent access to their Gmail and calls that agent "relatively safer to work with". Eight days earlier, The New York Times Company had announced a deal that licenses Times articles for Google's A.I. products. The guide doesn't mention the deal. It doesn't mention either that Google Gemini, the app in the guide, presents a live show of The Athletic, the sports site of the same company.**

![Two dated passages: the company's announcement of its deal with Google, December 15, 2026, and the newspaper's guide to Google's agent, December 23, 2026](CARD.png)

## The passages

The New York Times Company, press release, December 15, 2026:

> "The New York Times Company announced an expansion of our existing commercial partnership with Google, providing licensed Times content in Google's A.I. products and services."

The New York Times, guide of December 23, 2026:

> "That's what makes Google's agent relatively safer to work with. Because Google already has access to my Gmail, I feel more comfortable letting its agent manage my inbox than Meta or another company."

The guide also warns: privacy experts advise caution, such agents make mistakes, and "I don't recommend letting it buy things".

## Two pieces after the deal

| Days after the deal | Piece | What it has to do with Google | Tells of a lawsuit of the Times over A.I. | Tells of the Google deal |
|---|---|---|---|---|
| 1 | [States Sue A.I. Companies Over 'Ultrahazardous Activity'](https://www.nytimes.com/2026/12/16/technology/ai-lawsuit-states-new-mexico.html) | Google is one of the companies that the States sued | yes | no |
| 8 | [Google's A.I. Agent Has Arrived. Try These 5 Tasks.](https://www.nytimes.com/2026/12/23/technology/personaltech/google-gemini-ai-agent.html) | the guide is about Google's agent | no | no |

The article of December 16 says: "The New York Times has sued OpenAI, Microsoft and SpaceX's A.I. unit, claiming copyright infringement of news content related to A.I. systems."

Eight more pieces, from December 21 to 30, are on a page of their own: [the_times_named_google_and_its_lawsuits_not_its_google_deal_8_pieces](https://github.com/kevinnbass/america-in-charts/tree/main/figures/the_times_named_google_and_its_lawsuits_not_its_google_deal_8_pieces).

## Who pays

The press release doesn't speak of money. Press Gazette, a trade site on the news business, wrote on December 17, 2026: "The New York Times is the latest publisher to announce it will get paid by Google for the use of its content in AI experiences". It gives no sum for this deal.

An earlier deal between the two was worth about $100 million to the Times over three years, The Wall Street Journal reported on May 8, 2023, citing people familiar with the matter. Pixel Envy quotes the report.

## Gemini's name on a show

On September 2, 2026 The New York Times Company announced a live show of The Athletic. The release says: "'The Athletic LIVE' is presented by Google Gemini." Gemini is the app that the guide of December 23 tells readers to download. The guide doesn't mention the show. More on the show: [another page](https://github.com/kevinnbass/america-in-charts/tree/main/figures/the_times_gemini_article_named_its_lawsuit_not_geminis_name_on_its_live_show_2026).

## What the other side says

- **The deal licenses news articles.** No paper here says that it covers the agent in the guide.
- **The guide gives a reason for "safer":** Google has the mail already.
- **The guide warns its readers, too.**
- **A writer needn't know of a contract of the company.** Newsroom and business side are two different offices.
- **The deal was public.** The company announced it itself, with Google in the headline.

## What speaks against a big reading

- Two pieces are two pieces. They don't show how often the deal is left out.
- The Times told of its license with Amazon in at least ten pieces, from May 29, 2025 to December 8, 2026.
- Neither piece says why the deal isn't in it, and nothing here gives a reason.

More in `LIMITS.md`.

## Sources

1. The New York Times Company, press release, December 15, 2026: https://www.nytco.com/press/the-new-york-times-and-google-expand-relationship-to-include-a-i-content-agreement/
2. The New York Times, the two pieces in the table, read whole in saved copies, January 1, 2027.
3. Press Gazette, December 17, 2026: https://pressgazette.co.uk/platforms/news-publisher-ai-deals-lawsuits-openai-google/
4. Pixel Envy, May 8, 2023, quoting The Wall Street Journal of that day: https://pxlnv.com/linklog/google-nyt-deal/
5. The New York Times Company, press release, September 2, 2026: https://www.nytco.com/press/the-athletic-launches-the-athletic-live-its-first-youtube-live-show/

Every address, day and checksum: `sources.tsv`.

## How to check

- Open the two pieces yourself and search each one for "licens", "partner" and "agreement".
- `python3 build/count.py --check` makes the table again and stops on one changed digit or word.
- `python3 build/draw.py` draws the card (needs Pillow).
