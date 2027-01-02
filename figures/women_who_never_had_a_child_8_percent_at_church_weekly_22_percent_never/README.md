# More American women never have a child, and it isn't the ones in church

**In the surveys of 2021 to 2024, 8 percent of American women aged 40 to 59 who go to religious services every week never had a child. Of those who never go it was 22 percent. In the 1980s it was 8 and 9 percent.**

![Share of American women aged 40 to 59 who never had a child, by decade: women who never go to services 8 percent in the 1970s, 9 in the 1980s, 20 in the 1990s and 22 in 2021 to 2024; women who go every week between 8 and 11 percent the whole time](CARD.png)

| Women aged 40 to 59 who never had a child | 1972-78 | 1980-89 | 1990-98 | 2000-08 | 2010-18 | 2021-24 |
|---|---:|---:|---:|---:|---:|---:|
| Go every week | 9% | 8% | 10% | 11% | 10% | 8% |
| Never go | 8% | 9% | 20% | 23% | 18% | 22% |
| Women asked, weekly | 714 | 826 | 743 | 902 | 588 | 323 |
| Women asked, never | 179 | 226 | 307 | 526 | 473 | 528 |

"Every week" means every week or several times a week. Church, synagogue, mosque and temple all count.

## Is it marriage?
Not only. In 2021 to 2024, 69 percent of the women who go every week were married, and 49 percent of those who never go. Among the married women alone, 4 percent of those who go every week had no children (177 women), and 20 percent of those who never go (214 women). In the 1980s it was 5 and 7 percent. See `tables/2_married_women_40_to_59_who_never_had_a_child.tsv`.

## Mothers are nearly level
Among the mothers of 2021 to 2024, those who go every week had 2.62 children, and those who never go 2.59. More on that: [Churchgoing men have the bigger families](../men_at_services_every_week_2_84_children_men_who_never_go_1_65/).

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the card (needs Pillow). `python3 build/read_survey.py gss7224_r3a.dta OUTFILE women_40_to_59` makes the rows in `sources/` again from the official file. Addresses and checksums: `sources.tsv`.

What speaks against a big reading: `LIMITS.md`.
