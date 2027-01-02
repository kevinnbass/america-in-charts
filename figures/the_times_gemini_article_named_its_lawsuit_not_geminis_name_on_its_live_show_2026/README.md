# The Times told readers who it sues, not who sponsors its show

**On September 30, 2026 The New York Times wrote about Google's newest Gemini model. The article told readers that the Times has sued OpenAI and Microsoft, two rivals of Google. It didn't tell them that Google Gemini presents "The Athletic LIVE", a live show that the New York Times Company had announced on September 2, four weeks earlier. The ethics handbook of the Times has rules on telling readers about the money of outside writers and about stories done with outside money. It has no such rule for the company that owns the newspaper.**

![Two rows: OpenAI and Microsoft, whom the Times has sued, named in the article; Google Gemini, which presents a live show of the same company, not named as such in the article](CARD.png)

## The two ties in September 2026

| Tie to the Times or its company | Company | Shown by | Day | Told in the article of September 30 |
|---|---|---|---|---|
| The Times has sued it | OpenAI and Microsoft | the article itself | September 30, 2026 | yes |
| It presents a live show of The Athletic, the sports site of the same company | Google Gemini | press release of The New York Times Company | September 2, 2026 | no |

From the release to the article it is 28 days.

## The words

The New York Times Company, press release, September 2, 2026 [1]:

> "The Athletic LIVE" is presented by Google Gemini.

The New York Times, September 30, 2026 [2]:

> "The New York Times has sued OpenAI and Microsoft, claiming copyright infringement of news content related to A.I. systems. The two companies have denied those claims."

The handbook "Ethical Journalism", as shown on January 1, 2027 [3]:

| Part of chapter 1 | For whom | The words |
|---|---|---|
| Nonjournalist Contributors | outside writers | "Whenever the subject matter focuses on areas in which the writer has a significant financial stake, that fact should be disclosed to readers." |
| Outside Partnerships and Funding | stories done with outside money | "stories done with an outside partner or outside funding should normally carry a tagline noting the collaboration" |
| The test | journalists who aren't sure | "If there are aspects of our work that we would rather a reader not know, we may need to think again." |

## What it means in plain words

A health expert with a stake in a medical company who writes for the Times about health care should tell readers. A story done with outside money should normally carry a line about it. The handbook, more than 10,000 words long, doesn't say what readers should be told when the company that owns the newspaper does business with a company in the story.

The article had room for one tie, the lawsuit. The other would have taken one sentence more.

## What the other side says

- **The newsroom has nothing to do with the sponsors.** News and advertising are two separate sides of the house.
- **The sponsorship was public.** The company announced it itself, in its own press release.
- **The show is about sports.** The article is about an A.I. model and its safety.
- **The rules in the table are for other cases.** One is for outside writers, one for stories done with outside money. The article is neither, and it breaks no rule quoted here.

## What speaks against a big reading

- **One article is one article.** It doesn't show how the Times handles other sponsors or other stories.
- **A sponsor isn't a lawsuit.** A lawsuit over A.I. is closer to an article on A.I. than a sports show is.
- **Nothing here shows that the sponsorship changed a word of the article.**
- **The Times does tell of business ties in other pieces.** At least ten tell of its license with Amazon: see [another page](https://github.com/kevinnbass/america-in-charts/tree/main/figures/six_new_york_times_stories_tell_of_its_lawsuit_not_of_its_amazon_license).

More in `LIMITS.md`.

## Sources

1. The New York Times Company, "The Athletic Launches 'The Athletic LIVE,' Its First YouTube Live Show", September 2, 2026: https://www.nytco.com/press/the-athletic-launches-the-athletic-live-its-first-youtube-live-show/
2. The New York Times, "Google Releases New Gemini Model With Guardrails Amid A.I. Safety Debate", September 30, 2026: https://www.nytimes.com/2026/09/30/technology/google-gemini-4-argon-ai-safety.html
3. The New York Times, "Ethical Journalism", handbook, as shown on January 1, 2027: https://www.nytimes.com/editorial-standards/ethical-journalism.html

Every address and day: `sources.tsv`. The passages: `sources/short_quotations.tsv`.

## How to check

- Open the press release and go to the sentence "is presented by Google Gemini".
- Open the article and search it for "sued", "sponsor", "presented by" and "The Athletic". The Athletic stands only in the menu of the page.
- Open the handbook and search it for "Times Company", "tagline" and "disclos".
- `python3 build/count.py --check` makes the tables again, counts the days and stops on one changed digit or word.
- `python3 build/count.py --check release=FILE` also looks up a quotation in the text of a page that you saved yourself. The keys are in `sources/short_quotations.tsv`.
- `python3 build/draw.py` draws the card (needs Pillow).
