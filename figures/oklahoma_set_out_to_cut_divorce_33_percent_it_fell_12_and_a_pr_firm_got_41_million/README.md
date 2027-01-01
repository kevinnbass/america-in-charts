# Oklahoma set out to cut divorce by 33%. It fell 12%, and a PR firm got $41 million

**In 1999 Oklahoma's governor set a goal: a divorce rate one third lower by 2010. It fell about 12%. Washington's test of marriage classes ended with 81.5% of the couples who were offered them still together, and 81.5% of the couples who weren't. The public relations firm that ran Oklahoma's program was awarded $41.4 million from the federal marriage and fatherhood program from 2008 to 2026, more than any other receiver.**

![Two pairs of bars. Drop in Oklahoma's divorce rate from 1999 to 2010: the governor's goal 33%, what came 12%. Couples still together in Washington's test: 81.5% of those offered marriage classes, 81.5% of those not offered them](CARD.png)

| What | Number |
|---|---|
| Goal of 1999: divorce rate by 2010 | 33% lower |
| Oklahoma's divorce rate, 1999 and 2010 | 6.0 and 5.3 per 1,000 people, about 12% lower |
| Oklahoma's divorces, 1999 and 2010 | 20,455 and 19,589, about 4% fewer |
| Oklahoma's divorce rate, 2000 to 2010 | 5.9 to 5.3, about 10% lower |
| America's divorce rate, 2000 to 2010 | 4.0 to 3.6, about 10% lower |
| Still together after 30 months, offered the classes | 81.5% |
| Still together after 30 months, not offered them | 81.5% |
| Couples in that test | 6,298 in eight places |
| Cost of the program, a couple | $9,100 on average, $11,500 in Oklahoma City |
| Awarded to Public Strategies, 2008 to 2026 | $41.4 million, or $55.6 million in dollars of 2025 |
| Awarded to all receivers | $1.93 billion, 420 receivers |

## What happened
- **The goal.** Governor Frank Keating wanted "the challenge and accountability of setting a measurable goal", his health secretary told Congress in 2001.
- **The firm.** When it looked as if too few people would come to the governor's conference on marriage in March 1999, the planners hired Public Strategies, "a public relations firm in Oklahoma City". In 2000 the firm won the contract to run the state's whole marriage program, by competitive bid. It had "no background in marriage programming".
- **The new goal.** Within a few years the state's advisers suggested that the goal was "unrealistic". The new one was to "strengthen families and build healthy relationships through readily accessible marriage education services". It has no number in it.
- **Washington.** President George W. Bush asked for up to $300 million a year in 2002. Congress gave $150 million a year for marriage and fatherhood programs from 2006 to 2010. The law that President Barack Obama signed on December 8, 2010 gave preference in fiscal year 2011 to groups "that were awarded funds under this paragraph for any prior fiscal year and that have demonstrated the ability to successfully carry out the programs".
- **The test.** Chance decided which couples were offered the classes. The report of January 2014 says that the program "did not lead more couples to stay together".
- **The grants after the test.** Public Strategies was awarded new grants for its program in Oklahoma City, Family Expectations, in September 2015, September 2020 and September 2025.

![The five largest receivers of federal marriage and fatherhood awards, in dollars of 2025: Public Strategies 55.6 million, Auburn University 50.6, Ridge Project 44.1, Anthem Strong Families 42.4, Center for Relationship Education 41.8](CARD_2.png)

Every receiver: `tables/3_receivers_of_federal_marriage_and_fatherhood_awards_2008_2026.tsv`.

## What the other side says
- The couples who were offered the classes were a little happier after 30 months (5.94 against 5.79 on a scale of 7), and they reported less psychological abuse. The report calls these effects "likely too small to appreciably affect marital stability".
- The firm won its state contract by competitive bid, and the federal marriage and fatherhood grants are competitive, too.
- The state's advisers also said that the divorce figures were too unreliable to measure the goal well.
- Couples in the comparison group could take other classes in town.

## What speaks against a big reading
- **The rate fell 12%, not 4%.** The goal was about the rate. The 4% is the number of divorces, while the population grew.
- **Oklahoma City looked better than the average.** In the firm's own place, 86.8% of the couples who weren't offered the classes were together, and 2.6 points more of those who were. The table marks no significant difference between the places on this line.
- **A second test** of classes, for unmarried parents in eight places, found "no overall effects" on staying together. One place had "a pattern of positive effects (but no effect on marriage)", another had "numerous negative effects". The firm ran one of the eight; the abstract doesn't say which.
- **$41.4 million is about 2 of every 100 dollars** of the program. Most of the money went to hundreds of others.
- **No paper here says that the firm bent a result or got a grant by favor.** It was one of four subcontractors of the research group that led the test, MDRC, and it also ran one of the eight places.

More in `LIMITS.md`.

## Sources
- HHS, research brief on the Oklahoma Marriage Initiative, December 2006: https://aspe.hhs.gov/sites/default/files/private/pdf/180016/rb.pdf
- HHS, "Putting Marriage on the Agenda", July 2008: https://aspe.hhs.gov/sites/default/files/migrated_legacy_files/138791/rb.pdf
- House hearing, "Welfare and Marriage Issues", May 22, 2001: https://www.govinfo.gov/content/pkg/CHRG-107hhrg74227/html/CHRG-107hhrg74227.htm
- Oklahoma State Department of Health, divorces 1995 to 2010: https://digitalprairie.ok.gov/digital/api/collection/stgovpub/id/20256/download
- CDC, National Center for Health Statistics, divorce rate of the country: https://www.cdc.gov/nchs/nvss/marriage-divorce.htm
- MDRC, final impacts of the test, January 2014: https://www.mdrc.org/sites/default/files/shm2013_30_month_impact_reportrev2.pdf
- MDRC, how the test was run, August 2012: https://www.mdrc.org/sites/default/files/shm%20impl%20full%20pdf_1.pdf
- Public Law 111-291, section 811: https://www.govinfo.gov/content/pkg/PLAW-111publ291/html/PLAW-111publ291.htm
- USAspending, federal program 93.086: https://www.usaspending.gov/
- HHS grants register, Public Strategies, Inc.: https://taggs.hhs.gov/Detail/RecipDetail?arg_EntityId=rRTr27l5Jo53MVDYrc8ukA%3D%3D

Every address, day and checksum: `sources.tsv`. The exact words of every quotation, with its page: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` counts again from `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow).
