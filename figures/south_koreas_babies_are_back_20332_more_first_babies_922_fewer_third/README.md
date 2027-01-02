# South Korea's babies are coming back, and the big families aren't

**From 2023 to 2025, births in South Korea rose from 230,028 to 254,341 a year. First babies rose by 20,332, second babies by 4,838. Third babies and later ones fell by 922.**

![South Korea, 2025 against 2023: first babies up 20,332, second babies up 4,838, third and later babies down 922; below, third and later babies every year since 1981, from 221,000, one baby in four, to 16,000, one in 16](CARD.png)

| South Korea, births a year | 1981 | 2023 | 2024 | 2025 | 2023 to 2025 |
|---|---:|---:|---:|---:|---:|
| All | 867,409 | 230,028 | 238,317 | 254,341 | +24,313 |
| First babies | 356,062 | 138,352 | 146,117 | 158,684 | +20,332 |
| Second babies | 290,506 | 74,361 | 75,869 | 79,199 | +4,838 |
| Third babies and later ones | 220,831 | 17,252 | 16,244 | 16,330 | -922 |
| Order not known | 10 | 63 | 87 | 128 | +65 |
| Children per woman | 2.57 | 0.72 | 0.75 | 0.80 | |

84 percent of the gain are first babies. In 1981, 25.5 percent of all babies were at least the third child of their mother, in 2025 it was 6.4 percent. Every year: `tables/1_births_by_order_1981_2025.tsv`.

## 2026
From January to October 2026, 243,312 babies were born, 14 percent more than in the same months of 2025 (213,587). These numbers are provisional, and the order of birth isn't in them.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the card (needs Pillow). Addresses and checksums: `sources.tsv`.

What speaks against a big reading: `LIMITS.md`.
