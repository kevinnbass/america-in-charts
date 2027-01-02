# The Times found a sign of progress in falling birthrates. Two of its team's funders paid Planned Parenthood groups $49.6 million.

**On February 4, 2026, Headway, a team at The New York Times, ran the headline "Birthrates Are Down. That Can Be a Sign of Progress." Headway is funded through grants from the Ford Foundation, the William and Flora Hewlett Foundation and the Stavros Niarchos Foundation. By their own tax returns, Ford and Hewlett paid Planned Parenthood groups $49,566,910 from 2016 to 2025.**

The story names its funders at its foot. It doesn't say what else they pay for, and it doesn't mention Planned Parenthood.

![The headline of February 4, 2026, who funds the team, and what the Ford and Hewlett foundations paid Planned Parenthood groups each year from 2016 to 2025: $49.6 million](CARD.png)

## What the headline and the story say
- **"Can be" means: not always.** The story's case is that people have fewer babies as incomes and education rise, so birthrates run against most of the ways we measure progress. It gives the worry about too few babies its place and names the other side.
- **The funders' sentence at the foot:** "Funders have no control over the selection, focus of stories or the editing process and do not review stories before publication."

## What the two foundations paid Planned Parenthood groups
| Year | Hewlett | Ford | Both |
|---|---:|---:|---:|
| 2016 | $9,163,650 | $1,463,575 | $10,627,225 |
| 2017 | $5,795,400 | $1,611,030 | $7,406,430 |
| 2018 | $3,729,210 | $1,411,030 | $5,140,240 |
| 2019 | $3,594,000 | $1,782,455 | $5,376,455 |
| 2020 | $2,818,300 | $6,259,800 | $9,078,100 |
| 2021 | $1,803,000 | $1,260,650 | $3,063,650 |
| 2022 | $1,900,440 | $501,350 | $2,401,790 |
| 2023 | $3,060,400 | $410,600 | $3,471,000 |
| 2024 | $800,800 | $375,600 | $1,176,400 |
| 2025 | $1,525,000 | $300,620 | $1,825,620 |
| **All ten** | **$34,190,200** | **$15,376,710** | **$49,566,910** |

Dollars as paid. In prices of 2024 it is about $60.1 million (2025 left as paid). 123 payments in 20 returns, each one in `tables/2_the_123_payments.tsv` with its purpose and IRS file.

**What the money was for, as printed.** Most of it is general support. Three payments name abortion: $1,250,000 (Hewlett, 2023) and $1,500,000 (Hewlett, 2025) for the work of the international federation's Africa office in French-speaking West Africa, and $400,000 (Ford, 2019) for a "Future of Abortion Access and Equity Project". Other purposes are a study of contraceptive failure, health care education and help for young people in Santa Clara County.

**Matching gifts.** 44 of the 123 payments, together $191,410, are matching gifts: the foundation adds to what its own staff or board members give.

## What they paid The Times for Headway
| Foundation | Years paid | Sum | Purpose as printed |
|---|---|---:|---|
| Ford | 2020, 2021, 2022, 2024, 2025 | $2,500,000 | "For the Headway journalism initiative to address ways to build equitable places and the obstacles to progress" (2020) |
| Hewlett | 2020, 2021, 2023 | $1,000,000 | "FOR THE HEADWAY INITIATIVE" |

Nothing in these purposes is about births.

## Births
![Births in America: 4,305,000 in the year to June 2007, 3,582,967 in the year to June 2026, about 720,000 fewer](CARD_2.png)

| | 2007 | Newest |
|---|---:|---:|
| Births in the year to June 30 | 4,305,000 | 3,582,967 (2026) |
| Births per woman | 2.12 | about 1.6 (2024) |

A rate of 2.11 replaces the parents (Statistical Abstract 2012, table 83). The headline of February 2026 falls into the year to June 2026.

## What the other side says
- **The Times names its funders and says that they have no control over stories.**
- **Fewer births go along with more schooling and higher incomes.** That is the story's case.
- **Planned Parenthood isn't only about abortion.** Its American federation lists four programs in its tax return: reproductive health care through the affiliates' health centers, advocacy, research and education.

## What speaks against a big reading
- **No influence is shown.** Nothing here shows that a funder asked for the story, saw it beforehand or shaped it.
- **More than half of the money came before Headway.** $28,550,350 of the $49.6 million was paid from 2016 to 2019; the first Headway grants stand in the returns for 2020. From 2021 on it was below $3.5 million a year.
- **It is a small part of what the two give.** In 2016 alone they paid about $860 million in grants.
- **A good part went to the international federation.** $15.9 million of the $49.6 million was paid to the International Planned Parenthood Federation and its offices.
- **The third funder,** the Stavros Niarchos Foundation, isn't in the sum.

More in `LIMITS.md`.

## Sources
1. The New York Times, Headway, "Birthrates Are Down. That Can Be a Sign of Progress.", newsletter, February 4, 2026: https://www.nytimes.com/2026/02/04/headway/birthrates-progress-newsletter.html
2. Ford Foundation and William and Flora Hewlett Foundation, Form 990-PF, 2016 to 2025, ten returns each. All 20 addresses: `sources.tsv`
3. Planned Parenthood Federation of America, Form 990 for the year to June 2024
4. U.S. Census Bureau, population estimates, Vintage 2026, December 17, 2026, and Statistical Abstract 2012, tables 4 and 83
5. World Bank, births per woman and consumer price index, United States

## How to check
`python3 build/count.py --check` counts everything again from `sources/` and stops on one changed digit. With `--returns FOLDER` it reads the 20 tax returns that you saved from the addresses in `sources.tsv` and compares every payment. `python3 build/draw.py` draws the cards (needs Pillow). Checksums: `sha256sum -c MANIFEST.sha256`.
