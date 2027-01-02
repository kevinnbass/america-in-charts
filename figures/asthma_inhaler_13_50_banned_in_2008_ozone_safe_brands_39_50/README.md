# Washington banned the $13.50 asthma inhaler and left the $39.50 ones

**In the first half of 2004, a generic albuterol inhaler cost $13.50 on average at American pharmacies. The ozone-safe brands cost $39.50. At the end of 2008 the generic was banned to protect the ozone layer. The Food and Drug Administration (FDA) had written in 2005 that about 1.25 million users without insurance would pay about $95 more a year each, and that the extra money would go primarily to "branded pharmaceutical manufacturers".**

![Two bars, average pharmacy price of one albuterol inhaler in the first half of 2004: generic $13.50, banned at the end of 2008; ozone-safe brands $39.50](CARD.png)

Albuterol is the most commonly prescribed relief medicine for asthma.

## What one inhaler cost before the ban
| Who paid | Generic, later banned | Ozone-safe brands | Difference |
|---|---|---|---|
| Customers paying cash | $19.13 | $46.32 | $27.19 |
| Medicaid, before rebates | $15.61 | $41.14 | $25.53 |
| Other insurers | $12.03 | $38.60 | $26.57 |
| All together | $13.53 | $39.47 | $25.94 |

Average retail prices, first half of 2004 (FDA rule, table 3, page 17185). In its text the FDA rounds the last line to $13.50 and $39.50.

## Who would pay, and who would get it
![The FDA's own words on the extra money, with "transfers from consumers and third-party payers" and "to branded pharmaceutical manufacturers" marked in yellow](CARD_2.png)

| The FDA's forecast of 2005 | |
|---|---|
| Extra spending a year | about $1.2 billion |
| Users without insurance | about 1.25 million |
| Extra cost for each of them a year | about $95 |
| Fewer inhalers sold a year | 300,000 to 900,000, about 1 or 2 percent |

The sentence on who gets it, page 17187: "These increased expenditures represent primarily transfers from consumers and third-party payers, including State and Federal Governments, to branded pharmaceutical manufacturers; they are, therefore, not net costs to society."

Under the benefits of the rule, page 17186: "Establishing a phaseout date prior to the expiration of patents on albuterol HFA MDIs not only rewards the developers of the HFA technology, but also serves as a signal to other potential developers of ozone-safe technologies."

The same brands cost far less abroad. In 2003 the maker's price of the most widely sold ones was between roughly $3.30 and $6.40 in France, Germany and the United Kingdom, and about $29 to $30 in the United States (page 17187).

## How much gas it was
The generic inhalers put out about 1,200 metric tons of the gases a year. The world had used about 1.1 million metric tons in 1986, and less than 0.1 million by 2000. The inhalers were about 0.1 percent of the use of 1986.

## What it cost after the ban
| Medicaid, 2009 | Inhalers | Paid for each | In dollars of 2004 |
|---|---|---|---|
| Proventil HFA | 851,274 | $43.11 | $37.96 |
| Ventolin HFA | 2,427,735 | $34.54 | $30.42 |
| ProAir HFA | 2,664,884 | $39.47 | $34.75 |
| All three | 5,943,893 | $37.98 | $33.44 |

Worked out from Medicaid's national rows for 2009: dollars paid, divided by grams paid, times the grams in one inhaler. Before rebates.

People with private insurance paid more, too. A study of 109,428 adults and 37,281 children with asthma put their own cost per albuterol prescription at $13.60 in 2004 and $25.00 right after the ban, and at $21.00 by the end of 2010. In dollars of 2008, the $13.60 is $15.50, so the rise was about 61 percent after inflation.

The FDA approved the first generic of an ozone-safe albuterol inhaler on February 24, 2020.

## What the other side says
- The ozone hole was real and the treaty against it, the Montreal Protocol, worked. The FDA cites an estimate of $4.3 trillion in benefits from the whole treaty.
- The FDA said that the Clean Air Act obliged it to decide whether the old inhalers were still essential once good substitutes were sold, and that holding back could weaken the treaty.
- "While higher drug prices are undesirable, we do not believe that asthma and COPD patients will be forced to stop using albuterol MDIs because of price increases" (page 17175).
- A maker promised 2 million free samples and 3 million coupons of $10 a year. The $95 takes the samples into account; `LIMITS.md` has what the coupons would change.
- On waiting for a cheap ozone-safe version, page 17178: "Several comments urged us to set the effective date for this rule late enough to allow lower-priced generic albuterol HFA MDIs onto the market before the essential-use status of albuterol MDIs is removed." The FDA answered that generics weren't necessary for patients to be "adequately served".

## What speaks against a big reading
- The $95 and the 1.25 million are forecasts, not counts.
- Most people with asthma had insurance that took part of the price.
- The study found only modest declines in use, and no effect on hospital stays or emergency visits among people with private insurance.
- "Primarily" isn't all: a part of the extra money went to distributors and pharmacies.

More in `LIMITS.md`.

## Sources
- **The rule:** Food and Drug Administration, Federal Register, April 4, 2005, pages 17168 to 17192: https://www.govinfo.gov/content/pkg/FR-2005-04-04/pdf/05-6599.pdf
- **Private insurance:** Jena and others, JAMA Internal Medicine, July 2015, abstract: https://pubmed.ncbi.nlm.nih.gov/25962128/
- **Inflation:** Economic Report of the President 2011, table B-60: https://www.govinfo.gov/content/pkg/ERP-2011/pdf/ERP-2011-table60.pdf
- **Medicaid:** State Drug Utilization Data 2009: https://data.medicaid.gov/dataset/737f7186-b4d5-5272-a997-0ee94f4d4c3b
- **The first generic:** FDA approval letter, February 24, 2020: https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2020/203760Orig1s000ltr.pdf

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts again from the rows in `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow).
