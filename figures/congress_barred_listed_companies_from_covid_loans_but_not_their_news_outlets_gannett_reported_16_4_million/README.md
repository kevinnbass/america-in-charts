# Congress gave the press its own door to the COVID loans

**On December 27, 2020, Congress shut companies with shares on a stock exchange out of new Paycheck Protection loans. The same law told the government not to consider whether the owner of an eligible news outlet was such a company. Gannett, the owner of USA TODAY, was on the New York Stock Exchange. It reported $16.4 million in these loans for some of its locations in 2021, all forgiven the same year. The government's loan files have 34 loans to newspaper companies through one bank in April and May 2021 that add up to $16,360,000.**

![The two rules in the words of the law: a company listed on an exchange "shall be ineligible", and for a news outlet "the Administrator shall not consider whether any affiliated entity [...] is an issuer"; below it $16.4 million, reported by Gannett for 2021](CARD.png)

## The words of the law

| Rule | Where | Words |
|---|---|---|
| The bar | section 342, 134 Stat. 2050 | "an entity that is an issuer, the securities of which are listed on an exchange registered as a national securities exchange [...] shall be ineligible to receive a covered loan under this paragraph" |
| The exception | section 317(c), 134 Stat. 2013 | "the Administrator shall not consider whether any affiliated entity, which for purposes of this subclause shall include any entity that owns or controls such business concern, is an issuer" |
| Size, counted by location | section 317(a), 134 Stat. 2012 | "not more than 500 employees, or the size standard established by the Administrator [...], per physical location" |
| The promise | section 317(a), 134 Stat. 2012 | "a good faith certification that proceeds of the loan will be used to support expenses at the component [...] that produces or distributes locally focused or emergency information" |

The Administrator is the head of the Small Business Administration, the agency that ran the loans. An issuer is a company that issues shares or other securities. All passages in full: `tables/3_words_of_the_rules.tsv`.

## The numbers

| | |
|---|---:|
| Loans for 2021 that Gannett reported | $16.4 million |
| Loans in the government's files that add up to it | 34 |
| Their sum | $16,360,000 |
| States | 26 |
| Smallest and largest | $77,500 and $3,137,500 |
| First and last approval | April 15 and May 7, 2021 |
| Forgiven, with interest | $16,416,341.10 |
| Most that one corporate group could get | $20,000,000 |

## The biggest newspaper loans, before and after

![Fourteen newspaper loans of $5 million and more: eight after December 27, 2020, six in April 2020](CARD_2.png)

| Borrower | Approved | Dollars | Forgiven, with interest |
|---|---|---:|---:|
| THE PHILADELPHIA INQUIRER LLC | 2021-02-10 | 10,000,000 | 10,076,986.3 |
| THE MCCLATCHY CO LLC | 2021-02-19 | 10,000,000 | 10,183,333.33 |
| ADVANCE LOCAL HOLDINGS CORP. | 2021-03-12 | 10,000,000 | 10,126,583.33 |
| LOS ANGELES TIMES COMMUNICATIONS LLC | 2021-03-17 | 10,000,000 | 10,226,849.32 |
| STAR TRIBUNE MEDIA COMPANY LLC | 2021-02-20 | 9,999,997 | 10,050,274.76 |
| SAN DIEGO UNION-TRIBUNE LLC THE | 2021-03-28 | 8,621,197 | 8,744,245.33 |
| PAXTON MEDIA GROUP LLC | 2021-02-24 | 7,855,883 | 7,539,838.38 |
| PG PUBLISHING CO | 2021-03-03 | 5,000,000 | 5,049,305.56 |
| NEWSDAY LLC | 2020-04-10 | 10,000,000 | 10,140,738.89 |
| SEATTLE TIMES COMPANY AND SUBSIDIARIES | 2020-04-12 | 9,999,589.49 | 10,126,250.96 |
| TIMES HOLDING COMPANY | 2020-04-08 | 8,529,600 | 8,628,875.07 |
| WOODWARD COMMUNICATIONS, INC. | 2020-04-08 | 6,500,000 | 6,613,438.36 |
| GFR MEDIA | 2020-04-11 | 6,394,500 | 6,469,102.5 |
| OAHU PUBLICATIONS, INC. | 2020-04-05 | 6,002,500 | 6,082,752.6 |

Eight came after the exception, $71,477,077 together. Six came before it, $47,426,189.49 together.

## What it means in plain words
In most cases the loan program counted a company together with its owner. For news outlets, Congress switched that off: workers were counted location by location, and an owner on the stock exchange didn't matter. The owner itself stayed shut out. Its outlets could apply.

In March 2021 the next Congress gave the same terms to news and periodical publishers that are only on the internet (Public Law 117-2, section 5001).

## What the other side says
- **Local news was in trouble.** Gannett's filing says that the loans were for locations "meaningfully affected by the COVID-19 pandemic". It reported a net loss of $135 million for 2021.
- **Others had special rules, too.** Hotels and restaurants could also count workers by location, under the first loan law of March 2020. The line about an owner on the stock exchange names only the news outlets.
- **There was a condition.** The borrower had to certify in good faith that the money would support local or emergency information.

## What speaks against a big reading
- **The loan files don't say which rule let a borrower in.** That a loan came after the exception doesn't prove that it needed it.
- **Big newspaper loans existed before the exception.** Newsday got $10 million on April 10, 2020.
- **The bar was new as well.** It applied from December 27, 2020, not to the loans of the spring.
- **$16.4 million is small** beside Gannett's operating costs, and below the cap for one corporate group.
- **That the 34 loans are Gannett's is a match** by names, bank, dates and sum, explained in `LIMITS.md`.

## Sources
- Public Law 116-260, December 27, 2020, division N, sections 317 and 342: https://www.govinfo.gov/content/pkg/PLAW-116publ260/pdf/PLAW-116publ260.pdf
- Public Law 117-2, March 11, 2021, section 5001: https://www.govinfo.gov/content/pkg/PLAW-117publ2/pdf/PLAW-117publ2.pdf
- Small Business Administration and Treasury, rules of January 14, 2021, 86 FR 3692 and 3712: https://www.govinfo.gov/content/pkg/FR-2021-01-14/pdf/FR-2021-01-14.pdf
- Small Business Administration, "Paycheck Protection Program (PPP) FOIA", files of September 30, 2024: https://data.sba.gov/dataset/ppp-foia
- Gannett Co., Inc., Form 10-K for 2021, filing 0001579684-22-000010, in the data of the Securities and Exchange Commission: https://www.sec.gov/files/dera/data/financial-statement-notes-data-sets/2022q1_notes.zip

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open the loan file of $150,000 and more, take industry code 511110, lender HSBC and approvals in 2021. That gives 24 loans, $15,255,000. The other ten are in the files of loans up to $150,000.
