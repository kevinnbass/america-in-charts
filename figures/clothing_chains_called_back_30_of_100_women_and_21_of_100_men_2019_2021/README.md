# Clothing chains called back 30 of 100 women and 21 of 100 men

**From October 2019 to April 2021, economists sent more than 83,000 made-up applications to 108 of the largest companies in the United States. Over all of them, men and women were called back equally often. Of 19 industries, one stood out for favoring a sex: clothing stores, and they favored women.**

![Callbacks per 100 applications. At 92 other big companies 25 for women and 25 for men, at five clothing chains 30 for women and 21 for men](CARD.png)

| | Companies | Applications | Men called back per 100 | Women called back per 100 |
|---|---|---|---|---|
| Clothing chains | 5 | 4,303 | **21.0** | **30.0** |
| All other companies in the table | 92 | 74,607 | 24.6 | 24.5 |
| All companies in the table | 97 | 78,910 | 24.4 | 24.8 |

Averages in which every company counts the same, worked out from the table of companies in the appendix of the 2024 study. That table prints two decimals.

## The five chains
| Clothing chain | Applications | Men per 100 | Women per 100 |
|---|---|---|---|
| Gap | 996 | 27 | 33 |
| Foot Locker | 995 | 13 | 16 |
| Victoria's Secret | 931 | 32 | 40 |
| VFC (North Face / Vans) | 791 | 12 | 19 |
| Ascena (Ann Taylor / Loft) | 590 | 21 | 42 |

Women were ahead at all five.

## All 19 industries
| Industry | Companies | Men called back per 100 | Women called back per 100 | Men minus women |
|---|---|---|---|---|
| **Clothing stores** | 5 | 21.0 | 30.0 | -9.0 |
| Communications | 4 | 28.3 | 33.0 | -4.8 |
| Accommodation and real estate | 4 | 11.3 | 13.5 | -2.3 |
| Health and engineering services | 6 | 12.5 | 14.5 | -2.0 |
| Banks and securities | 6 | 14.8 | 16.2 | -1.3 |
| Personal and business services | 5 | 14.8 | 16.0 | -1.2 |
| Food products | 5 | 36.8 | 37.8 | -1.0 |
| Other retail | 6 | 22.2 | 23.2 | -1.0 |
| Electric and gas | 3 | 25.0 | 25.7 | -0.7 |
| Freight and transport | 4 | 19.5 | 19.5 | 0.0 |
| Home furnishing stores | 3 | 19.0 | 19.0 | 0.0 |
| General merchandise | 12 | 32.2 | 31.9 | +0.3 |
| Food stores | 3 | 48.7 | 48.0 | +0.7 |
| Auto dealers, services and parts | 9 | 24.0 | 22.9 | +1.1 |
| Eating and drinking | 4 | 36.3 | 34.5 | +1.8 |
| Building materials | 3 | 30.3 | 28.0 | +2.3 |
| Wholesale trade | 8 | 26.1 | 23.3 | +2.9 |
| Manufacturing | 4 | 14.8 | 11.8 | +3.0 |
| Repair services | 3 | 30.3 | 25.7 | +4.7 |

## What it means in plain words
Chance decided which name stood on which application, so a gap between men and women shows what the name did. "Called back" means that the company tried to reach the applicant by phone, e-mail or text message within 30 days. The jobs were entry-level.

The authors graded the industries with their own statistical method. Eighteen got one grade. Clothing stores alone got the other, "reflecting what appears to be a strong preference for female names".

The main result of the experiment is about race. Applicants with distinctively white names were called back 25.1 times in 100, those with distinctively Black names 23.0 times.

## Single companies went both ways
![Eight companies graded as strongly favoring one sex, four men and four women, with callbacks per 100](CARD_2.png)

| Company | Applications | Men per 100 | Women per 100 | Graded as strongly favoring |
|---|---|---|---|---|
| Builders FirstSource | 581 | 11 | 2 | men |
| LKQ Auto | 587 | 29 | 15 | men |
| JPMorgan Chase | 981 | 8 | 5 | men |
| Honeywell | 556 | 19 | 12 | men |
| VFC (North Face / Vans) | 791 | 12 | 19 | women |
| CBRE | 597 | 2 | 5 | women |
| Nationwide | 455 | 5 | 10 | women |
| Ascena (Ann Taylor / Loft) | 590 | 21 | 42 | women |

The grades are those of the model without industries. The other 89 companies were graded close to even. With industries in the model, three companies lean to men and six to women, and all five clothing chains are among the six.

## What speaks against a big reading
- **The widest gap of a single company ran against women:** Builders FirstSource called back 11 of 100 men and 2 of 100 women.
- **By ratio instead of points, manufacturing has the larger raw average,** and it favors men. It comes from that one company among four. The authors' estimate allows for such noise, and manufacturing got the same grade as the other 17.
- **Most of the five chains aren't certain one by one.** Ascena's gap is large and clear. Those of Gap and Foot Locker are small against their margins of error.
- **A first study of the same data, in 2022, was stricter.** It could reliably label one company as favoring a sex. It was a clothing chain that called men back less. It couldn't name any that favored men.
- **Callbacks aren't jobs,** and the test ended in April 2021. More in `LIMITS.md`.

## What the other side says
Shops for women may want women on the floor. Federal rules on hiring speak of that: among the cases that don't justify choosing by sex is "the refusal to hire an individual because of the preferences of coworkers, the employer, clients or customers", with an exception for authenticity, such as an actor. The authors say that their numbers "should not be construed as making a legal assessment" of any company.

## Sources
- Kline, Rose and Walters, "Systemic Discrimination Among Large U.S. Employers", The Quarterly Journal of Economics, June 11, 2022: https://blueprintcdn.com/wp-content/uploads/2023/05/Systemic-Discrimination-Among-Large-U.S.-Employers_June-2022.pdf
- The same authors, "A Discrimination Report Card", American Economic Review, August 2024: https://ekrose.github.io/files/report_cards.pdf
- Its online appendix, tables F3 and F6: https://www.aeaweb.org/content/file?id=21146
- 29 CFR 1604.2: https://www.law.cornell.edu/cfr/text/29/1604.2

Addresses, days and checksums: `sources.tsv`. The passages used: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand, women at the five chains: (42 + 33 + 16 + 40 + 19) / 5 = 30. Men: (21 + 27 + 13 + 32 + 12) / 5 = 21.
