# Foreign students earned 1 in 9 new PhDs. Now 1 in 3.

**In 1975, 10.8% of new doctorates from American universities went to students on temporary visas. In 2025 it was 32.8%. They earned 15,778 of the 26,063 doctorates a year that were added in between, 3 in 5.**

![Share of new American doctorates earned by students on temporary visas, every year from 1975 to 2025: 1 in 9, then 1 in 3](CARD.png)

| | 1975 | 1990 | 2007 | 2025 | added since 1975 |
|---|---|---|---|---|---|
| All new doctorates | 32,952 | 36,065 | 48,132 | 59,015 | 26,063 |
| U.S. citizens and permanent residents | 28,872 | 26,619 | 29,501 | 36,235 | 7,363 |
| Students on temporary visas | 3,562 | 8,140 | 15,123 | 19,340 | 15,778 |
| Citizenship not known | 518 | 1,306 | 3,508 | 3,440 | 2,922 |
| Temporary visas, share of all | 10.8% | 22.6% | 31.4% | 32.8% | |

- Most of the rise came by 2007. From 2007 to 2025 the share was between 28% and 34%.
- It rose in all 14 fields of the table. Engineering: 27% to 50%. Computer science: 22% in 1978, the first year with a number, to 56%.
- Of those who earned a doctorate on a temporary visa in 2025, 75% said they intend to stay in the United States.
- The largest groups in 2025: China with Hong Kong 6,545, India 2,715.

![Share of new doctorates earned by students on temporary visas in 14 fields, 1975 and 2025](CARD_2.png)

Every year, every field: `tables/`.

## Sources
The Survey of Earned Doctorates counts everybody who earns a research doctorate at an American university. It is run by the National Center for Science and Engineering Statistics at the National Science Foundation.
- Table 1-6 of the editions for 2021 to 2025. Each has every fifth year; the five together have every year since 1975.
- The report "Doctorate Recipients from U.S. Universities: 2025", December 1, 2026, figures 1 and 2. It carries corrected numbers for 2005 to 2025, and those are used here.
- Tables 2-8 and 7-8 of the 2025 edition, September 25, 2026.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). `build/read_sources.py FOLDER` makes the files in `sources/` again from the official ones.

What speaks against a big reading: `LIMITS.md`.
