# People spend almost 18,000 years on X in one day

**X finished 2026 with a record of 563 billion seconds of active use in a day, Elon Musk wrote on January 1, 2027. That is 17,840 years of people's time.**

![Seconds of active use on X in a day: 363 billion in 2025, 563 billion in 2026](CARD.png)

| What | Number | Where it comes from |
|---|---:|---|
| Active seconds of all users in a day, 2026 | 563 billion | Elon Musk, January 1, 2027 |
| The growth since 2025 | 55% | the same post |
| Active seconds in a day, 2025 | 363 billion | worked out: 563 / 1.55 |
| The same in hours a day, 2026 | 156 million | worked out |
| The same in years a day, 2026 | 17,840 | worked out: 563 billion / 86,400 / 365.25 |

The post: "𝕏 finished 2026 with a record 563B daily user active seconds, up 55% from 2025!"

## What speaks against a big reading

- The number is the company's own.
- It's a record, so an ordinary day can have less.
- The post doesn't say how X counts an active second.

More in [LIMITS.md](LIMITS.md).

## How to check

`python3 build/count.py --check` works out the numbers again. `python3 build/bigcard.py build/card.json CARD.png` draws the card (needs Pillow).

## Source

Elon Musk on X, January 1, 2027: https://x.com/elonmusk/status/2139087627894603983
