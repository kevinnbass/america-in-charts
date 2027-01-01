# The stricter the Amish church, the bigger the family

**Around Holmes County, Ohio, wives in the mildest of four Amish churches had 5.76 children on average. In the strictest of the four they had 8.68.**

![Children born per wife in four Amish churches around Holmes County, Ohio: New Order 5.8, Old Order 6.1, Dan church 7.8, Hostetler 8.7](CARD.png)

| Church, mildest first | Children born per wife | Families | What the papers say about its rules |
|---|---|---|---|
| New Order | 5.76 | 263 | Some communities allow tractors for fieldwork and for local trips. A subgroup has kitchens much like those of other Americans. Almost any book is allowed. |
| Old Order | 6.09 | 2,247 | The mainstream. Almost any book is allowed. The directory gives a phone number for most homes. |
| Dan church | 7.79 | 314 | Blinking lights on the buggy, but no rearview mirrors. The directory gives no phone numbers for its homes. |
| Hostetler | 8.68 | 71 | Placed by the author between the Dan church and the Swartzentruber church. The papers don't list its rules. |

The wives were born before 1974, so they were 45 or older when the directory was collected in early 2019. The author puts the churches in this order himself and writes that they live among one another and come from the same ethnic stock.

## Is it just farming?
Farm families are bigger. Within the Old Order they had 6.89 children (144 families), families without a farm 5.91 (1,660). But all families of the Dan church together, with and without a farm, had 7.79. The paper doesn't split them.

![Children born per wife: Old Order without a farm 5.9, Old Order with a farm 6.9, Dan church 7.8](CARD_2.png)

A second study by other authors used the directory of 2015 and 5,706 homes. It held farming, the wife's birth years and location equal. The stricter churches (Dan and Stutzman-Troyer) had 1.302 times the births of the milder ones. From the table above, the two stricter churches have 1.31 times the children of the two milder ones.

## Is it new?
No. In one in five families of the directory of 1988 the order was the same: New Order 4.8, Old Order 5.2, Dan church 6.3. That level can't be set beside the table above, because the paper that reports it doesn't say that only completed families were counted.

## The Swartzentruber church
It is stricter than all four, and the same paper gives it 10.42 children (164 families). It isn't on the chart because it doesn't take part in the directory. Its families came out of family histories, and the wives were born before 1956, not before 1974.

## Sources
- Henry Troyer, The Varying Fertilities of the Amish Groups of Holmes County, Ohio, 2022.
- Joseph Donnermeyer and Henry Troyer, A Population Profile of the Greater Holmes County Amish Settlement, 2026.
- Anna Shetler and Cory Anderson, Neighbors' social attitudes predict variations in live births among the Amish of Holmes County, Ohio, United States, 2025.
- Joseph Donnermeyer, Total Fertility and Interbirth Intervals Among Selected Swiss Amish Communities, 2025 (for the directory of 1988).

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` tests every number and stops on a changed one. `python3 build/read_papers.py` with the four PDFs reads the numbers out of the papers again (needs pdftotext). `python3 build/draw.py` draws the cards (needs Pillow).

What speaks against a big reading: `LIMITS.md`.
