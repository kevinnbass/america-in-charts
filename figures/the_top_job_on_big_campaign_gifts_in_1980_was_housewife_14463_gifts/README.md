# The top job on big campaign gifts in 1980 was housewife

**In the 1980 election, the answer "housewife" or "homemaker" stood on 14,463 gifts of $500 or more in federal politics. No other line of work stood on as many, and "lawyer" or "attorney" stood on 6,780. That was 10.8 of every 100 big gifts with an occupation or employer filled in. In 2024 it was 2.0 of every 100, among gifts of $2,000 or more, about the same money.**

![Of every 100 big gifts with an occupation or employer filled in: housewife 11 in 1980 and 2 in 2024, retired 6 and 16, lawyer 5 and 7](CARD.png)

| Answer on the gift | 1980, gifts of $500 or more | Of 100 | 2024, gifts of $2,000 or more | Of 100 |
|---|---|---|---|---|
| Housewife or homemaker | 14,463 | **10.8** | 10,586 | **2.0** |
| Retired | 8,174 | 6.1 | 87,475 | 16.3 |
| Lawyer or attorney | 6,780 | 5.1 | 37,160 | 6.9 |
| Not employed or unemployed | 115 | 0.1 | 73,886 | 13.8 |
| All gifts with an answer | 133,681 | 100 | 535,185 | 100 |
| All gifts | 171,085 | | 555,434 | |

1980 is the file for 1979 and 1980, 2024 the file for 2023 and 2024. $500 in 1980 had the buying power of about $1,904 in 2024 (Consumer Price Index 82.4 and 313.7).

## What it means in plain words
Campaigns must ask bigger donors for their occupation and employer, and the answers are public. In 1980 a woman at home who gave $500 was listed as a housewife, in the same column as the lawyers and the oil men. She gave to both parties.

| Who got the most gifts from housewives in 1980 | Gifts |
|---|---|
| George Bush for President (Republican) | 1,457 |
| Carter/Mondale Presidential Committee (Democratic) | 1,159 |
| Republican National Committee | 711 |
| Reagan for President, primary campaign (Republican) | 616 |
| Connally for President (Republican) | 599 |

Of every 100 answered gifts to Republican committees, 13.0 came from housewives; of every 100 to Democratic committees, 10.0.

![Of every 100 big gifts with an occupation or employer filled in: homemaker 11 in 1980 and 2 in 2024, not employed under 1 in 1980 and 14 in 2024](CARD_2.png)

In 2024, "not employed" stood on 73,886 gifts and homemaker on 10,586, seven to one.

## What the other side says
**It was the husband's money.** The limit was $1,000 for each giver to each candidate in each election, and it counts for husband and wife apart. The FEC's annual report for 1980 says that a person without a bank account could give by a check on the spouse's account, "even if the spouse has already contributed $1,000 to the candidate", and had to sign for it. So a couple could give twice as much in two names. The file doesn't say whose money it was.

It does show who else gave. Beside 8,004 of the 14,463 gifts, somebody with another first name and the same last name, city and state gave $500 or more to the same committee. Beside 6,459 of them, 44.7 percent, nobody did. For lawyers it was 82.6 percent.

## What speaks against a big reading
- **Fewer women keep house.** In the General Social Survey, 41.5 percent of women said that they were keeping house in 1980, and 15.5 percent in 2024. That is a large part of the fall on the gifts, but not all: the share of women fell to about a third, the share of gifts to less than a fifth.
- **"Not employed" may hide homemakers.** It hardly existed as an answer in 1980. In 2024 it stood on 25.7 of 100 answered gifts to Democratic committees and 0.4 of 100 to Republican ones. Among Republican committees alone, homemakers went from 13.0 to 4.4 of 100.
- **The fall wasn't steady.** It was 9.0 of 100 in 1982, 5.4 in 1984, 8.0 in 1986 and 8.4 in 1988. In 1984 "retired" stood on more gifts.
- **Some lawyers are hidden.** In 1980 there was one column for occupation or employer, and some donors gave the name of a firm. A lawyer who named only the firm isn't among the 6,780.

More in `LIMITS.md`.

## Sources
- Federal Election Commission, contributions by individuals, 1979-1980: https://www.fec.gov/files/bulk-downloads/1980/indiv80.zip
- The same for 2023-2024, edition of October 2026: https://www.fec.gov/files/bulk-downloads/2024/indiv24.zip
- Federal Election Commission, committee master, 1979-1980: https://www.fec.gov/files/bulk-downloads/1980/cm80.zip
- Federal Election Commission, Annual Report 1980, p. 81: https://www.fec.gov/resources/cms-content/documents/ar80.pdf
- Federal Reserve Bank of Minneapolis, Consumer Price Index: https://www.minneapolisfed.org/about-us/monetary-policy/inflation-calculator/consumer-price-index-1913-
- NORC, General Social Survey 1972-2024: https://gss.norc.org/content/dam/gss/get-the-data/documents/stata/GSS_stata.zip

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py --fec80 itcont.txt` counts the FEC's own file, unpacked from indiv80.zip, and compares it with `sources/`. `build/rules.py` holds the words that count as housewife, lawyer, retired and not employed. `python3 build/draw.py` draws the cards (needs Pillow).
