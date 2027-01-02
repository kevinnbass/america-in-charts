# The VA told a veteran he was fine, then put a $210,000 debt on him

**The Department of Veterans Affairs (VA) overpaid one veteran for almost seven years after a temporary 100 percent disability rating should have ended in 2011. He or his representative contacted the VA about the rating at least 21 times. In 2014, 2017, 2019 and 2020 VA offices confirmed the rating or told him that he wouldn't have to pay. On October 19, 2020, the VA created a debt of almost $210,000. It planned to keep his whole monthly check, over $1,100, until the debt was paid. The debt was erased on April 30, 2021, eight days after the VA's inspector general contacted the VA.**

![The title of the inspector general's memo with the words "VA Errors Created a $210,000 Debt" marked, and under it the memo's sentence on the letter which told the veteran that the overpayment would be waived](CARD.png)

![What VA offices told the veteran in 2014, 2017, 2019 and 2020, the debt of October 19, 2020, and the plan for his check](CARD_2.png)

## What happened, by the memo

| When | Who | What | Page |
|---|---|---|---|
| August 2011 | New Orleans office | A temporary 100 percent rating is paid. Before it he was at 20 percent, 10 of them for a mental illness tied to his service | 2 |
| December 2011 | VA | The full rating should have ended. It stayed for almost seven years | 2 |
| 2012 to 2014 | the veteran or his representative | At least 21 contacts about the rating, "over about the next two years" | 5 |
| February and September 2013 | the veteran | Asks if the rating is valid, then if it is permanent | 5 |
| May and July 2014 | St. Petersburg office | Answers a member of Congress that he has a 100 percent rating | 5 |
| December 2017 | Atlanta and Waco offices | Propose to lower the rating and tell him that he won't be responsible for any overpayment | 5 |
| May 2018 | St. Petersburg office | Ends the full rating from August 2018; new rating 60 percent | 2 |
| July 2019 | Winston-Salem office | Tells him that any debt would be waived | 5 |
| April and July 2020 | Houston office | Tells him that any debt would be waived | 5 |
| October 19, 2020 | Louisville office | Creates the debt of almost $210,000 | 5 |
| October 20, 2020 | Louisville office | The letter to him says that the overpayment "would be waived" | 5 |
| found in April 2021 | VA | The plan: keep his whole monthly check, over $1,100, until the debt is paid | 1 |
| April 22, 2021 | inspector general | The review team contacts the VA | 5 |
| April 23, 2021 | Compensation Service | New decision: the VA's error, the debt is waived | 5 |
| April 30, 2021 | VA | The debt is gone from the system | 5 |

The Compensation Service is the part of the VA that runs disability pay. The same rows with the memo's exact words: `tables/timeline.tsv`.

## What it means

**How long it would have taken.** $210,000 divided by $1,100 a month is 190.9 months, 15.9 years. That is our division, not the memo's. His check was "over" $1,100, the debt "almost" $210,000, and checks change with the years, so read it as a size.

**His own messages were used against him.** The Louisville office first decided that the overpayment was the VA's error and not the veteran's fault. The Compensation Service sent the case back and stated that he knew he wasn't entitled to the full rating. It pointed to a letter of September 2011, and to the fact that he or his representative had "notified VA numerous times that he was still receiving benefits at the 100 percent rate". Louisville then decided that he had known, and created the debt (p. 4 and 5).

**The inspector general disagreed.** He knew at first that the full rating was temporary. But "subsequent developments led him to reasonably believe he was entitled to the continued 100 percent evaluation" (p. 5).

**The VA's rule.** "Veterans are not responsible for repaying overpayments that are found to be the result of administrative errors" (p. 4). The memo cites 38 U.S.C. 5112(b)(10) and the VA's manual.

**He had also been rated too low.** A senior VA reviewer confirmed that 10 percent for the mental illness "appeared to be a gross underevaluation" (p. 3). With a right rating the overpayment "would have been reduced or the debt possibly eliminated" (p. 4).

## What the other side says

The VA found no issue with the memo and said that it "is taking steps to ensure this type of error does not happen in the future" (p. 7).

## What speaks against a big reading

- **It is one case.** The memo says: "No system-level problems were identified that warranted a formal recommendation at this time" (p. 1, note 3).
- **The same inspector general later looked at the whole country.** Its report of July 28, 2022 estimates from a sample of 75 that errors occurred in about 2,400 of 3,000 awards of 2020 in which a lowered rating made a debt. The wrong debts came to about $13.4 million. The awards were picked for a higher risk of errors, and the report says that they "do not represent VBA's overall accuracy rates" (p. ii; VBA is the VA's benefits administration).
- **He knew at first** that the full rating was meant to end in November 2011.
- **The letter told him that he wouldn't have to pay.** The plan to keep his check stood beside it. The memo doesn't say that any check was kept.
- **The debt was erased.** It was on the books for a little over six months.

## An older case of the same kind

The Government Accountability Office wrote in 2006 that almost 900 wounded soldiers had military debts of about $1.2 million as of September 30, 2005; of the $1.5 million owed by wounded and fallen soldiers together, almost $959,000 had been written off, waived or cancelled by then (GAO-06-494, pp. 3 and 4).

## Files and how to check

- `tables/timeline.tsv` and `tables/numbers.tsv`: every date and number.
- `sources/quotations.tsv`: 30 short quotations with page; the tables are made from it. `sources/memo_title_page_1.png`: the title, cut out of the memo's first page.
- `sources.tsv`: address, day and sha256 of the three reports.
- `python3 build/count.py --check` makes the tables again and stops on a change. With `memo=FILE review=FILE gao=FILE` it also looks up each quotation in the texts of the reports (`pdftotext -layout`).
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. VA Office of Inspector General, "Successive VA Errors Created a $210,000 Debt for a Veteran with a "Service-Connected Mental Illness"", memo 21-02447-05, November 4, 2021: https://www.vaoig.gov/sites/default/files/reports/2021-11/VAOIG-21-02447-05.pdf
2. VA Office of Inspector General, "VBA Improperly Created Debts When Reducing Veterans' Disability Levels", report 21-01351-151, July 28, 2022: https://www.vaoig.gov/sites/default/files/reports/2022-07/VAOIG-21-01351-151.pdf
3. Government Accountability Office, GAO-06-494, April 27, 2006: https://www.govinfo.gov/content/pkg/GAOREPORTS-GAO-06-494/pdf/GAOREPORTS-GAO-06-494.pdf
