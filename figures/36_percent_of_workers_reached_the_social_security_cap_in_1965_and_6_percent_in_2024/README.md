# Workers reaching the Social Security cap: 36% in 1965, 6% in 2024

In 1965, 36% of the workers in Social Security reached its cap. In 2024, 6% did. When the tax began in 1937, 3% did.

The pay over the cap was 29% of all pay in covered jobs in 1965, 10% in 1983 and 17% in 2024. The two lines ran side by side from 1974 to 1978. Since 1979, pay above the cap has been the larger share.

![Two lines, 1937 to 2024. Workers reaching the cap: 3 percent, 36 percent in 1965, 6 percent in 2024. Pay over the cap: 8 percent, 29 percent in 1965, 17 percent in 2024](CARD.png)

| Year | The cap | Workers reaching it | Pay over it |
|---|---:|---:|---:|
| 1937 | $3,000 | 3.1% | 8.0% |
| 1950 | $3,000 | 28.9% | 20.3% |
| 1965 | $4,800 | 36.1% | 28.7% |
| 1975 | $14,100 | 15.0% | 15.6% |
| 1983 | $35,700 | 6.3% | 10.0% |
| 2000 | $76,200 | 6.2% | 16.8% |
| 2024 | $168,600 | 6.3% | 17.4% |

All 78 years: `tables/1_workers_reaching_the_cap_and_pay_over_it_1937_2024.tsv`. In 1965, 49% of the men and 13% of the women reached the cap: `tables/2_men_and_women_1937_2023.tsv`.

## What the cap does
Employer and worker each pay 6.2% of pay up to the cap, $192,300 in 2027. Workers owe no Social Security tax on pay above it and earn no extra pension on that pay. A worker who earned the cap each year from age 22 through 66 and claims at 67 in 2027 gets $4,188 a month. Earning $10 million a year over those same years buys no more. Pension here means the monthly retirement benefit.

## What it would bring to tax all pay
| | Share of the 75-year shortfall that is closed |
|---|---:|
| Pensions stay capped | 58% |
| Extra pay counts under the current formula | 45% |

These shares are PolicyViz's, for 2026 to 2100, from Social Security's numbers for the 2026 Trustees Report. The Peterson Foundation's page puts the extra money at $3.4 trillion for 2026 to 2035, with the extra pay counting toward pensions. In 2024 the pay over the cap was $2.14 trillion, and 12.4% of it is $265 billion.

With no cap on either side, the pension formula for 2027 gives a base benefit of $127,150 a month for 35 years averaging $10 million a year after wage adjustment: 90% of the first $1,340 of average monthly pay, 32% of the pay from there to $8,077, 15% of all pay above. At $1 million a year it gives $14,650. Both are our sums.

![Monthly pension after a working life at $10 million a year: with both caps $4,188, with neither $127,150](CARD__v2.png)

## What the bill of 2025 does

[S. 770](https://www.govinfo.gov/content/pkg/BILLS-119s770is/html/BILLS-119s770is.htm), the Social Security Expansion Act of February 27, 2025, is by Bernie Sanders, with Elizabeth Warren among the ten cosponsors. Sections 6 and 7 put the tax on pay above $250,000, too. The pay between the cap and $250,000 stays free until the cap itself reaches $250,000. The bill raises pensions by other rules, but no line in it says that the pay above $250,000 counts toward a pension.

## Sources
- Workers and pay, 1937 to 2024: Social Security Administration, Annual Statistical Supplement, 2025, tables 4.B1 and 4.B4: https://www.ssa.gov/policy/docs/statcomps/supplement/2025/4b.pdf
- Workers in 2024: Social Security Administration, Fast Facts & Figures, 2025: https://www.ssa.gov/policy/docs/chartbooks/fast_facts/2025/fast_facts25.html
- The top pension and the laws of 1972 and 1977: Congressional Research Service, IF12360, December 23, 2026: https://www.everycrsreport.com/files/2026-12-23_IF12360_ab60b03d6da196842cec8ff0c43f9dcc114a1811.pdf
- The same shares once more: Congressional Research Service, RL32896, table A-1: https://www.everycrsreport.com/reports/RL32896.html
- The cap and the pension formula for 2027: Federal Register, October 26, 2026: https://www.govinfo.gov/content/pkg/FR-2026-10-26/pdf/2026-21796.pdf
- The 75-year shares: PolicyViz, November 2, 2026: https://policyviz.com/2026/11/02/social-security-75-year-shortfall/
- The $3.4 trillion for 2026 to 2035: Peter G. Peterson Foundation, Social Security Reform: Options to Raise Revenues: https://www.pgpf.org/article/social-security-reform-options-to-raise-revenues/

All addresses with days and checksums: `sources.tsv`.

## How to check
```
python3 build/count.py --check
python3 build/count.py --papers FOLDER --check
sha256sum -c MANIFEST.sha256
```
The first compares the tables with their checksums, works the shares and the two sums out again, sets one federal table against the other, and looks in this file for the title, the first lines, the year table, the shares and dollar amounts from the tables above "Sources" and the numbers under "What speaks against a big reading", and in `ALT.txt` for the title and the shares. The second makes the tables again from the saved papers in FOLDER, under the names in `sources.tsv`. `python3 build/card.py` draws the card (needs Pillow).

## What speaks against a big reading
- The tax reaches a bigger share of pay than in 1965: 83% against 71%.
- The cap began as a line for the few. The 3% of 1937 is lower than the 6% of 2024.
- The share of workers reaching the cap has hardly moved since 1983. It has stayed between 5.4% and 6.9%.
- 1965 is the highest year of both lines. The cap rose from $4,800 to $6,600 the year after, and the share of workers reaching it fell to 24%.
- Pay over the cap was 16.8% of all pay in 2000 and 17.4% in 2024. Most of the rise since 1983 came before 2000.

More: [LIMITS.md](LIMITS.md).
