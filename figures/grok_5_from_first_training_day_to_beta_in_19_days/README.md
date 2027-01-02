# Grok 5 went from its first training day to its beta in 19 days

**Training of Grok 5 began on December 12, 2026. By SpaceX's own account the run took 11 days on 220,000 Nvidia chips. On December 31 the beta was out, 19 days after the start.**

![Two bars: the training run took 11 days, and the beta came out 19 days after training began on December 12, 2026](CARD.png)

| Step | Day | Days after the start | In their words |
|---|---|---:|---|
| Training begins | December 12, 2026 | 0 | "Grok 5 only started training on Dec 12" [1] |
| The run is over, by its length | about December 23, 2026 | 11 | "trained on 220,000 NVIDIA GPUs in 11 days" [2] |
| The beta is out | December 31, 2026 | 19 | "We're launching Grok 5 in beta" [2] |

## What speaks against a big reading

- The 11 days are one training run. Research, data and the new software came before December 12.
- Training goes on. On January 2, 2027 Elon Musk wrote that "continued supplemental training and RL is improving Grok 5 almost every day".
- Both numbers are the company's own.
- The release doesn't say how long other companies needed.

More in [LIMITS.md](LIMITS.md).

## How to check

`python3 build/count.py --check` counts the days again. `python3 build/bigcard.py build/card.json CARD.png` draws the card (needs Pillow).

## Sources

1. Elon Musk on X, December 31, 2026: https://x.com/elonmusk/status/2138774005779755413
2. SpaceX, "Introducing Grok 5", December 31, 2026: https://spacexsi.com/news/grok-5
