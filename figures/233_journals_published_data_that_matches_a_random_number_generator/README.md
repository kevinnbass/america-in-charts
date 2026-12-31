# 233 journals published data that matches a random number generator

![One bar for each journal, flagged papers: Nature Communications 196; PLOS One 73; Scientific Reports 39; Sensors 37; PeerJ 30; Communications Biology 21; Nature 20; Frontiers in Psychology 19; Frontiers in Medicine 14; Frontiers in Public Health 10. In orange, 223 other journals with 1 to 8 papers each, together 380.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [Every journal](tables/journals.tsv) · [Every paper, with its link](tables/the_844_papers.tsv)

**839 papers in 233 journals carry numbers that match the output of a common random number generator.** Two groups that screen science papers with the help of AI, Blacklight and the Metascience Observatory, each published a list in December 2026. This page joins the two lists, so that a paper on both counts once.

A match is a flag, not proof. Blacklight: "We don't know how these numbers came to be in each paper, and we make no claims about intent. Some may be placeholders that were never replaced, or simulations whose description was left out."

## The flagged papers by journal

| Journal | Papers | On Blacklight's list | On the Observatory's list |
| --- | ---: | ---: | ---: |
| Nature Communications | 196 | 168 | 97 |
| PLOS One | 73 | 47 | 49 |
| Scientific Reports | 39 | 12 | 32 |
| Sensors | 37 | 2 | 37 |
| PeerJ | 30 | 19 | 23 |
| Communications Biology | 21 | 14 | 9 |
| Nature | 20 | 20 | 3 |
| Frontiers in Psychology | 19 | 10 | 13 |
| Frontiers in Medicine | 14 | 10 | 9 |
| Frontiers in Public Health | 10 | 9 | 8 |
| 223 other journals, 1 to 8 papers each | 380 | 189 | 279 |
| **All 233** | **839** | **500** | **559** |

A paper on both lists stands in both of the right-hand columns, but only once under "Papers". Ten journals have 459 of the 839 papers. The rest is a long tail: 154 of the 233 journals have one flagged paper each.

## How two lists became one count

- Blacklight's list has 500 papers in 136 journals. The Observatory's has 564 papers under 188 names: 186 journals and two preprint servers.
- 220 papers are on both, as the Observatory also says. 500 + 564 − 220 = 844.
- Five of the 844, all from the Observatory's list, are on preprint servers, four on bioRxiv and one on Research Square. A preprint server isn't a journal, so they are left out: 839 papers.
- The same journal under two spellings, such as "Cell Reports" and "Cell reports", counts once: 233 journals.
- The Observatory lists four more papers apart, as "very minor issues", and leaves them out of its 564. This page doesn't take them from its list either. Two of the four are also on Blacklight's list and count from there.

## What a match is

A computer's random number generator isn't truly random. Started from the same number, the seed, it puts out the same sequence every time. So a program can check whether the numbers in a paper are such a sequence. Blacklight looked through the source data of over a million papers, the Observatory through about 9.4 million open-access articles.

The Observatory's program finds the matches, and "Matches found by our detector undergo further AI screening to screen out acceptable uses of RNGs, such as plot jitter, Monte Carlo simulation, and creating test or illustrative datasets." RNG stands for random number generator. Blacklight calls its tools "AI-powered" and says that it set aside matches that were legitimate, such as simulations described in the paper.

## What speaks against a big reading

1. **It is no ranking of bad journals.** Blacklight: "The journals that appear most often in our list, such as Nature Communications, are the ones that require authors to publish the source data behind figures in a format that's amenable to bulk access." Where the data are open, a match can be seen.
2. **Most of the Observatory's matches were judged by AI only.** Its list marks 47 of the 564 as reviewed by a person. It puts the accuracy of its AI screening at over 97%, "but mistakes are possible".
3. **In 51 papers the match is in a data file that seems not to have been used** for the paper's main statistics, the Observatory says. Without the ones that stand on its list alone, it is still 227 journals.
4. **Eight papers carry a note by Blacklight.** In two of them it takes back part of its first statement and "regrets the error". Both are still on its list, so both are counted.

[All the limits](LIMITS.md).

## Sources

- Blacklight, ["Hundreds of papers report randomly generated numbers as data"](https://blacklight.science/posts/papers-report-rng-data/), December 10, 2026, last change December 18, 2026. Saved December 31, 2026.
- The Metascience Observatory, [its list of papers](https://metascienceobservatory.org/scaling-forensic-metascience/findings/projects/europepmc-rng). Saved December 31, 2026.
- The Metascience Observatory, [how it screens, and its totals](https://metascienceobservatory.org/scaling-forensic-metascience/findings). Saved December 31, 2026.

[Addresses and file hashes](sources.tsv). Another page here looks at [Blacklight's list alone and the journals with Nature in their name](https://github.com/kevinnbass/america-in-charts/tree/main/figures/nature_journals_ran_207_papers_with_numbers_matching_a_random_number_generator); its numbers are smaller because it counts one list.

## How to check it

```sh
python3 -IB build/count.py
python3 -IB build/draw.py OUT.png
sha256sum -c MANIFEST.sha256
```

It needs Python 3.11 or later and [Pillow](build/requirements.txt). The first line counts the list of papers again, holds the tables and this page against it and draws the card again; success ends with `count: PASS`. To hold the list against the two groups themselves, save the three pages above as `blacklight.html`, `mso_list.html` and `mso_findings.html` in one folder and add `--papers FOLDER`. If a page has changed since December 31, 2026, that step stops and says so.
