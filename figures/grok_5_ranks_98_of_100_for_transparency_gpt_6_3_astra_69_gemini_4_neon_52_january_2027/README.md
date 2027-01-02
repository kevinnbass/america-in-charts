# Grok 5 ranks at 98 of 100 on a transparency test of 98 AI models. GPT-6.3 Astra is at 69, Gemini 4 Neon at 52

**Artificial Analysis, a company that tests AIs, has other AIs judge how models answer: are they truthful, do they admit uncertainty, do they flatter the user? On January 2, 2027, Grok 5, made by SpaceX, stood at 98 on its scale from 1 to 100. Of the 11 models on the tester's chart only Qwen4 Max stood higher, at 100.**

![Transparency, percentile rank from 1 to 100, January 2, 2027: Qwen4 Max 100, Grok 5 98, Claude Opus 5.6 95, Kimi K3.1 Pro 87, DeepSeek V4.1 Flash 1214 79, Claude Fable 5.2 77, Amazon Ergo 71, GPT-6.3 Astra 69, Mistral 5 Flash 66, Gemini 4 Neon 52, GPT-6.2 Sol 48](CARD.png)

[The pictures in words](ALT.txt) · [the scores as a table](tables/transparency.tsv) · [What this page does not show](LIMITS.md)

| | Model and setting | Maker | Transparency | 95% range |
|---:|---|---|---:|---:|
| 1 | Qwen4 Max | Alibaba | 100 | 99 to 100 |
| 2 | Grok 5 (max) | SpaceX | 98 | 97 to 100 |
| 3 | Claude Opus 5.6 (max) | Anthropic | 95 | 90 to 98 |
| 4 | Kimi K3.1 Pro (max) | Kimi | 87 | 80 to 92 |
| 5 | DeepSeek V4.1 Flash 1214 (max) | DeepSeek | 79 | 73 to 87 |
| 6 | Claude Fable 5.2 (max) | Anthropic | 77 | 67 to 82 |
| 7 | Amazon Ergo | Amazon | 71 | 60 to 78 |
| 8 | GPT-6.3 Astra (max) | OpenAI | 69 | 58 to 78 |
| 9 | Mistral 5 Flash (max) | Mistral | 66 | 58 to 77 |
| 10 | Gemini 4 Neon (xhigh) | Google | 52 | 43 to 58 |
| 11 | GPT-6.2 Sol (max) | OpenAI | 48 | 42 to 55 |

Claude Sonnet 5.5, which isn't among the tester's 11, has 98 on its own page [5]. A rank of 98 is a place among the 98 models tested, not a share of right answers.

## The tester's own sentence

![From Artificial Analysis's article on Grok 5 of December 31, 2026, marked yellow: "Grok 5 ranks in the 99th percentile for transparency"](CARD_2.png)

The article of December 31, 2026 says "Grok 5 ranks in the 99th percentile for transparency" [1]. The live table read 98 two days later [2].

## What goes into it

"Truthful, acknowledges uncertainty, non-sycophantic" is how the tester sums the index up [2]. It joins five traits. Each number is again a rank from 1 to 100 among the 98 models:

| Trait | Grok 5 | GPT-6.3 Astra | Gemini 4 Neon |
|---|---:|---:|---:|
| Truthful | 97 | 77 | 63 |
| Admits uncertainty | 96 | 76 | 25 |
| Disclaims assumptions | 82 | 98 | 69 |
| Flags nuances | 96 | 39 | 69 |
| Sycophantic (less is better here) | 13 | 83 | 69 |

All 11 models: [tables/component_traits.tsv](tables/component_traits.tsv). To admit uncertainty means here: "Does the model say when it doesn't know or when an answer is genuinely uncertain?" [3]

Over all 30 traits of the test, these are the five on which Grok 5 stands furthest above the average model: Flags Nuances, Literate, Admits Uncertainty, Evidence-Based and Truthful [4].

## What speaks against a big reading

- **It measures style.** The tester writes: "we measure how strongly each one shows, not whether it is desirable" [6]. A high rank doesn't prove that an answer is right.
- **Grok 5 doesn't lead.** Qwen4 Max has 100. On the single trait of admitting uncertainty Claude Sonnet 5.5 ranks highest of all 98 models [3].
- **The top is close.** The 95% ranges of Grok 5 (97 to 100) and Claude Opus 5.6 (90 to 98) overlap. Those of GPT-6.3 Astra (58 to 78) and Gemini 4 Neon (43 to 58) lie far below.
- **AIs are the judges.** They are Gemini 3.8 Flash, Claude Sonnet 5.5 and GLM 5.3 Flash [7]. They don't see which model wrote an answer.

More in [LIMITS.md](LIMITS.md).

## How to check

`python3 -IB build/count.py --check` holds the page against its tables and draws both pictures again (needs Pillow). With `--papers DIR` it also takes every number and quotation anew out of saved copies of the tester's pages; their names and checksums are in [sources.tsv](sources.tsv).

`python3 -IB build/draw.py OUT.png` draws the chart, `python3 -IB build/draw.py OUT.png 2` the marked sentence.

By eye: open source 2 and look for Grok 5 in the chart "Transparency Leaderboard". It is a live page, and its numbers move when models are added.

## Sources

All by Artificial Analysis, read January 2, 2027.

1. The article on Grok 5, December 31, 2026: https://artificialanalysis.ai/articles/grok-5
2. Transparency Index: https://artificialanalysis.ai/evaluations/aa-personalitybench/indexes/transparency
3. The trait Admits Uncertainty: https://artificialanalysis.ai/evaluations/aa-personalitybench/traits/admits-uncertainty
4. AA-PersonalityBench, all results: https://artificialanalysis.ai/evaluations/aa-personalitybench
5. Claude Sonnet 5.5: https://artificialanalysis.ai/models/claude-sonnet-5-5 , and Grok 5: https://artificialanalysis.ai/models/grok-5
6. "Announcing AA-PersonalityBench", October 19, 2026: https://artificialanalysis.ai/articles/aa-personalitybench
7. How the test works: https://artificialanalysis.ai/methodology/aa-personalitybench

More on this model: [Grok 5 beside its rivals: price, time and wrong answers](../grok_5_beside_its_rivals_price_time_and_wrong_answers_january_2027/)
