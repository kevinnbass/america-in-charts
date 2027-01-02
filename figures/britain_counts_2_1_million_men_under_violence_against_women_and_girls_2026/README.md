# Britain counted 2.1 million men under "violence against women and girls" in the year to March 2026

**The British government promised in December 2025 to halve "violence against women and girls" within ten years. The count it measures that promise by held an estimated 2.1 million men and 3.2 million women in the year to March 2026, in England and Wales. Calls for a separate strategy for men and boys were turned down: the Home Office wrote that "this could lead to duplication and poor coordination across multiple strategies, weakening the overall response for men and boys".**

![Britain files battered husbands under violence against women: 2.1 million men were counted in a single year, with the Home Office's answer of December 2025 on a separate strategy](CARD.png)

| Year to March | Men | Women | All, aged 16 and over |
|---|---|---|---|
| 2026 | 8.9%, about 2.1 million | 12.8%, about 3.2 million | 10.9%, about 5.3 million |
| 2025 (older questions) | 8.4%, about 2 million | 12.8% | 10.6%, about 5.1 million |
| 2024 (older questions) | | | 11.3%, about 5.4 million |

Each row is the share and number of people who had at least one of three things in the last year: domestic abuse, sexual victimization (until 2025: sexual assault) or stalking. The questions on sexual victimization are new in 2026, and the statistics office says that its new numbers can't be compared with the older ones. The rows are no trend.

## What it means
![Women 3.2 million, men 2.1 million in the count behind the promise, year to March 2026](CARD_2.png)

The strategy is called "Freedom from violence and abuse: a cross-government strategy to build a safer society for women and girls". On page 69 it says how the promise is measured: by the share of people aged 16 and over, men and women together, who had any of the three. Page 70 puts that number under the heading "Prevalence of VAWG among people aged 16 and over". VAWG is the government's short form for violence against women and girls.

So about 4 in 10 of the victims in the count are men: 2.1 of 5.3 million, or 38% to 41% with the rounding (worked out here). If fewer men are abused, the number falls, too.

## What the papers say
| Date | Government | Words |
|---|---|---|
| May 5, 2022 | Conservative | "while we use the term 'violence against women and girls' in both documents, this refers to all victims of any of these offences" |
| December 18, 2025 | Labour | "The Government reflected on calls for a separate Strategy for men and boys and concluded that this could lead to duplication and poor coordination across multiple strategies, weakening the overall response for men and boys." |
| December 18, 2025 | Labour | "in recognising the disproportionate impact these crimes have on women and girls, men and boys can, and have been, overlooked" |
| October 20, 2026 | Labour | "This Government's aim is to get the foundations right for all victims, including men and boys." |

Every passage with its page and address: `tables/2_what_the_papers_say.tsv`.

## What the other side says
- **Women are victims more often**, and of sexual assault far more often: 3.0% of women and 0.7% of men in the strategy's own numbers.
- **The men aren't left out of the plan.** The strategy says that it covers all victims, and a separate note of 27 numbered pages sets out what is planned for men and boys.
- **There is money for men.** The Home Office put over £400,000 into the Men's Advice Line, a helpline for male victims of domestic abuse, by its answer of November 26, 2026.
- **The term is no insult to them**, the paper of 2022 says: its use "cannot and should not negate the experiences of, or provisions for, male victims of these crimes".
- **There is a Minister for Men and Boys.** A Justice minister signed as the first one in November 2026, and the first National Summit on Men and Boys is planned for early 2027.
- **There is a health strategy for men** in England, published on November 19, 2025.

## What speaks against a big reading
- The 2.1 million are not 2.1 million battered husbands. Domestic abuse takes in threats, control, and emotional and economic abuse, by a partner or by another relative. Stalking and sexual victimization can come from strangers.
- The count doesn't say who did it. Men are abused by women and by men.
- It is an estimate from a survey, and in 2025 the statistics office still called this combined measure "in development".
- More in `LIMITS.md`.

## Sources
- **The promise and how it is measured:** Home Office, strategy, December 18, 2025, corrected January 30, 2026, pages 69 and 70: https://assets.publishing.service.gov.uk/media/697c7e14043a4ade0f7b503f/31.260_VAWG_01_Strategy_Slip_FINAL_v5_290126_WEB.pdf
- **The answer on a separate strategy:** Home Office, Men and Boys Explanatory Note, December 18, 2025, page 4: https://assets.publishing.service.gov.uk/media/6980d0cdf0e5cf1ed2612e38/31.260_VAWG_05_Men_and_Boys_Explanatory_Note_FINAL_v2_231225.pdf
- **The numbers:** Office for National Statistics, Crime in England and Wales: year ending June 2026, October 22, 2026, section 11: https://www.ons.gov.uk/peoplepopulationandcommunity/crimeandjustice/bulletins/crimeinenglandandwales/yearendingjune2026
- **The term in 2022:** Home Office, Supporting male victims, May 5, 2022, updated August 31, 2022, section 1: https://www.gov.uk/government/publications/supporting-male-victims/supporting-male-victims-accessible
- **The answers of 2026:** written answers in Parliament 33290, 41819, 43412 and 44863.

Every address, day and checksum: `sources.tsv`. The British papers are under the Open Government Licence v3.0.

## How to check
`python3 build/count.py --check` counts again and stops on any changed number or word. `python3 build/count.py` writes the tables. Both need Python alone. To hold the passages against a paper, save its text and run `python3 build/count.py --check note=FILE`; the keys stand in `sources.tsv`. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open the note at page 4 and look for "separate Strategy".
