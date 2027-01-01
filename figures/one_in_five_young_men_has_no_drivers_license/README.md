# 1 in 15 young men had no driver's license. Now it's 1 in 5.

**In 1980, 6.6% of American men aged 20 to 24 had no driver's license. In 2024 it was 21.9%. From 1963 to 1983 the share was never above 8.7%.**

![Share of men aged 20 to 24 without a driver's license, 1963 to 2024: 7% in 1980, 22% in 2024](CARD.png)

| Without a license at 20 to 24 | 1980 | 2024 |
|---|---|---|
| Men | 6.6% | 21.9% |
| Women | 15.4% | 24.1% |
| Men, number | 704,000 | more than 2 million |

With two other official population counts the 2024 share of men is 19.4% or 18.9% (`tables/4_...tsv`). On all three it rounds to 1 in 5.

## Asked at home, they say the same
The national travel survey asks households who drives. Among men aged 20 to 24, 7% weren't drivers in 1983 and 21% weren't in 2025.

![Share of men aged 20 to 24 who are not drivers, eight travel surveys from 1983 to 2025](CARD_2.png)

## Three explanations
- **Harder licenses for teenagers.** Florida was the first state, in 1996. In most states the rules apply only under 18. By 1995 the share had gone from 6.6% to 14.0%.
- **Immigration.** Among young men born in America, 9.4% didn't drive in 2001, 13.6% in 2009 and 16.0% in 2017 (`tables/3_...tsv`).
- **City life.** Among rural young men, 6.2% didn't drive in 2001, 10.7% in 2009 and 13.5% in 2017.

## Sources
- Licenses: Federal Highway Administration, tables DL-220 (1963 to 2024) and DL-22 (by state, 1994 to 2024), on the department's open data site.
- Men and women by single year of age: U.S. Census Bureau, one series for each decade.
- Who drives: National Household Travel Survey and its forerunner, public person files of 1983, 1990, 1995, 2001, 2009, 2017, 2022 and 2025, our count.
- License rules for teenagers: Insurance Institute for Highway Safety.
- Why young people waited: AAA Foundation for Traffic Safety, 2013.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). `build/read_sources.py FOLDER` makes `sources/` again from the official files.

By hand for 1980: 9,998 thousand licensed men of 20 to 24, 10,702 thousand men that age. 1 - 9,998 / 10,702 = 6.6%.

What speaks against a big reading: `LIMITS.md`.
