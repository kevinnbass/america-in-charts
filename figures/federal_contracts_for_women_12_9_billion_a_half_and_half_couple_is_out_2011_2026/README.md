# A wife who owns half doesn't own enough: $12.9 billion in contracts for companies at least 51% owned by women

**From fiscal 2011 to fiscal 2026 the federal government reserved $12.9 billion in contracts, in 2026 dollars ($10.96 billion before inflation), for small companies owned by women. Women must own at least 51 percent. A company that a husband and wife own half and half doesn't qualify.**

![The rule word for word, at least 51 percent marked, and the sum of 12.9 billion dollars](CARD.png)

## The rule
"To qualify as a WOSB, one or more women must unconditionally and directly own at least 51 percent of the concern." (13 CFR 127.201(a), edition of January 1, 2026. WOSB is a women-owned small business; concern means company.)

A woman must also run the company and hold its highest post (13 CFR 127.202). So a company that is 51 percent hers and 49 percent his can qualify if she runs it. One that is 50 and 50 can't, whoever runs it.

## The money, year by year
![Reserved contracts by fiscal year in 2026 dollars, from 31 million in 2011 to 1.26 billion in 2026](CARD_2.png)

| Fiscal year | Reserved | In 2026 dollars | Of these without bidding, 2026 dollars | Share of all contract dollars |
|---|---|---|---|---|
| 2011 | $21.2 million | $31.4 million | $0.0 million | 0.00% |
| 2012 | $71.4 million | $103.7 million | $0.0 million | 0.01% |
| 2013 | $100.2 million | $143.2 million | $0.0 million | 0.02% |
| 2014 | $174.6 million | $245.8 million | $0.0 million | 0.04% |
| 2015 | $285.9 million | $402.0 million | $0.0 million | 0.07% |
| 2016 | $447.8 million | $621.6 million | $62.2 million | 0.10% |
| 2017 | $714.6 million | $971.4 million | $103.7 million | 0.14% |
| 2018 | $633.2 million | $840.3 million | $121.8 million | 0.12% |
| 2019 | $762.2 million | $993.2 million | $115.2 million | 0.13% |
| 2020 | $903.3 million | $1,163.0 million | $132.9 million | 0.14% |
| 2021 | $856.0 million | $1,052.5 million | $101.1 million | 0.14% |
| 2022 | $939.5 million | $1,069.5 million | $119.3 million | 0.14% |
| 2023 | $1,170.8 million | $1,280.3 million | $139.1 million | 0.16% |
| 2024 | $1,340.1 million | $1,423.4 million | $122.2 million | 0.18% |
| 2025 | $1,285.2 million | $1,330.3 million | $119.4 million | 0.16% |
| 2026 | $1,255.6 million | $1,255.6 million | $108.9 million | 0.14% |

"Without bidding" are contracts given to one company directly. Congress allowed them in a law of December 19, 2014. They add up to $1.25 billion in 2026 dollars.

## How many companies are owned half and half
| Owners, 2024 | Companies with employees |
|---|---|
| Women, 51 percent or more | 1,385,999 |
| Men, 51 percent or more | 3,664,107 |
| Women and men, half and half | 660,805 |
| Can't be sorted by sex | 250,479 |
| All | 5,961,390 |

The Census Bureau counts the half-and-half companies as a group of their own. It doesn't say how many of them are married couples, or how many are small enough to bid as a small business.

## Who decided
- **2000:** Congress wrote the program into section 811 of a small business act inside the budget law of that December. The House passed it on December 15, 2000, by 292 to 60: 157 Democrats, 133 Republicans and 2 independents in favor, 9 Democrats and 51 Republicans against. It was approved on December 21, 2000, under President Clinton.
- **2010:** The Small Business Administration, under President Obama, wrote the rule. It took effect on February 4, 2011.
- **2013 and 2014:** Congress took away the limit on the size of these contracts (law of January 2, 2013) and allowed some without bidding (law of December 19, 2014). President Obama signed both.
- **The goal:** the law tells the government to aim for at least 5 percent of contract dollars for small companies owned by women, with or without reserved contracts.

## What the other side says
The rule of 2010 gives the purpose: "to help ensure a level playing field on which Women-Owned Small Businesses can compete for Federal contracting opportunities". It rests on a study of the industries in which women's companies won little federal work. In 2010 one commenter asked for 67 percent instead of 51, having seen "husbands running companies that are 51 percent owned by the wife". The agency answered that the 51 percent "is statutory and cannot be changed in the regulations".

## What speaks against a big reading
- It is a sliver: 0.14 percent of all federal contract dollars in fiscal 2026 and never more than 0.18 percent in a year.
- A couple who own half and half can still bid on every other contract, those for small businesses included.
- The line of 51 percent isn't special to women. The same law uses it for companies owned by veterans.
- More in `LIMITS.md`.

## Sources
- **The money:** USAspending.gov, contracts with the set-aside types WOSB, WOSBSS, EDWOSB and EDWOSBSS: https://www.usaspending.gov/search
- **The price index:** https://www.minneapolisfed.org/about-us/monetary-policy/inflation-calculator/consumer-price-index-1913-
- **The rule:** https://www.govinfo.gov/content/pkg/CFR-2026-title13-vol1/xml/CFR-2026-title13-vol1-sec127-201.xml
- **The law of 2000:** page 2763A-708 of https://www.govinfo.gov/content/pkg/PLAW-106publ554/pdf/PLAW-106publ554.pdf
- **The House vote:** https://clerk.house.gov/evs/2000/roll603.xml
- **The rule of 2010:** https://www.govinfo.gov/content/pkg/FR-2010-10-07/pdf/2010-25179.pdf
- **The companies:** https://www2.census.gov/programs-surveys/abs/data/2024/AB00MYCSA01A.zip

Every address, day and checksum: `sources.tsv`. The passages: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` counts again from `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: on USAspending.gov, choose contracts, the fiscal years and the set-aside types for women-owned small businesses.
