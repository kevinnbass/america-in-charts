# Half of young men saw a friend on an average day. Now it's 3 in 10

**In 2003 to 2005, 49% of American men aged 15 to 24 spent time with a friend on an average day. In 2023 to 2025 it was 29%. About 15.6 million of them a day saw none outside of work.**

![Share of men aged 15 to 24 who spent time with a friend on an average day, 2003 to 2025: 49 percent at the start, 29 percent at the end](CARD.png)

| Ages 15 to 24 | 2003 to 2005 | 2017 to 2019 | 2023 to 2025 |
|---|---|---|---|
| Men who saw a friend that day | 49% | 40% | 29% |
| Men not in school | 42% | 27% | 18% |
| Women | 44% | 36% | 23% |
| Men: minutes a day at home with nobody in the room | 161 | 215 | 269 |
| Men: minutes a day of games | 36 | 67 | 84 |

![Hours a day men aged 15 to 24 spend at home with nobody in the room, 2003 to 2025](CARD_2.png)

Every single year is in `tables/1_every_year.tsv`, three years together in `tables/2_three_years_together.tsv`, the groups in `tables/3_then_and_now.tsv`.

## Source
U.S. Bureau of Labor Statistics, American Time Use Survey, 2003-2025 Multi-Year Microdata Files. People are asked about one day, activity by activity, and who was with them. The diaries were read from a public copy of the Bureau's files (American Minute, github.com/sagarvarma1/american_data_time_survey), which carries all 258,954 diaries.

**Is the copy right?** Time alone at ages 15 to 24, counted from it, equals a separately published count of the Bureau's own variable in all 23 years, to a hundredth of a minute (`sources/time_alone_both_sexes_published.tsv`). For men and women under 35 it also equals the numbers printed in the notebook behind a New York Times article in the four years compared (2004, 2010, 2019, 2024).

Addresses, days and checksums: `sources.tsv`.

## How it's counted
"Saw a friend" means at least one activity of the day with a friend, neighbor or acquaintance present. Paid work is left out. Three years are taken together, because one year has few young men (229 in 2025).

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables, `python3 build/draw.py` draws the cards (needs Pillow). `python3 build/extract.py DATA_JS DIARY_FILE --check` builds the source table again from the two files of the public copy.

What speaks against a big reading: `LIMITS.md`.
