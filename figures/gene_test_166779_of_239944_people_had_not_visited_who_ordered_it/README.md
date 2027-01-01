# 166,779 of 239,944 people had not visited the provider who ordered their $2,000 gene test

**From 2018 through 2021 one gene test was billed to Medicare for 239,944 people. 166,779 of them, 69.5%, had not visited the provider who ordered it in the year before the test.**

![Of 239,944 people, 166,779 had no visit to the ordering provider in the year before the test, 26,306 had a visit that year but fewer than two in six months, and 46,859 had two or more visits in six months](CARD.png)

| Visits to the provider who ordered the test | People | Share |
|---|---|---|
| No visit in the year before the test | 166,779 | 69.5% |
| A visit in that year, but fewer than two in the six months before | 26,306 | 11.0% |
| Two or more visits in the six months before | 46,859 | 19.5% |
| All | 239,944 | 100% |

The federal auditors print 239,944 people, 193,085 without an "established relationship" (fewer than two visits in six months) and 166,779 without a visit in the year. The two smaller groups are subtraction.

## What it means
Medicare covers a laboratory test only if the provider who orders it is treating the patient for a specific medical problem and uses the result to manage that problem. For seven in ten people with this test, the claims show no visit to that provider in the year before.

The test has the billing code 81408. In 2021 Medicare's price for it was $2,000, the highest in its group of gene tests. Most of the examples of diseases listed for the code are rare and show up in childhood, such as Duchenne muscular dystrophy. Most people on Medicare are 65 or older.

## What the claims gave as the reason
![The ten main diagnoses by share of payments: high blood pressure 24.3 percent, the next one 4.2 percent](CARD_2.png)

High blood pressure was the main diagnosis on more of these claims than any other.

| Main diagnosis | Code | Share of payments, 2018 to 2021 |
|---|---|---|
| High blood pressure | I10 | 24.3% |
| Breast cancer in the family | Z803 | 4.2% |
| Breast cancer in the past | Z853 | 4.1% |
| Digestive cancer in the family | Z800 | 3.9% |
| High cholesterol | E7800 | 2.6% |
| Genetic risk of another cancer | Z1509 | 2.6% |
| Prostate cancer in the past | Z8546 | 2.1% |
| High blood fats, unspecified | E785 | 1.8% |
| Heart muscle disease | I429 | 1.7% |
| Narrowed heart arteries | I2510 | 1.3% |

The other 2,669 diagnosis codes together make up 51%. Officials of Medicare's contractors told the auditors that the test is not reasonable and necessary in connection with high blood pressure.

## How it ended
Medicare pays through private contractors. Two of the seven made 97% of the payments for this code, and for almost the whole period their guidance set no limit on the diagnosis. In the last two months of 2021 both limited the code, and by December 31, 2021 there were no longer payments for it. The auditors called the issues corrected.

## A separate case: the laboratory owner
The audit does not name this case, and the case is not part of its numbers. In its report of November 30, 2026 the same inspector general wrote that the owner of two laboratories was convicted and sentenced to 13 years in prison "for his role in a $359 million scheme to bill Medicare for medically unnecessary genetic tests that were induced by kickbacks". Call centers and telemedicine doctors were used to get DNA samples and signed orders. On the providers used for the orders it says that they "were not the beneficiaries' treating physicians and did not use the genetic testing results to treat the beneficiaries".

## What the other side says
Medicare's agency answered the audit on May 23, 2023. It pointed out that the auditors used claims alone and did no medical review, that the claims are "at risk of improper payment and are not confirmed overpayments", that it had itself flagged the code through its reports on gene tests, which it has run since 2018, and that it told the two contractors, which then wrote new guidance.

## What speaks against a big reading
- No visit in the claims is not proof that a test was unneeded. The auditors judged no medical record.
- It is one billing code, not all gene tests, and the payments for it had stopped by the end of 2021.
- A laboratory may bill the code more than once for one person, for different genes. 239,944 is people, and the tests were 450,795.
- All three recommendations of the audit are closed as implemented, the last on August 28, 2026.
- More in `LIMITS.md`.

## If somebody offers a free cheek swab
The inspector general's words, in a fraud alert last updated September 27, 2019: "If a genetic testing kit is mailed to you, don't accept it unless it was ordered by your physician. Refuse the delivery or return it to the sender." And: "A physician that you know and trust should assess your condition and approve any requests for genetic testing."

## Sources
- **The audit:** HHS Office of Inspector General, A-09-22-03010, June 21, 2023. People and visits p. 8, totals p. 14, the rule pp. 4 and 7, price p. 4, diagnoses pp. 8-9, contractors pp. 11-12, Medicare's answer pp. 21-22: https://oig.hhs.gov/documents/audit/9659/A-09-22-03010-Complete%20Report.pdf
- **The separate case:** HHS Office of Inspector General, Fall 2026 Semiannual Report to Congress, November 30, 2026, p. 13: https://oig.hhs.gov/documents/sar/11994/Fall_2026_SAR.pdf
- **The warning:** HHS Office of Inspector General, Fraud Alert: Genetic Testing Scam: https://oig.hhs.gov/fraud/consumer-alerts/fraud-alert-genetic-testing-scam/

Every address, day and checksum: `sources.tsv`. The passages word for word with their pages: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` takes the numbers out of the passages in `sources/` again and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open the audit at p. 8 for the people and at p. 9 for the diagnoses.
