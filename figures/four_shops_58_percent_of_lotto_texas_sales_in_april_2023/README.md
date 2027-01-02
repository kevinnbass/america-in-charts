# Four shops made 58% of Lotto Texas sales in April 2023

**In April 2023, 19,102 shops in Texas sold tickets of the state's Lotto Texas game for $54,992,125. Four of them made $32,003,120 of it, 58.2%. They are the shops where one group's winning tickets were sold, after that group had bought nearly every number for the drawing of April 22, 2023.**

![Lotto Texas sales by month in 2023: 13 to 27 million dollars in every month but April, when it was $55.0 million, $32.0 million of it from four shops](CARD.png)

| Month | All shops | Shops with sales | The four shops | Their share |
|---|---|---|---|---|
| 2023-01 | $20,408,073 | 19,029 | $55,043 | 0.3% |
| 2023-02 | $20,521,345 | 19,006 | $62,898 | 0.3% |
| 2023-03 | $26,310,230 | 19,039 | $1,074,100 | 4.1% |
| 2023-04 | $54,992,125 | 19,102 | $32,003,120 | 58.2% |
| 2023-05 | $13,909,999 | 19,185 | $25,680 | 0.2% |
| 2023-06 | $13,049,604 | 19,173 | $18,562 | 0.1% |
| 2023-07 | $17,785,841 | 19,114 | $24,036 | 0.1% |
| 2023-08 | $15,785,035 | 19,149 | $24,981 | 0.2% |
| 2023-09 | $13,893,314 | 19,173 | $18,846 | 0.1% |
| 2023-10 | $16,808,850 | 19,241 | $30,877 | 0.2% |
| 2023-11 | $16,830,070 | 19,284 | $32,982 | 0.2% |
| 2023-12 | $19,353,274 | 19,286 | $37,801 | 0.2% |

Net sales of Lotto Texas alone.

## The four shops
| Shop | March 2023 | April 2023 | May 2023 |
|---|---|---|---|
| Hooked on MT, Colleyville | $483,656 | $14,750,793 | $104 |
| Luck Zone, Round Rock | $590,444 | $10,477,051 | $25,576 |
| Lottery.com, Spicewood | $0 | $5,634,501 | $0 |
| ALTX Management, Waco | $0 | $1,140,775 | $0 |

![Lotto Texas sales of the fly-fishing shop: $483,656 in March, $14,750,793 in April, $104 in May 2023](CARD_2.png)

The first shop's "official business is the sale of guided fly-fishing trips to Montana", says an investigative report of the Texas Lottery Commission. The report also says that the shop primarily fills orders for an app that sells lottery tickets. Investigators counted thirteen lottery terminals there on April 25, 2023.

## What it means
Lotto Texas asks for six numbers out of 54. There are 25,827,165 ways to pick them, at $1 a ticket. The Texas Tribune writes that a single group printed 99% of them in 72 hours; the World Lottery Association writes 99.3%. The winning company was paid $57,804,374.37 in cash, before taxes, for an advertised jackpot of $95 million.

The state's list of prizes fits this. A full set of combinations holds 288 tickets with five right numbers. The company that claimed the jackpot claimed 289 of the 309 such prizes paid for that drawing, all of them sold at these four shops.

The Texas Lottery supplied extra terminals to the shops. One shop's license had been inactive since 2022; after a request of April 10, 2023, it "was reactivated and the requested terminals were delivered".

## What the lottery and the others say
- The lottery's later director told senators in February 2025 that the commission didn't know at the time what the terminals were for, and that low-level staff had approved them. This is told after a quotation in a lawsuit of an app company.
- The fly-fishing shop's owner told investigators that the shop had asked the lottery before the sale and was told: "if you're selling according to the terms of the license" and for cash or its equivalent, "we don't have any problem with it and we will help facilitate what we need to do that help you meet your business goals." This is the owner's account. An executive of another seller told the Senate that it went ahead only after it was told that it could do so legally.
- The report says that there was no process then to vet requests for more terminals through a review of previous sales, and that this has been remedied.
- In 2026 a grand jury indicted the former commission and its former director for abuse of official capacity. The charge is misuse of government resources, not the purchase of tickets. The former director denies it, and the former director's lawyer calls the indictment "the product of politics, not facts demonstrating a crime." The case is open.

## What speaks against a big reading
- It is one game in one month. With all lottery games, the four shops made 4.5% of April's sales ($33,426,152 of $740,664,238).
- It is the whole month, not the one drawing, and not every dollar at the four shops needs to be the group's.
- They are not the four biggest sellers of that month. One other shop sold more than the fourth of them; the four biggest made 59.2%.
- "$104" is Lotto Texas alone. With all games the fly-fishing shop sold $8,944 in May.
- The express ban on selling all or nearly all the numbers of a drawing to one buyer came with a law of 2025.

More in `LIMITS.md`.

## Since then
The Texas legislature abolished the commission in 2025 and moved the lottery to the Texas Department of Licensing and Regulation. Brightstar, the company that runs the lottery's system and terminals, signed a new contract in December 2026 that provides services through August 2038. A shop may sell one person at most 100 tickets in one transaction. Since January 1, 2027, a shop must scan each buyer's driver's license or state ID to check that the buyer is 18; if the scan can't work, it may look at the document by eye. That rule is about age.

## Sources
- **Sales:** State of Texas, Texas Lottery Sales by Fiscal Month/Year, Game and Retailer: https://data.texas.gov/d/beka-uwfq
- **Prizes:** State of Texas, Winners List of Texas Lottery Prizes: https://data.texas.gov/d/54pj-3dxy
- **The report, the articles, the lawsuit and the rules:** `sources.tsv`; the passages word for word: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` counts again from `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: in the state's sales table, filter for Lotto Texas and the month end date April 30, 2023, and add up the net sales.
