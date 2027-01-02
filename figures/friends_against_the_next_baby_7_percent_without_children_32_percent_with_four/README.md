# The more children, the more friends say stop: 7 percent without children, 32 percent with four

**In an online survey of 9,915 people in America and abroad in 2026, 7 percent of those without children said that their friends would tell them not to have more babies if they had one. Of parents with four it was 32 percent.**

![Share who say that their friends would tell them not to have more babies, by number of children: none 7 percent, one 8, two 17, three 21, four 32, five 19, six or more 25](CARD.png)

| Children they have | "My friends would tell me not to have more babies" | "I would be worried that society will discriminate against me or my family for having too many children" |
|---|---:|---:|
| None | 7% | 6% |
| One | 8% | 8% |
| Two | 17% | 9% |
| Three | 21% | 11% |
| Four | 32% | 11% |
| Five | 19% | 11% |
| Six or more | 25% | 15% |

The question was what would happen if they had a baby, or another one. So parents with four were asked about number five. The researchers write: "Overall, we find that as people have more children, society's reaction gets less positive."

## Who was asked
4,721 of the 9,915 people live in America. The others live in China, Taiwan, Singapore, Hong Kong, Macau, Japan, South Korea, the United Kingdom, Ireland, Israel, Egypt and a few other places. They were 18 to 50 years old and were asked from May to August 2026.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the card (needs Pillow). Addresses and checksums: `sources.tsv`.

What speaks against a big reading: `LIMITS.md`.
