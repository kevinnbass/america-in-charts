# Iran is ruled by clerics and has a lower birth rate than Sweden

**Iran's own government puts the country at 1.34 children per woman for the year to March 2026, after 1.54 two years before. Sweden was at 1.42 in 2025. The ultra-Orthodox Jews in Israel are at about six.**

![Children per woman: Iran 1.34, Sweden 1.42, secular Jews in Israel 1.85, ultra-Orthodox Jews in Israel 6.0; below, Iranians who agree that religion must be separated from the state: 31 percent in 2015, 73 percent in 2023](CARD.png)

| Children per woman | Period | |
|---|---|---:|
| Iran | year to March 19, 2024 | 1.54 |
| Iran | year to March 20, 2025 | 1.44 |
| Iran | year to March 20, 2026 | **1.34** |
| Sweden | 2025 | 1.42 |
| Israel, secular Jewish women | 2022 to 2024 | 1.85 |
| Israel, ultra-Orthodox women, administrative records | 2022 to 2024 | 6.04 |
| Israel, ultra-Orthodox women, survey | 2022 to 2024 | 6.75 |

In 2021, Iran passed the law "Youthful Population and Protection of the Family", which is meant to bring more marriages and births ([review of 2023](https://doi.org/10.1080/26410397.2023.2257075)).

## Religion and the state
In the survey of Iran's Ministry of Culture and Islamic Guidance, 30.7 percent agreed in 2015 that religion must be separated from the state. In the fourth survey, done in the autumn of 2023 ([NIAC, after BBC Persian](https://niacouncil.org/02-23-2024/)), it was 72.9 percent, of 15,878 people asked face to face. The ministry kept that chapter back, and it came out through BBC Persian in February 2024.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the card (needs Pillow). Addresses and checksums: `sources.tsv`.

What speaks against a big reading: `LIMITS.md`.
