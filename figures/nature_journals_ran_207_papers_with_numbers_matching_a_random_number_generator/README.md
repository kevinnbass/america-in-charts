# Nature journals ran 207 papers with numbers matching a random number generator

![Bars: papers on Blacklight's list of 500, by journal. Orange: Nature Communications 168, Nature 20, 12 other Nature journals 19. Gray: PLOS One 47, PeerJ 19, Communications Biology 14, Scientific Reports 12, Frontiers in Medicine 10, Frontiers in Psychology 10, Frontiers in Public Health 9, and 115 other journals together 172.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](CARD_390.png) · [1000 px](CARD_1000.png)

**207 of the 500 papers on Blacklight's list, 41%, ran in Nature or a journal with Nature in its name.** Blacklight screens science papers for errors. It scanned the source data of over a million papers for the number sequences that common random number generators put out, and lists 500 published papers in which such numbers are "presented as measured data". The list names 136 journals.

A match is not proof of intent. Blacklight: "We don't know how these numbers came to be in each paper, and we make no claims about intent. Some may be placeholders that were never replaced, or simulations whose description was left out."

## The 500 papers by journal

| Journal | Papers |
| --- | ---: |
| Nature Communications | 168 |
| Nature | 20 |
| 12 other journals with Nature in their name | 19 |
| PLOS One | 47 |
| PeerJ | 19 |
| Communications Biology | 14 |
| Scientific Reports | 12 |
| Frontiers in Medicine | 10 |
| Frontiers in Psychology | 10 |
| Frontiers in Public Health | 9 |
| 115 other journals, 7 papers or fewer each | 172 |
| **All** | **500** |

"Nature journals" are here the 14 journals with the word Nature in their name. The 12 smaller ones: Nature Methods 4, Nature Chemistry 3, Nature Aging 2, Nature Plants 2, and one paper each in eight more (Nature Cancer 1, Nature Catalysis 1, Nature Chemical Biology 1, Nature Computational Science 1, Nature Materials 1, Nature Neuroscience 1, Nature Structural & Molecular Biology 1, Nature Water 1).

Most of the papers are new: 220 of the 500 are from 2026 and 140 from 2025. The oldest are from 2014.

Tables: [every journal](tables/papers_by_journal.tsv) · [every paper, with its link](tables/the_500_papers.tsv) · [the 8 papers with a note by Blacklight](tables/the_8_notes.tsv)

## What a match is

A random number generator in a computer isn't truly random. Started from the same number, the seed, it always puts out the same sequence. So a program can check whether the numbers in a paper's data file are such a sequence. Blacklight's example is a panel of 78 angles in a Nature paper of 2021: the standard generator of the program MATLAB gives all 78, to four decimal places.

## The Alzheimer's study

The card names one study: "Predicting categorical and continuous Alzheimer's disease outcomes from a single MRI scan" ([Nature Aging, 2026](https://doi.org/10.1038/s43587-026-01121-2)). Blacklight's entry is about its Figure 4a, which shows how much each of seven features, such as age, matters to two prediction models over 25 runs each. A common generator "reproduces all 350 importance values". These are scores of the models. They are not measurements of patients.

## What speaks against a big reading

1. **It is no ranking of peer review.** Blacklight: "The journals that appear most often in our list, such as Nature Communications, are the ones that require authors to publish the source data behind figures in a format that's amenable to bulk access." Where the data are open, a match can be seen.
2. **It is a count, not a rate.** It doesn't say how many papers each journal published.
3. **Eight of the 500 carry a note,** five of them in Nature journals. In two, one in Nature Communications and one in Scientific Reports, Blacklight takes back its first statement and "regrets the error". Both are still on its list, so both are in the bars.

[All the limits](LIMITS.md).

## Sources

- Blacklight, ["Hundreds of papers report randomly generated numbers as data"](https://blacklight.science/posts/papers-report-rng-data/), December 10, 2026, last change December 18, 2026. Saved December 31, 2026.
- Blacklight, [the list as a CSV file](https://blacklight.science/posts/papers-report-rng-data/data/seeded_in_paper.csv), with a summary of each match. Saved December 31, 2026.

[Addresses and file hashes](sources.tsv).

## How to check it

```sh
python3 -IB build/count.py
python3 -IB build/draw.py OUT.png
sha256sum -c MANIFEST.sha256
```

It needs Python 3.11 or later and [Pillow](build/requirements.txt). The first line counts the table of 500 papers again, holds this page against it and draws the card again; success ends with `count: PASS`. To hold the tables against Blacklight itself, save its page as `papers-report-rng-data.html` and its CSV as `seeded_in_paper.csv` in one folder and add `--papers FOLDER`. If Blacklight has changed its list since December 31, 2026, that step stops and says so.
