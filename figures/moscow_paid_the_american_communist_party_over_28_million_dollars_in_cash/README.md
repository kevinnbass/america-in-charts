# Moscow paid America's Communist Party over $28 million in cash

**From September 1958 on, one man took in Moscow's cash for the Communist Party of the United States: Jack Childs, an informant of the FBI. The FBI tracked more than $28 million of it. In June 1961 the Supreme Court still repeated a federal board's finding that there was "no evidence" of Soviet aid to the party after about 1940. The FBI's count stood at $519,885 by the end of September 1960.**

![Six bars of the running count of Soviet cash: about $0.17 million by May 1959, $0.52 million by September 1960, $1.64 million by September 1963, $3.26 million by mid-1965, $5.78 million by April 1968, more than $28 million in all](CARD.png)

| Count as of | All money up to then, dollars of the day | Page of the article |
|---|---|---|
| May 1959 | about $166,000 | 34 |
| September 1960 | $519,885 | 34 |
| September 1963 | $1,641,385 | 34 |
| mid-1965 | $3,257,463 | 34 |
| April 1968 | $5.78 million | 34 |
| in all | more than $28 million | 25 |

Each number is a running total and holds the ones above it. The numbers come from Harvey Klehr and John Earl Haynes, "Running SOLO", in Studies in Intelligence, March 2022. The two historians cite the FBI's memos.

In dollars of 2026 the whole sum is **more than $140 million**. That is the lowest reckoning: all money to April 1968 at the prices of 1968, and all the rest as if it had come in 1980, the year in which Jack Childs died. It comes to $145 million. Money that came earlier is worth more.

## What it means
Jack Childs and his brother Morris were trusted men in the party and informants of the FBI. A Soviet courier based at the United Nations brought Jack the cash, once $50,000 in $20 bills. The brothers kept it in safe-deposit boxes in New York and Chicago and paid it out to the head of the party. The historians write that the Soviet money "enabled the US party to pay its fulltime staff, publish its newspapers, and subsidize travel overseas by its cadres".

## The sentence of 1961
![The passage on page 57 of the Supreme Court's opinion with the words "there was no evidence that these activities continued after that time" marked in yellow, and below it $519,885 in Soviet cash, counted by the FBI by September 1960](CARD_2.png)

The case was Communist Party v. Subversive Activities Control Board, argued on October 11 and 12, 1960 and decided on June 5, 1961. The sentence on page 57 tells what the board had found. The board's hearings ran from April 23, 1951 to July 1, 1952, and the FBI's count began in September 1958. So the record before the Court was old. The Court upheld the order against the party all the same.

## What the law of 1954 says
In the Communist Control Act, 50 U.S.C. 841, Congress wrote of the party's "role as the agency of a hostile foreign power" and that the party "should be outlawed". On December 31, 2026 the President told the Attorney General to determine whether liability under that law may lie against persons and organizations involved with Cuba's Communist government, and to put its enforcement against them first, "as appropriate and consistent with applicable law".

## What the other side says
- The FBI passed the cash on to the party. It feared that it "could plausibly be accused of funding the CPUSA". In the late 1970s the Attorney General gave immunity for illegal acts committed in the operation.
- To protect its two men, the FBI in 1964 planted a forged letter that made another party leader look like an informant, and the party expelled him.
- The article tells of the two brothers and the heads of the party handling the money. It doesn't say that ordinary members knew of it.
- In the same opinion of 1961 the Court says that the board didn't rest its decision on the findings about money, training and reports.

## What speaks against a big reading
- The sums rest on one article that cites the FBI's memos. The article gives its authors' views and says that it doesn't speak for the government.
- The article gives no sums between April 1968 ($5.78 million) and the total (more than $28 million). It doesn't say in which year the last money came.
- The sentence of 1961 is a board's finding from an old record. It isn't a finding of the Court that there was no money.
- More in `LIMITS.md`.

## Sources
- **The count, the brothers, the medals:** Klehr and Haynes, "Running SOLO: FBI's Case of Morris and Jack Childs, 1952-77", Studies in Intelligence, volume 66, number 1, March 2022: https://www.cia.gov/resources/csi/static/Article-FBI-Project-Solo.pdf
- **The opinion:** 367 U.S. 1: https://tile.loc.gov/storage-services/service/ll/usrep/usrep367/usrep367001/usrep367001.pdf
- **The law:** https://www.law.cornell.edu/uscode/text/50/841
- **The memorandum:** https://www.whitehouse.gov/presidential-actions/2026/12/investigation-and-enforcement-of-the-communist-control-act-against-persons-and-organizations-involved-with-the-communist-cuban-regime/
- **Prices:** https://www.minneapolisfed.org/about-us/monetary-policy/inflation-calculator/consumer-price-index-1913-

Every passage word for word with its page: `sources/passages.tsv`. Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` takes the dollar amounts out of the passages again, works out the sum in dollars of 2026 and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: page 34 of the article, the box "Following the Money".
