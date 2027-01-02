# Other AIs asked for weeks. Grok 5 did the job in one night

**The programmer Matt Van Horn was having AI agents rewrite a program of 200,000 lines. By Van Horn's account the other agents had worked for four days and asked for one to two weeks more. Grok 5 finished it overnight.**

![Two bars: the other AI agents four days and at least seven more, Grok 5 one night](CARD.png)

| Who | Time for the job |
|---|---:|
| Other AI agents | 4 days done, 7 to 14 more asked: 11 to 18 days |
| Grok 5 | 1 night |

The whole post: "Okay, Grok 5 might be as goat as the hype. I'd been rewriting a 200,000 line Rust project into Blood and my other agents had been working for four days and said it was going to take 1 to 2 weeks to finish. And I asked Grok to do it overnight, and it succeeded. Omg." [1]

## What speaks against a big reading

- It is one user's account, and no test. The post shows no code.
- The other agents aren't named.
- "1 to 2 weeks" was an estimate by the agents, not a measured time.
- Grok 5 may have built on the four days of work that were there already. The post doesn't say.

More in [LIMITS.md](LIMITS.md).

## How to check

`python3 build/count.py --check` adds the days again. `python3 build/bigcard.py build/card.json CARD.png` draws the card (needs Pillow).

## Source

1. Matt Van Horn on X, January 1, 2027: https://x.com/mvanhorn/status/2138985602351792269
