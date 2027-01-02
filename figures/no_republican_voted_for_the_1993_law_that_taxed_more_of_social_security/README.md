# Not one Republican voted for the law of 1993 that taxed more of Social Security

**In August 1993 Congress made up to 85 percent of a Social Security check taxable for people above an income line. Until then it was up to 50 percent. 217 Democrats in the House and 50 in the Senate voted yes, no Republican did, and Vice President Al Gore broke the tie in the Senate.**

![Yes votes on the budget law of August 1993, House and Senate, by party](CARD.png)

| Chamber | Who | Yes | No |
|---|---|---:|---:|
| House | Democrats | 217 | 41 |
| House | Republicans | 0 | 175 |
| House | Independent | 1 | 0 |
| Senate | Democrats | 50 | 6 |
| Senate | Republicans | 0 | 44 |
| Senate | Vice President Al Gore | 1 | 0 |

The House passed the conference report on August 5, 1993, 218 to 216 ([roll call 406](https://clerk.house.gov/evs/1993/roll406.xml)). The Senate voted on August 6, 50 to 50, and the Vice President voted yes ([vote 247](https://www.senate.gov/legislative/LIS/roll_call_votes/vote1031/vote_103_1_00247.htm)). President Clinton signed the law on August 10.

## What the law did
The Congressional Research Service writes that the law "taxes up to 85% of benefits for individuals whose provisional income exceeds $34,000 and for married couples whose provisional income exceeds $44,000" ([RL32552](https://www.everycrsreport.com/reports/RL32552.html)). That is the share of the check that counts as income. It is not the tax rate.

## What speaks against a big reading
- The vote was on the whole budget law, H.R. 2264. Nobody voted on the tax on Social Security alone in these two votes.
- 47 Democrats voted no.
- The first tax on Social Security checks, up to 50 percent since 1984, came with the Social Security Amendments of 1983.
- The tax doesn't touch people under the income lines, and its extra money goes to Medicare's hospital fund.

More in [LIMITS.md](LIMITS.md).

## Check it
`python3 build/count.py --check` adds up both votes and holds this page against [tables/votes.tsv](tables/votes.tsv). `python3 build/draw.py` draws the card (needs Pillow). The sources with their sums: [sources.tsv](sources.tsv).
