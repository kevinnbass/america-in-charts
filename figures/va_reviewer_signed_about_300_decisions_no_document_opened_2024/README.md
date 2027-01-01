# About 300 VA disability decisions signed with no document opened, January to June 2024

**From January 1 to June 30, 2024, one senior reviewer in the Philadelphia regional office of the Department of Veterans Affairs (VA) signed off on 15,599 disability decisions. Before about 300 of them, VA records showed that the reviewer opened no document in the veteran's electronic claims folder. Of 32 decisions that the VA's inspector general drew at random from the 15,599, 27 had at least one mistake.**

![About 300 disability decisions signed with no document opened, with the sentence of the inspector general's report](CARD.png)

| January 1 to June 30, 2024 | Number | Page of the report |
|---|---|---|
| Decisions signed by this one reviewer | 15,599 | 40 |
| Of these, no document opened before signing | about 300 | 7 |
| Documents opened in the six months | about 17,700 | 7 |
| Of these, written summaries of the decision | about 91% | 7 |
| Of these, claim applications | 28 | 7 |
| Of these, military separation documents | 6 | 7 |
| Of these, power of attorney forms | 4 | 7 |

The same numbers: `tables/1_decisions_signed_january_to_june_2024.tsv`.

## What it means in plain words
- **Other staff decide the claim.** They rate the disability and write the explanation. Then somebody prepares the award and the letter.
- **The senior reviewer is the last check.** Their signature releases the decision and any payment. They have to verify things such as who signed the application, the date of the claim, and that every benefit the veteran claimed was answered (page 2).
- **The application, the military separation document and the power of attorney** hold that information (page 7). The written summary generally doesn't.
- **A decision can be a yes or a no.** Nothing here counts refused veterans.

## Graded twice
![The VA's own quality score was 97 percent, the inspector general's sample had at least one mistake in 27 of 32 decisions](CARD_2.png)

| The sample of 32 decisions | Number | Page |
|---|---|---|
| Drawn at random | 32 | 40 |
| Only the written summary opened | 31 | 14 |
| No document opened | 1 | 14 |
| At least one mistake | 27 | 14 |
| No mistake | 5 | 14 |
| Wrong payment, too much or too little | 4 | 42 |
| Projected to all 15,599: at least one mistake | 13,162 (84%) | 42 |
| 90 percent confidence interval | 11,437 to 14,886 (73% to 95%) | 42 |
| Wrong payments, lower limit | $2,160,514 | 42 |

The VA's own quality score for the reviewer was about 96.9% for fiscal years 2023 and 2024. It rested on a check of less than 1% of the work (page 22).

## Time and volume

| Fiscal year | Minutes per sign-off, this reviewer | Minutes, other senior reviewers nationwide | Claims signed, this reviewer | Average of the others nationwide |
|---|---|---|---|---|
| 2022 | 6.3 | 21.7 | 17,448 | 1,222 |
| 2023 | 3.6 | 20.9 | 39,638 | 1,509 |
| 2024 | 4.2 | 20.8 | 28,225 | 1,801 |
| All three | 4.7 | 21.1 | 85,311 | 4,532 |

These are the VA's own data (page 8). The inspector general didn't verify them (pages 38 and 39).

## What was said in October 2023
On October 20, 2023, the director of the VA's Northeast District wrote to the head of the Philadelphia office, about hundreds of sign-offs a day: "it is not physically possible to do that many authorizations and perform the real functions of the job." The head of the office agreed and had it looked into (page 10). Around that month the office set a limit of eight to 10 sign-offs an hour. The reviewer didn't always stay within it (page 18).

## What the other side says
- **Simple claims.** The head of the office said that the reviewer mostly had claims with one to three conditions. In the six months, about 55% had three or fewer (page 10).
- **Claims checked beforehand.** The head of the office said that a supervisor had screened them. The supervisor said that not every claim was screened (pages 10 and 11).
- **Two claims at a time.** That was the office's explanation for sign-offs seconds apart (page 12). On October 27, 2023, the head of the office wrote that the reviewer "is not doing anything wrong and no regulation or law has been broken." (page 14).
- **Not their job to rate.** The Veterans Benefits Administration, the part of the VA that pays benefits, answered that "senior VSRs are not trained in disability evaluations" (page 45). VSR means veterans service representative.
- **An estimate.** It also said of the $2.2 million: "This estimate is based on highly variable data." (page 45).
- **It agreed.** It concurred with the findings and with both recommendations, and had begun to review a list of 29 claims in April 2025 (page 45). Both recommendations were closed as implemented on August 6, 2026.

## What speaks against a big reading
- **One reviewer in one office.** The Philadelphia office had 41 to 45 other senior reviewers in those years (page 8). The report says nothing of this kind about them.
- **No document opened isn't a wrong decision.** The report doesn't say how many of the about 300 had a mistake. One of them was in the sample, and it had one.
- **Mistakes of very different weight.** Over half of the sampled decisions had a procedural one, such as information not updated in the computer system, which doesn't directly affect benefits (page 16). Four had a wrong payment.
- **A small sample.** With 32 decisions, the 84% could be anywhere from 73% to 95%.

More in `LIMITS.md`.

## Sources
- VA Office of Inspector General, "Inadequate Oversight Allowed a Senior Benefits Representative to Inaccurately Authorize Thousands of Decisions", report 24-03608-203, September 29, 2025: https://vaoig.gov/sites/default/files/reports/2025-09/vaoig-24-03608-203-final_0.pdf
- The web page of the report, with the status of both recommendations: https://vaoig.gov/reports/review/inadequate-oversight-allowed-senior-benefits-representative-inaccurately-authorize

Addresses, days and checksums: `sources.tsv`. The passages used here, word for word with the page: `sources/report_passages.tsv`.

## How to check
`python3 build/count.py --check` counts everything again from `sources/` and stops on any changed number. With `report=FILE`, the text of the report saved with `pdftotext -layout`, it also compares every passage with its page. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
