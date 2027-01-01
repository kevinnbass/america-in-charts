# An AI read 2.6 million cancer papers and flagged one in ten

It read the titles and summaries of 2,647,471 cancer papers published from 1999 to 2024. It flagged 261,245 of them, or 9.87%, as written like papers that had been pulled as the work of "paper mills". The study was printed in [The BMJ on January 29, 2026](https://doi.org/10.1136/bmj-2025-087581). A flag is not proof. In the authors' words: "Flagging is a statistical screen, not an attribution of misconduct."

![Eight bars, the share of cancer papers flagged by country of the first author: China 36%, Iran 20%, Saudi Arabia 16%, Egypt 15%, Pakistan 13%, Malaysia 13%, all countries 10%, United States 2%](CARD.png)

[The card in words](ALT.txt) · [What speaks against it](LIMITS.md)

## By country of the first author

| Country | Flagged | Cancer papers | Share |
|---|---:|---:|---:|
| China | 177,907 | 497,672 | 36% |
| Iran | 6,801 | 33,935 | 20% |
| Saudi Arabia | 1,607 | 10,308 | 16% |
| Egypt | 2,229 | 14,618 | 15% |
| Pakistan | 883 | 6,578 | 13% |
| Malaysia | 870 | 6,615 | 13% |
| United States | 10,511 | not printed | 2% |
| **All papers** | **261,245** | **2,647,471** | **9.87%** |

These are all the countries whose share stands in the text of the study. Its second figure shows 25.

Our own sums from these numbers:
- 68% of the flagged papers have a first author in China.
- Take China's papers out, and 83,338 of 2,149,799 are left: 3.9% flagged.

## Over time

| Papers | When | Share flagged |
|---|---|---:|
| All cancer papers | early 2000s | around 1% |
| All cancer papers | early 2020s | 26,457 of 171,656, or 15.4% |
| Top 10% of journals by impact factor | early 2000s | "low" |
| Top 10% of journals by impact factor | 2022 | 3,383 of 28,991, or 11.7% |

The number of flagged papers peaked in 2022 and fell slightly in 2023 and 2024. The value for every single year is in the authors' own interactive chart, not in the text, so it is not repeated here.

## What a paper mill is

The study quotes this definition: "contract-cheating organisations which provide undeclared services to support research manuscripts and publications." It goes on: "Research paper mills fabricate and submit manuscripts for their customers."

- They earn "tens of millions of dollars annually".
- They sell "to researchers eager to increase their number of publications".
- One Russian mill sold publications to "more than 800 scholars affiliated with more than 300 universities from at least 39 countries".
- One publisher retracted "nearly 11 000 suspected paper mill papers and shut down 19 journals over two years". The study does not say how many of them were on cancer.

## What the AI is

It is BERT, a language model whose basic version is public. The authors built on 2,202 retracted papers that the Retraction Watch database marks as paper-mill work, and on as many papers that they took to be sound. They tested it only on papers that it had not seen in training.

| Test | Mill papers it caught | Sound papers it cleared |
|---|---:|---:|
| Papers kept back from the training list | 239 of 276 (87%) | 263 of 275 (96%) |
| Papers from a list kept by image experts | 2,698 of 3,094 (87%) | 3,073 of 3,100 (99%) |

Three journals of a major publisher already use it on new cancer manuscripts. People make the final decision there.

In October 2026 [a second study](https://doi.org/10.21203/rs.3.rs-11097507/v1), not yet reviewed by other scientists, rebuilt the method and got 93.4% and 91.5% right on its two tests. Reading the whole paper, its pictures and its references as well brought that to 98.2% and 96.4%.

## How many of the flags are right

Nobody knows. The authors do one sum: if 10% of all cancer papers really came from mills, about 70% of the flags would be right and about 30% wrong. 70% of 261,245 is about 180,000. That last step is ours.

The sum moves with what goes into it. From the two tests above and the 9.87% that were flagged, we get about 153,000 right flags with the first test and about 241,000 with the second.

## AI also writes them

The authors warn that AI "could exacerbate the paper mill problem through automated image and text generation, making detection more challenging."

## How to check

```
python3 build/count.py --check
python3 build/draw_card.py build/card.json CARD.png
```

The first needs only Python. It adds every number up again and looks for each quotation in `sources/bmj_2026_passages.txt`. The second draws the card and needs Pillow (`build/requirements.txt`).

Addresses: [sources.tsv](sources.tsv). The passages are from Scancar, Byrne, Causeur and Barnett, The BMJ 2026;392:e087581, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
