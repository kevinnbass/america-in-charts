# Detroit's cheapest homes were assessed at 18 times the legal limit in 2009

**Michigan's constitution says that a home can't be assessed for taxes at more than 50 percent of its value. In 2009 the cheapest fifth of homes sold in Detroit was assessed, on average, at 902 percent of the sale price. It was over the limit in every year from 2009 to 2015.**

![Detroit, cheapest fifth of homes sold, assessment as a share of the sale price, average: 902 percent in 2009, 1,024 in 2010, 58 in 2011, 91 in 2012, 270 in 2013, 319 in 2014, 242 in 2015, against a legal limit of 50 percent](CARD.png)

| Year | Legal limit | Cheapest fifth, average | Cheapest fifth, median | Cheapest fifth, homes over the limit | Most expensive fifth, average |
|---|---|---|---|---|---|
| 2009 | 50% | **902%** | 575% | 99.6% | 38% |
| 2010 | 50% | **1,024%** | 742% | 99.7% | 49% |
| 2011 | 50% | **58%** | 61% | 69.6% | 49% |
| 2012 | 50% | **91%** | 81% | 82.7% | 58% |
| 2013 | 50% | **270%** | 282% | 95.5% | 47% |
| 2014 | 50% | **319%** | 277% | 98.9% | 49% |
| 2015 | 50% | **242%** | 210% | 97.9% | 37% |

All homes sold, share over the limit, as printed in 2020: 65% in 2009, 84% in 2010, 53% in 2011, 73% in 2012, 78% in 2013, 83% in 2014, 65% in 2015.

## One house
![One house in Detroit: the family bought it for 20,000 dollars in 2012, the city said it was worth 46,000 dollars, the county sold it for 500 dollars in 2015](CARD_2.png)

A couple with seven children bought their first home in 2012 for $20,000, about the price of other homes near it. The city's assessor put it at $46,000 and taxed it at that. They couldn't pay. Wayne County foreclosed in 2015 and sold the house to an investor at the tax auction for $500. The investor evicted the family. When the paper was printed in 2020 the house stood empty. The family's income was below the federal poverty line, so they had qualified for an exemption from the whole tax.

## What it means in plain words
The tax is figured on the assessment. If a home sells for $10,000, the assessment may be $5,000 at most. Home prices in Detroit crashed after 2008, and the assessments didn't follow. Cheap homes were hit hardest. The most expensive fifth was under the limit, on average, in every year but 2012.

From 2011 to 2015 Wayne County foreclosed on about 100,000 of Detroit's 385,000 properties for unpaid property tax.

**These are two facts, and one isn't the cause of all of the other.** For homes sold from 2009 to 2013, Atuahene and Berry estimate that the illegal assessments caused about 10 percent of the tax foreclosures, and about 25 percent among homes that sold for less than $9,000:

| Homes | Foreclosed | Foreclosed if assessed at the limit (estimate) |
|---|---|---|
| Sold for less than $9,000 | 44.2% | 32.8% |
| All in the study | 26.2% | 23.8% |

## What the city did
- **January 2015:** the mayor said, "For years, homes across the city have been over assessed". The city cut assessments in 2014 and 2015.
- **January 2017:** it finished a reassessment of all homes, the first in about 60 years. Asked about paying people back, the mayor said that all residents had had a chance to appeal and that the city wasn't liable.
- **Later:** the city council approved help for homeowners over-assessed from 2009 to 2016: a $6 million discount program for a land bank home or side lot, first access to down payment aid, job places for their children, home repair where the law permits, and aid for small business owners. Cash or tax credits aren't in that list. The council president's office wrote in 2025 that it was seeking changes in state law to allow them.

## What the other side says
- The city's Law Department holds that a payment fund would be unlawful under the state constitution.
- The city says that it cut assessments from January 2014 on, that the State Tax Commission approved its work, and that there is no systemic over-assessment any more.
- The city says that in mass appraisal some values will always be wrong, and that owners can appeal.

## What speaks against a big reading
- **Nine in ten of the foreclosures had other causes,** by the authors' own estimate. They write that they can't rule out causes they didn't see.
- **The table by price group is from a draft of August 2016.** The printed paper of 2018 differs a little: for 2009 it gives 8.87 in place of 9.02 for the cheapest fifth, almost 18 times the limit in both.
- **Only homes that sold can be checked this way,** 6,211 in seven years.
- **Averages are pulled up by extreme cases.** The medians in the table are lower in most years, and still over the limit in all of them.
- **It got better.** In a study of 2024, 65 percent of the cheapest tenth of homes were over the limit, and most other homes weren't. The city denied in October 2022, before that study, that homes were still over-assessed. More in `LIMITS.md`.

## Sources
- Bernadette Atuahene and Timothy R. Hodge, "Stategraft", draft of August 26, 2016, tables 5 and 6 (printed in 91 Southern California Law Review 263, 2018)
- Bernadette Atuahene, "Predatory Cities", 108 California Law Review 107, February 2020, pp. 113, 140 and 141: https://www.californialawreview.org/s/Atuahene_Predatory-Cities-41.pdf
- Bernadette Atuahene and Christopher Berry, "Taxed Out", March 2018 (printed in 9 UC Irvine Law Review 847, 2019): https://harris.uchicago.edu/files/inline-files/Atuahene%20and%20Berry%20Mar2018.pdf
- Bernadette Atuahene, "A Theory of Stategraft", 98 New York University Law Review, April 2023: https://www.nyulawreview.org/wp-content/uploads/2023/04/98NYULRev1.pdf
- Constitution of Michigan of 1963, Article IX, Section 3: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Article-IX-3
- Detroit City Council, Office of the President, "Legislative Accomplishments", 2025: https://detroitmi.gov/sites/detroitmi.localhost/files/2025-09/Legislative%20Accomplishments%202025.pdf

All addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: 9.02 / 0.50 = 18.0 and 46,000 / 20,000 = 2.3.
