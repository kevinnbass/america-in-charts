# At least eight senators at the FTX hearing had gotten Bankman-Fried's money, and one told the room

**On December 1, 2022, the Senate Agriculture Committee held a hearing on the collapse of FTX, Sam Bankman-Fried's crypto exchange. Seventeen senators spoke. At least eight of them had gotten campaign money from him, $68,400 in all. In the printed record, one says so: Dick Durbin, on page 34.**

![Eight senators at the FTX hearing by what reached their own campaigns and PACs from Sam Bankman-Fried](CARD.png)

| Senator | Given directly | Share of a joint fund | Reached own campaign and PAC | Told the hearing |
|---|---|---|---|---|
| John Boozman, R-AR | $10,800 | | $10,800 | no |
| Kirsten Gillibrand, D-NY | | $10,800 | $10,800 | no |
| Debbie Stabenow, D-MI, chair | | $10,800 | $10,800 | no |
| John Thune, R-SD | $10,800 | | $10,800 | no |
| Dick Durbin, D-IL | $7,900 | | $7,900 | yes, page 34 |
| John Hoeven, R-ND | $5,800 | | $5,800 | no |
| Tina Smith, D-MN | $5,800 | | $5,800 | no |
| Cory Booker, D-NJ | $5,700 | | $5,700 | no |
| **Together** | **$46,800** | **$21,600** | **$68,400** | **one** |

Bankman-Fried gave $20,800 to the Stabenow Victory Fund on January 13, 2022. $5,800 of it went to her campaign, $5,000 to her Great Lakes PAC and $10,000 to the Michigan Democrats. With the party's share the eight gifts come to $78,400.

## What the record of the hearing says
![The passage on page 34 of the printed hearing](CARD_2.png)

- Stabenow, page 1: "At worst, Sam Bankman-Fried and his inner circle lied to and stole from over one million customers".
- Durbin, page 34: "You are wrong, Senator. He contributed to you." He is repeating what a reporter told him that morning. On page 36 he says: "Mr. Bankman-Fried, my contributor".
- Booker, page 44: "Sam Bankman-Fried did give a lot of feedback, as did many others". He is speaking of the bill.
- Of the eight, Stabenow, Boozman, Smith, Gillibrand and Thune spoke before Durbin. Hoeven and Booker took their turn after him, and Boozman closed the hearing.

## Tables
- `tables/1_the_eight_senators.tsv`: the table above.
- `tables/2_every_gift.tsv`: each gift as first received, with date, report number and image number of the Federal Election Commission.
- `tables/3_where_the_joint_fund_money_went.tsv`: the shares of the two joint funds.
- `tables/4_the_17_who_spoke.tsv`: everybody who spoke, in order.

## Sources
`sources.tsv` has each address, the day it was opened and its checksum.

## How to check
`python3 build/count.py --check` makes the tables again from `sources/` and stops on any changed number. Save the hearing from its address in `sources.tsv` and run `python3 build/count.py --hearing FILE`: it counts the speakers again and looks for each quotation. `python3 build/draw.py` draws the cards (needs Pillow). An image number from the tables, put behind `https://docquery.fec.gov/cgi-bin/fecimg/?`, opens the filed page.

What speaks against a big reading: `LIMITS.md`.
