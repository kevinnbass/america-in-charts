# New York State condemned land for The New York Times's tower. Six owners sued and lost in 2002

**In June 2000 New York State's development agency and The New York Times agreed on a plan: the State would condemn a site on Eighth Avenue in Manhattan and lease it to the Times for a new headquarters. Six owners of property on the site sued. On June 20, 2002, five judges of the Appellate Division ruled against all of them. The Times and its builder, Forest City Ratner, were to put up $85,560,000 for the land, and after 29 years they could buy it from the State for $10.**

![Two marked passages from the court ruling of June 20, 2002](CARD.png)

![Three marked passages from the State's tax paper of December 6, 2001](CARD_2.png)

## What happened, in order

| Date | What happened | Source |
|---|---|---|
| 1980 | The State agency signs a memorandum of understanding on rebuilding Times Square. A general plan follows in 1984. The earliest plans had a retail mart on this site | ruling |
| October 19, 1999 | A vice chairman of the Times writes to city and State officials and asks for the site | Village Voice |
| June 2000 | The State agency and the Times sign a memorandum of understanding: condemn the site, lease it to the Times | ruling |
| November 30, 2001 | The State agency issues its findings for the taking (on or about that day) | ruling |
| December 6, 2001 | The State's tax office describes the terms of the deal | tax paper |
| December 12, 2001 | Date of the lease to The New York Times Building LLC | city register |
| June 20, 2002 | The Appellate Division rules. The State starts the taking in court the same day | both rulings |
| August 16, 2002 | A trial judge denies a stay: the taking "shall proceed forthwith" | second ruling |
| February 24, 2003 | The U.S. Supreme Court refuses to hear the owners' case | its order |
| September 8, 2003 | Date of the deed for land from ten lots, from the State agency to its subsidiary, the landlord in the lease | city register |
| 2007 | The tower is finished, 52 stories | the architects |
| March 2009 | The Times Company sells 21 floors for about $225 million and rents them back | SEC report, REBusinessOnline |
| December 2019 | The Times Company buys them back for $245.3 million | SEC report |

The lease is dated 190 days before the ruling and 635 days before the deed.

## The money

| What | Dollars as written | In dollars of 2019 | Who |
|---|---|---|---|
| Price agreed for the land, 2001 | $85,560,000 | not converted | the Times and its builder together |
| Price to buy the land after 29 years | $10 | not converted | the Times and its builder together |
| Sale of 21 floors, March 2009 | about $225,000,000 | about $268,000,000 | paid to the Times Company |
| Purchase of the same floors, December 2019 | $245,300,000 | $245,300,000 | paid by the Times Company |

Price index: Consumer Price Index, yearly average, 214.5 in 2009 and 255.7 in 2019.

If the land cost the State more than $85,560,000, the Times and its builder had to advance the extra. They got it back as a credit against 85% of later payments in place of property tax.

## What it means in plain words

Eminent domain is the government's power to take private property for a public use, for payment. The public purpose that the court accepted was the removal of blight. The user of the land was a private company, and the court wrote:

> "That a private business may obtain substantial benefits does not call into question the use of eminent domain"

In 1997 the Times itself had written on page one, in an article on the subsidies for the Reuters building, that "blighted is not a word anyone would use to describe Times Square today". The Village Voice quotes it.

## What the other side says

- **The court found the block blighted.** It names five adult entertainment centers, low-end shops and food places, and "an active street drug trade".
- **The plan for Times Square was older than the newspaper's wish.** The State's work on it began in 1980. New York's highest court had upheld the power to take land there in an earlier case.
- **Owners are paid.** The law requires just compensation for land that is taken.
- **The owners said that the State had caused any blight itself**, because for 20 years they could not use the value of their land. The court: the record "is devoid of evidence which would support petitioners' conclusory allegations".
- **Witnesses at the State's hearing in 2001** said that the tower would keep the Times in Times Square, add office space and create jobs.
- **The company.** Its spokeswoman told the Village Voice in 2002 that the deal was fair to both sides, and that a publicly held company has to seek such incentives "for our shareholders". She also said that the company's business and news sides operate separately.
- **The Times reported on the deal itself.** The Village Voice quotes its article of December 14, 2001: because of the cap on the land price, "the city is likely to forgo millions in future revenue".

## What speaks against a big reading

- This was one of several sites of one project. The State agency took nine acres for it in 1990 and two more sites in 1994 and 1995.
- The lease went to a company that belonged to the Times and to its builder. 700,000 square feet were planned for other office tenants.
- The $10 is an option at the end of 29 years of payments, after $85,560,000 at the start.
- The ruling is about one site and the law of New York in 2002.

## A sentence in Congress

In the House debate of 2005 on takings, Congressman John Boehner said in the Congressional Record (page 24781) that New York had "forced a man off of property his family had owned for more than a hundred years to make way for the new headquarters of The New York Times". That is his account.

## Files and how to check

- `tables/1_timeline.tsv`, `tables/2_money.tsv`, `tables/3_ten_lots.tsv`: every number here.
- `sources/quotations.tsv`: 23 short passages with page. `sources/`: the State's tax paper whole, and the city register's rows for the lease and the deed.
- `sources.tsv`: each source with address, day and sha256.
- `python3 build/count.py --check` makes the tables again and stops on one changed digit.
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. Matter of West 41st Street Realty v. New York State Urban Development Corporation, 298 A.D.2d 1, June 20, 2002: https://www.courtlistener.com/opinion/6221543/west-41st-street-realty-llc-v-new-york-state-urban-development-corp/
2. Matter of New York State Urban Development Corporation, New York Supreme Court, August 16, 2002: https://www.courtlistener.com/opinion/6346379/in-re-new-york-state-urban-development-corp/
3. U.S. Supreme Court, No. 02-910, 537 U.S. 1191, February 24, 2003: https://www.courtlistener.com/opinion/127156/west-41st-street-realty-llc-v-new-york-state-urban-development/
4. New York State tax department, TSB-A-01(8)R, December 6, 2001: https://tax.ny.gov/pdf/advisory_opinions/real_estate/a01_8r.pdf
5. New York City register of deeds, documents 2003100101950007 and 2003100101950002: https://data.cityofnewyork.us/resource/bnx9-e6tj.json?document_id=2003100101950007
6. The New York Times Company, annual report for 2019: https://www.sec.gov/Archives/edgar/data/71691/000007169120000003/a201910-kq4project.htm
7. Paul Moses, The Village Voice, June 18, 2002: https://www.villagevoice.com/the-paper-of-wreckage/
8. REBusinessOnline, March 10, 2009: https://rebusinessonline.com/ny-times-completes-225-million-sale-leaseback-of-office-hq/
9. Renzo Piano Building Workshop: https://www.rpbw.com/project/the-new-york-times-building
10. Congressional Record, volume 151, part 18: https://www.govinfo.gov/content/pkg/CRECB-2005-pt18/html/CRECB-2005-pt18-Pg24761-3.htm
11. Federal Reserve Bank of Minneapolis, Consumer Price Index: https://www.minneapolisfed.org/about-us/monetary-policy/inflation-calculator/consumer-price-index-1913-
