# The Times sues over A.I. copying. It has printed some itself.

**The New York Times has sued OpenAI, Microsoft and SpaceX over the copying of its news for A.I. On February 15, 2026 it printed a book review with language from The Guardian in it. A freelance reviewer's A.I. tool had put it there. In April 2026 it published two pictures made with A.I. tools, which its own policy rules out. The Times told its readers about both itself, in editors' notes dated April 1 and May 1, 2026.**

![Two dated passages side by side: the Times on its lawsuits, December 29, 2026, and its editors' note on a book review, April 1, 2026](CARD.png)

## The two cases

| What was published | Published | Told to readers | Days between | What A.I. did | What the Times did |
|---|---|---|---|---|---|
| Review of the novel "Watching Over Her" | February 15, 2026 | April 1, 2026 | 45 | A freelance reviewer's A.I. tool put words from The Guardian's review into the draft | Told readers in an editors' note |
| Tips for college graduates | April 19, 2026 | May 1, 2026 | 12 | A.I. tools had been used for both illustrations | Told readers in an editors' note, replaced one picture and took the other out |

## The words

| Day | About | The Times's words | Source |
|---|---|---|---|
| April 1, 2026 | the book review | "included language from an August 2025 review of the same book in The Guardian" | [1] |
| April 1, 2026 | the freelance reviewer | "used an A.I. tool that incorporated material from the Guardian review into his draft" | [1] |
| April 1, 2026 | the book review | "a clear violation of The Times's standards" | [1] |
| May 1, 2026 | the tips for graduates | "generative A.I. tools had been used in the creation of its two illustrations" | [2] |
| May 1, 2026 | the Times and pictures | "has a policy of not creating images with generative A.I. tools" | [2] |
| December 29, 2026 | its lawsuits | "The Times has sued OpenAI, Microsoft and SpaceX, claiming copyright infringement of news content related to A.I. systems." | [3] |

## What it means in plain words

The Times says in court that A.I. companies took its work. In February 2026 an A.I. tool carried another newspaper's words into the Times. It got through at a newspaper that knows the subject well enough to sue over it.

The lawsuit against OpenAI and Microsoft is older than the review: a Times story of November 3, 2025 already tells of it. That story is in the table of [another page](https://github.com/kevinnbass/america-in-charts/tree/main/figures/six_new_york_times_stories_tell_of_its_lawsuit_not_of_its_amazon_license).

## What the other side says

- **The Times told its readers about both cases itself.**
- **The reviewer was a freelancer**, and the words came in through a tool.
- **It called the review "a clear violation" of its standards.**
- **OpenAI and Microsoft have denied the claims** of the Times, as the Times itself reports [4].

## What speaks against a big reading

- **Two cases are two cases.** They are no rate and say nothing about other articles.
- **The two things aren't the same in law.** The lawsuits are about news content and A.I. systems. The review is about one draft by one freelancer.
- **The pictures are about a policy, not about copying.** The Times doesn't make images with A.I., and these were made with A.I. tools.
- **A printed mistake doesn't weaken a claim in court.**

More in `LIMITS.md`.

## Sources

1. The New York Times, "Editors' Note: April 1, 2026": https://www.nytimes.com/2026/03/31/pageoneplus/editors-note-april-1-2026.html
2. The New York Times, "Editors' Note: May 1, 2026": https://www.nytimes.com/2026/05/01/pageoneplus/editors-note-may-1-2026.html
3. The New York Times, "Musk, Altman, Zuckerberg and Others to Testify in Congress on A.I. Safety", December 29, 2026: https://www.nytimes.com/2026/12/29/technology/musk-altman-zuckerberg-congress-ai-safety.html
4. The New York Times, "Google Releases New Gemini Model With Guardrails Amid A.I. Safety Debate", September 30, 2026: https://www.nytimes.com/2026/09/30/technology/google-gemini-4-argon-ai-safety.html

Every address and day: `sources.tsv`. The passages: `sources/short_quotations.tsv`.

## How to check

- Open the two editors' notes and compare the words with the table.
- `python3 build/count.py --check` makes the tables again, counts the days and stops on one changed digit or word.
- `python3 build/count.py --check language=FILE` also looks up a quotation in the text of a page that you saved yourself. The keys are in `sources/short_quotations.tsv`.
- `python3 build/draw.py` draws the card (needs Pillow).
