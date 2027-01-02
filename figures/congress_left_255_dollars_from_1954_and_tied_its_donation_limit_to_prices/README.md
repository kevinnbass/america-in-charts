# Congress tied its donation limit to inflation, but not the widow's $255

**Social Security's one-time payment after a death has been $255 at most since 1954. In 2025 prices that number was worth about $3,051 when it was written, so 8% of its value is left. The most that one person may give a candidate for Congress went from $2,000 in 2003 to $3,500 for the elections of 2026, and kept 100%, because Congress tied it to prices.**

**On this page too: [the $25,000 tax line on Social Security, and how prices ate two thirds of it](#the-social-security-tax-line-stayed-at-25000-while-prices-tripled).**

![Six dollar numbers in federal law and how much of their value is left since the first year shown, in 2025 prices: donation limit 100%, tax-free home profit 50%, job discrimination award 42%, Social Security tax line 32%, stock losses 20%, the widow's payment 8%](CARD.png)

## The Social Security tax line stayed at $25,000 while prices tripled
![Nine bars under the title Congress let inflation eat two thirds of the Social Security tax line. What the $25,000 income line for a single person was worth, in 2025 dollars: 1984 $77,454, 1990 $61,572, 1995 $52,805, 2000 $46,733, 2005 $41,206, 2010 $36,898, 2015 $33,956, 2020 $31,095, 2025 $25,000. The line in the law is $25,000 in every one of these years. Above it, part of the Social Security check can be taxed.](CARD__v2.png)

**Before 1984 Social Security benefits were exempt from the federal income tax. Then Congress drew a line: $25,000 of income for a single person. Prices have tripled since, and the line is still $25,000.** In 2025 dollars it was worth $77,454 in 1984, so 68% of its worth is gone.

- **What counts as income here:** other income, tax-free interest and half of the Social Security.
- **Above the line, part of the check can be taxed.** From $25,000 to $34,000 at most half of it counts as taxable income, above $34,000 at most 85%.
- **Congress reopened this part of the law in 1993.** It added the second line, $34,000, and kept the first one at $25,000.
- **Neither line follows prices.** The Congressional Research Service wrote in 2020 that the thresholds "are not indexed for inflation or wage growth".

All 42 years, 1984 to 2025: [the table](tables/3_social_security_tax_line_in_2025_dollars.tsv). [The card in words](ALT__v2.txt). [What this page does not show](LIMITS.md).

Sources, all opened January 1, 2027: [26 U.S.C. 86 with its amendments](https://www.law.cornell.edu/uscode/text/26/86), Cornell; [yearly consumer price index](https://www.minneapolisfed.org/about-us/monetary-policy/inflation-calculator/consumer-price-index-1913-), Federal Reserve Bank of Minneapolis; [report RL32552 of June 12, 2020](https://www.everycrsreport.com/reports/RL32552.html), Congressional Research Service.

Check it by hand: $25,000 x 321.9 / 103.9 = $77,454. The index stood at 103.9 in 1984 and at 321.9 in 2025. Draw the card again: `python3 -IB build/card_v2/draw.py OUT.png`.

## The numbers
| What | First year | Dollars then | Dollars now | Then, in 2025 prices | Value left | Law |
| --- | --- | --- | --- | --- | --- | --- |
| Most that one person may give a candidate for Congress, each election | 2003 | $2,000 | $3,500 | $3,499 | 100% | 52 U.S.C. 30116(a)(1)(A) and (c) |
| Tax-free profit when one owner sells a home | 1997 | $250,000 | $250,000 | $501,402 | 50% | 26 U.S.C. 121(b)(1) |
| Most a worker can be awarded for discrimination, biggest companies | 1991 | $300,000 | $300,000 | $709,031 | 42% | 42 U.S.C. 1981a(b)(3)(D) |
| Income line for taxing Social Security, single person | 1984 | $25,000 | $25,000 | $77,454 | 32% | 26 U.S.C. 86(c)(1)(A) |
| Stock losses that can lower other income, each year | 1978 | $3,000 | $3,000 | $14,811 | 20% | 26 U.S.C. 1211(b)(1) |
| One-time Social Security payment after a death, at most | 1954 | $255 | $255 | $3,051 | 8% | 42 U.S.C. 402(i) |
| Second income line for taxing Social Security, single person | 1994 | $34,000 | $34,000 | $73,850 | 46% | 26 U.S.C. 86(c)(2)(A) |
| Federal minimum wage, an hour | 2009 | $7.25 | $7.25 | $10.88 | 67% | 29 U.S.C. 206(a)(1)(C) |
| Pay of a witness in federal court, a day | 1990 | $40 | $40 | $98.52 | 41% | 28 U.S.C. 1821(b) |
| Pay of a juror in federal court, a day | 1968 | $20 | $50 | $185 | 27% | 28 U.S.C. 1871(b)(1) |

The first six are on the card. "Value left" is today's number divided by the first number in 2025 prices, by the yearly consumer price index. The donation limit starts with the amount of 2003. Before that it stood at $1,000 from 1976 to 2002, without a price clause; $1,000 of 1976 is about $5,657 in 2025 prices, so the $3,500 for 2026 is 62% of it. A couple has other numbers: $32,000 and $44,000 for Social Security, $500,000 for a home.

## What it means in plain words
A law that names a dollar amount and no price index changes by itself when prices rise. If it is a tax line, more people come over it. If it is a payment or an award, it buys less.

Congress wrote that down in 1981. The part of the law that ties the tax brackets to prices has the heading "adjustments in tax tables so that inflation will not result in tax increases" (Public Law 97-34, section 104). In April 1983 it made Social Security taxable above $25,000 for a single person, with half of the benefits counted in, and gave that line no such clause.

## The tax line, year by year
![Tax returns with taxable Social Security, every year: 6.6 million in 1995, 25.7 million in 2023](CARD_2.png)

The commission of 1983 estimated that 10% of the people on Social Security would be taxed. For 2014 the Congressional Budget Office put it at 49%. Both are in the report of the Congressional Research Service of June 12, 2020.

| Year | Returns with taxable Social Security | Share of all returns |
| --- | --- | --- |
| 1995 | 6,598,033 | 5.6% |
| 1996 | 7,365,955 | 6.1% |
| 1997 | 8,307,938 | 6.8% |
| 1998 | 8,941,171 | 7.2% |
| 1999 | 9,459,189 | 7.4% |
| 2000 | 10,608,571 | 8.2% |
| 2001 | 10,779,280 | 8.3% |
| 2002 | 10,702,502 | 8.2% |
| 2003 | 10,975,002 | 8.4% |
| 2004 | 11,691,859 | 8.8% |
| 2005 | 12,660,754 | 9.4% |
| 2006 | 13,749,185 | 9.9% |
| 2007 | 15,011,961 | 10.5% |
| 2008 | 15,015,435 | 10.5% |
| 2009 | 15,320,332 | 10.9% |
| 2010 | 16,180,397 | 11.3% |
| 2011 | 16,785,141 | 11.5% |
| 2012 | 17,772,267 | 12.3% |
| 2013 | 18,507,324 | 12.6% |
| 2014 | 19,018,684 | 12.8% |
| 2015 | 19,661,104 | 13.1% |
| 2016 | 19,966,525 | 13.3% |
| 2017 | 20,929,431 | 13.7% |
| 2018 | 21,792,987 | 14.2% |
| 2019 | 22,416,436 | 14.2% |
| 2020 | 23,057,234 | 14.0% |
| 2021 | 23,798,351 | 14.8% |
| 2022 | 24,667,460 | 15.3% |
| 2023 | 25,716,763 | 16.0% |

## The award
In 2021 a jury in Green Bay, Wisconsin, awarded $150,000 in compensation and $125 million in punitive damages to a worker with Down syndrome whom Walmart had fired. The court cut the two to $300,000 together, the limit in the law of 1991 for companies with more than 500 employees. Back pay, interest and tax costs came on top: $419,662.59 in all. The appeals court upheld the finding and the awards on August 27, 2024. The same law says that "the court shall not inform the jury" of the limits.

## The fine
Who has more than $10,000 in accounts abroad must report it. That line is a rule of the Treasury, not a number in the law, and it was the same in the edition of July 1, 2004. In October 2004 Congress set the fine for a miss without intent at up to $10,000. Since a law of 2015 agencies raise their fines with prices every year: for fines set from January 17, 2025 it is up to $16,536.

## What the other side says
- **Tax brackets are tied to prices, and so are the monthly Social Security checks.** That is right, and the widow's monthly check is among them. The numbers here are the ones that are not.
- **The tax on benefits pays for Social Security and Medicare.** That is right, too. It goes into their trust funds.
- **In 2025 people 65 and over got an extra deduction.** It is $6,000 for each person, for 2025 to 2028, and shrinks above $75,000 of income. Some of them owe nothing because of it. The $25,000 line is the same.
- **The home rule of 1997 was a gift.** Before it there was a one-time exclusion for people from age 55. Most of the value of the gift was there in 1997; half of it is left.
- **Stock losses above $3,000 are not lost.** Losses cancel gains first, without any limit. The $3,000 is for what is left over and comes off other income, and the rest waits for later years.

## What speaks against a big reading
- These are ten numbers, picked. They are not a count of all dollar amounts in federal law, and many others are tied to prices.
- The donation limit was a frozen number itself, $1,000 from 1976 to 2002, until Congress doubled it and tied it to prices. Counted from 1976 it kept 62%, not 100%.
- Donations by one person are tied to prices. The $5,000 limit for a PAC that has been registered for six months, has more than 50 donors and has given to at least five candidates is not, and it has been the same since 1976. Any other PAC has the limit of one person.
- The rise from 6.6 to 25.7 million returns is also due to more retirees and higher incomes. The table does not split it.
- "Taxable" does not always mean that tax was owed.
- Jurors did get raises: $20 in 1968, $30 in 1978, $40 in 1990, $50 in 2018. They are still below 1968. A judge can add up to $10 a day after ten days on one case.
- Many States have a higher minimum wage.
- More in `LIMITS.md`.

## Sources
Every address, day and checksum: `sources.tsv`. The passages of the laws and rulings, word for word: `sources/passages.tsv`. The price index: `sources/price_index.tsv`. The tax returns with the place of every cell: `sources/tax_returns.tsv`.

## How to check
`python3 build/count.py --check` counts again from `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws CARD.png and CARD_2.png, `python3 -IB build/card_v2/draw.py OUT.png` draws CARD__v2.png (both need Pillow). By hand: $255 x 321.9 / 26.9 = $3,051.
