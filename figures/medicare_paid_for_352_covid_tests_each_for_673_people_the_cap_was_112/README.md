# Medicare capped free COVID tests at 112 a person and paid for at least 352 each for 673 people

**From April 4, 2022, to May 11, 2023, Medicare covered eight free home COVID tests a person in each calendar month, 112 at most over the whole program. For 673 people it paid claims for at least 352 tests each. Five providers were paid for tests for 481 of the 673.**

![Squares, one for each test: 112 tests, the most the cap allowed, beside at least 352 tests paid for each of 673 people](CARD.png)

| | Number |
|---|---|
| Cap in a calendar month | 8 tests |
| Calendar months | 14 |
| **Cap, whole program** | **112 tests** |
| Over the cap, at least | 240 tests |
| **Paid for each of the 673 people, at least** | **352 tests** |
| Times the cap, at least | 3.14 |
| People with tests paid to the same five providers | 481 of 673 (71%) |

The counts are those of the inspector general of the U.S. Department of Health and Human Services (HHS), who grouped all paid claims by person and month. 112 + 240 = 352 is our addition.

## How far people were over 112

| Tests over 112 | People | Percent |
|---|---|---|
| Up to 40 | 62,810 | 65.5 |
| 41 to 80 | 18,329 | 19.1 |
| 81 to 120 | 7,614 | 7.9 |
| 121 to 160 | 3,773 | 3.9 |
| 161 to 200 | 1,835 | 1.9 |
| 201 to 240 | 921 | 1.0 |
| Over 240 | **673** | 0.7 |
| All | 95,955 | 100 |

## How many regions paid for the same person in the same month

![Bars for the 3.26 million person-months over eight tests, by the number of Medicare regions that paid: 104,858 with one region, 2,213,266 with two, down to 2 with eleven](CARD_2.png)

| Regions that paid | Person-months over eight tests | Payments over the cap, up to |
|---|---|---|
| 1 | 104,858 | $9,741,035 |
| 2 | 2,213,266 | $210,797,888 |
| 3 | 626,823 | $121,830,256 |
| 4 | 205,859 | $61,193,580 |
| 5 | 70,772 | $28,988,544 |
| 6 | 25,821 | $13,744,950 |
| 7 | 8,489 | $5,595,726 |
| 8 | 2,062 | $1,622,416 |
| 9 | 293 | $265,781 |
| 10 | 23 | $22,121 |
| 11 | 2 | $2,070 |
| 12 | 0 | $0 |
| All | 3,258,268 | $453,804,367 |

A person-month is one person in one calendar month. In 3,153,410 of the 3,258,268 (97%), providers from at least two regions had been paid.

## What it means in plain words
Medicare pays its claims through contractors in 12 regions. Each contractor had been told to turn down tests over eight a month. The system had no nationwide check, so a contractor's check didn't cover what another region had paid for the same person.

Medicare put a nationwide check in place in August 2023. The free tests had ended on May 11, 2023. Providers could still send in claims for up to a year after the date of a test, so the check could still stop late claims. Medicare says that most claims had been sent in by then.

Across the whole program, Medicare may have paid up to $453,804,367 for 38,690,842 tests over the monthly cap. That sum is for everybody over the cap, not for the 673.

## What the other side says
Medicare's agency, CMS, answered in a letter of December 18, 2024. The emergency "forced the Agency to be flexible, and act quickly", it wrote. It had put all payments for these tests on hold on June 22, 2023, and suspended payments to about 150 providers. As of November 26, 2024, it had demanded over $412 million from 72 providers and suppliers and recouped funds from 49. Over $26 million was being held from 48 until investigations are completed, and 76 had been referred to law enforcement. The letter doesn't give the sum that came back.

The inspector general closed the recommendation as implemented on April 24, 2025.

## What speaks against a big reading
- **A person may never have ordered them.** Medicare's agency writes that it identified "a significant number of complaints from beneficiaries who received test kits they did not order" (p. 13). Its letter doesn't say whether any of the 673 were among them.
- **673 people are very few:** about 6 in 100,000 of the 11,830,292 people with a paid test.
- **Most people over 112 were over by little:** 65% of the 95,955 by 40 tests or fewer.
- **Most months stayed within the cap:** 24,311,293 of 27,569,561 person-months (88%).
- **"Potentially improper", "up to":** the report calls no single payment proven wrong, and it did not review providers' records.
- **A provider may not have known** that another one had already been paid for the same person.
- **Checks did exist.** They were regional, and the report says that they didn't always work within a region either.

More in `LIMITS.md`.

## Sources
- HHS Office of Inspector General, "Medicare Paid Claims That Were Not in Accordance With the Over-the-Counter COVID-19 Test Kits Demonstration Quantity Limitation" (A-06-23-06000), February 19, 2025; the letter of CMS is on pp. 13-15: https://oig.hhs.gov/documents/audit/10202/A-06-23-06000.pdf
- The report's page, with the closing of the recommendation: https://oig.hhs.gov/reports/all/2025/medicare-paid-claims-that-were-not-in-accordance-with-the-over-the-counter-covid-19-test-kits-demonstration-quantity-limitation/
- CMS, "Medicare Coverage of Over-the-Counter COVID-19 Tests: Frequently Asked Questions", April 4, 2022: https://www.cms.gov/files/document/4422-frequently-asked-questions-medicare-coverage-otc-covid-tests.pdf
- CMS, "OTC COVID-19 Tests" (Transmittal 12214), August 18, 2023: https://www.cms.gov/files/document/r12214otn.pdf

The numbers and passages taken out of them are in `sources/`, with the page of each. Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: 8 x 14 = 112, and 112 + 240 = 352 (pages 3 and 9 of the report).
