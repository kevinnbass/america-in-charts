# Boys who read for fun almost every day: 30% in 1984, 11% now

**In 1984, 30% of American 13-year-old boys read for fun almost every day. In 2025 it was 11%. Boys who never or hardly ever read for fun went from 11% to 35%.**

![Boys aged 13 who read for fun almost every day fell from 30% in 1984 to 11% in 2025, and those who never or hardly ever do rose from 11% to 35%](CARD.png)

| 13-year-olds | Boys 1984 | Boys 2012 | Boys 2025 | Girls 1984 | Girls 2012 | Girls 2025 |
|---|---|---|---|---|---|---|
| Read for fun almost every day | 30% | 22% | 11% | 41% | 32% | 17% |
| Never or hardly ever | 11% | 27% | 35% | 6% | 16% | 23% |
| No homework assigned the day before | 24% | 23% | 42% | 21% | 20% | 38% |
| Average reading score (0 to 500) | 253 | 259 | 253 | 262 | 267 | 259 |

All 13 tests, all five answers and the standard errors: `tables/`. Ages 9 and 17 are there too.

![100 boys in 1984 and in 2025: 30 and then 11 read almost every day, 11 and then 35 never or hardly ever](CARD_2.png)

## Sources
- U.S. Department of Education, National Assessment of Educational Progress (NAEP), Long-Term Trend, reading, age 13, 1984 to 2025, through the department's public data service. The question: "How often do you read for fun on your own time?" The 2025 results came out on June 10, 2026.
- Printed check: Digest of Education Statistics 2023, table 221.30.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` makes the tables again from `sources/`, compares them and tests every number used. It fails when one has changed. `python3 build/draw.py` draws the two cards (needs Pillow).

By hand: open the first address in `sources.tsv` and read "Almost every day+Male" for 1984 and 2025.

## What speaks against a big reading
Girls read less too. Boys' average reading score is the same as in 1984. The test booklet was revised in 2004. See `LIMITS.md`.
