# Grok 5 beside its rivals: price, time and wrong answers, January 2027

**SpaceX charges $6 for a million tokens that Grok 5 writes. The makers of the four other AIs in the top five of the Artificial Analysis Intelligence Index charge $15 to $40. When Grok 5 at its top setting didn't have the right answer it gave a wrong one in 6.1% of the cases, and the other four in 14.4% to 64.0%. Three of the four score higher on the index.**

![Price of a million tokens written: Grok 5 $6, Gemini 4 Neon $15, Claude Opus 5.6 $20, GPT-6.3 Astra $40, Claude Fable 5.2 $40](CARD.png)

| AI | Setting | Score | Price, a million tokens read | written | Cost per task | Minutes per task | Wrong answers among those that weren't right |
|---|---|---:|---:|---:|---:|---:|---:|
| Grok 5 | high | 60 | $2 | $6 | $2.98 | 5.0 | 10.5% |
| Grok 5 | max | 60 | $2 | $6 | $6.97 | 10.1 | 6.1% |
| GPT-6.3 Astra | max | 61 | $8 | $40 | $9.33 | 18.7 | 64.0% |
| Claude Opus 5.6 | max | 65 | $4 | $20 | $11.54 | 27.9 | 31.0% |
| Claude Opus 5.6 | high | 61 | $4 | $20 | $2.20 | 6.4 | 34.7% |
| Claude Fable 5.2 | max | 62 | $8 | $40 | $32.67 | 51.9 | 59.3% |
| Gemini 4 Neon | xhigh | 59 | $3 | $15 | $10.79 | 22.3 | 14.4% |

A token is a piece of text, a word or a part of one. Cost per task is what Artificial Analysis paid on average for one task of its index.

Artificial Analysis is a company that tests AIs. It isn't a part of any of the makers.

## When an AI doesn't know

![Share of wrong answers among all that weren't right: Grok 5 6%, Gemini 4 Neon 14%, Claude Opus 5.6 31%, Claude Fable 5.2 59%, GPT-6.3 Astra 64%](CARD_2.png)

The test is called AA-Omniscience. By its makers the number "measures how often the model answers incorrectly when it should have refused or admitted to not knowing the answer". Two smaller Gemini models have 4 percent, less than Grok 5.

## Time, each at its top setting

![Minutes per task at the top setting: Grok 5 10, GPT-6.3 Astra 19, Gemini 4 Neon 22, Claude Opus 5.6 28, Claude Fable 5.2 52](CARD_3.png)

## SpaceX's own test

![Score on SpaceX's test of rocket guidance, navigation and control: Grok 4.7 33.1%, Grok 5 94.8%](CARD_4.png)

SpaceX tests its AI on "real-world problems that SpaceX guidance, navigation, and control (GNC) engineers have had to solve in the design of reusable rockets". Grok 4.7 scored 33.1 percent with 191,000 tokens on average, Grok 5 94.8 percent with 122,000, both at the setting "high".

## What speaks against a big reading

- **Grok 5 isn't first overall.** Claude Opus 5.6, Claude Fable 5.2 and GPT-6.3 Astra score higher on the index.
- **At lower settings others are cheaper.** Claude Opus 5.6 at "high" scores 61 at $2.20 a task, Grok 5 at "high" 60 at $2.98. So a low price for each token isn't always a low bill. With every AI at its top setting Grok 5 costs the least of the five.
- **The time holds for the top setting.** At "high" Grok 5 takes 5.0 minutes a task, and Claude Opus 5.6 6.4.
- **A low share of wrong answers isn't a high share of right ones.** An AI that often says that it doesn't know does well on this number. By right answers Claude Fable 5.2 is first on the same test.
- **The rocket test is SpaceX's own.** Its tasks aren't public, and nobody else can repeat it.
- **These numbers move.** They stood on the pages on January 2, 2027, two days after the release, and Grok 5 was a beta then.

## How to check

`python3 build/count.py --check` makes the table and the four cards again and stops on one changed digit. `python3 build/count.py --write` writes them (needs Pillow). The numbers come from `sources/`, which holds them as the pages gave them.

## Sources

1. Artificial Analysis, "Grok 5: Intelligence, Performance & Price Analysis", read January 2, 2027: https://artificialanalysis.ai/models/grok-5
2. Artificial Analysis, AA-Omniscience, read January 2, 2027: https://artificialanalysis.ai/evaluations/omniscience
3. Artificial Analysis, "Claude Opus 5.6: Intelligence, Performance & Price Analysis", read January 2, 2027: https://artificialanalysis.ai/models/claude-opus-5-6
4. SpaceXSI, "Introducing Grok 5", December 31, 2026: https://spacexsi.com/news/grok-5
