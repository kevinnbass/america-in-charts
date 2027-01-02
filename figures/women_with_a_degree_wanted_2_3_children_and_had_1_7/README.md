# Women with a college degree wanted 2.3 children and had 1.7

**American women aged 45 and older with a bachelor's degree say that they would have liked 2.3 children on average, and they had 1.7. Women without one wanted 2.5 and had 2.3.**

![American women aged 45 and older: with a college degree they would have liked 2.3 children and had 1.7, without one they would have liked 2.5 and had 2.3](CARD.png)

| Women aged 45 and older | Bachelor's degree or more | No bachelor's degree |
|---|---:|---:|
| Gave a number | 159 | 183 |
| Would have liked, on average | 2.31 | 2.47 |
| Had, on average | 1.72 | 2.31 |
| Short by | 0.59 (margin 0.25) | 0.17 (margin 0.24) |
| Had fewer than they wanted | 44% | 35% |
| Had as many | 49% | 52% |
| Had more | 8% | 13% |

The two gaps differ by 0.42 children, with a margin of 0.34.

## The question
In 2024 the General Social Survey asked people how many children they had ever had. In 2025 it asked a part of them again, among other things how many children they themselves would like to have, or would have liked to have. Answers of seven or more count as seven. Women who answered "as many as I want" are left out of both averages.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the card (needs Pillow). `python3 build/read_survey.py gss7224_r3a.dta OUTFILE wanted` makes the rows in `sources/` again from the official file. Addresses and checksums: `sources.tsv`.

What speaks against a big reading: `LIMITS.md`.
