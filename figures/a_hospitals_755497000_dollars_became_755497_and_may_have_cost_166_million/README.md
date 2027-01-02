# Three zeros went missing, and it may have cost $166 million

**In the COVID years a federal contractor counted a hospital's income of $755,497,000 as $755,497. The hospital may have been paid $166,030,734 too much. At a second hospital a typo had been found and corrected, and the agency used the wrong number anyway: $88,417,812 instead of $888,417,812, a potential overpayment of $137,637,092. Both cases stand in a report of October 29, 2026, by the inspector general of the Department of Health and Human Services. In the agency's own table the sum for the two hospitals is the same, $303,667,826.24, also after returned money is taken off.**

![A hospital's income of $755,497,000 above the same income as a federal contractor counted it, $755,497, with three empty boxes where the zeros are missing](CARD.png)

## The cases

| When | Who | It should have been | It was taken as | What it came to |
|---|---|---|---|---|
| Paid from November 2020 to March 2023 | Health Resources and Services Administration (HRSA), hospital 1 | $755,497,000 | $755,497 | $166,030,734, potential overpayment |
| Paid from November 2020 to March 2023 | HRSA, hospital 2 | $888,417,812 | $88,417,812 | $137,637,092, potential overpayment |
| May 5, 2017 | Internal Revenue Service | a refund of $3,463 | a check for $491,104.01 | $210,000 came back and $277,641.01 didn't; judgment of $448,654.74 with interest, April 15, 2025 |
| July 2009 to June 2012 | Medicare, paid by its contractor | code C9272, a drug for weak bones | code C9274, rattlesnake antivenom | $125,559 paid instead of $696 |
| 2014 | Department of Education, online form for student aid | $5,000.19 | $500,019 | 182,155 applications run through the computer again on July 21, 2014 |
| 1999 | NASA, Mars Climate Orbiter | newton-seconds | pound-seconds | the spacecraft; it and a lander had cost $235.9 million, launch vehicles not included |

The sums come from different papers, years and kinds of mistake. Only the two hospitals belong together, and the report adds them up itself: $303,667,826.

![The second hospital's income as corrected, $888,417,812, above the number that the agency used, $88,417,812, with the missing 8 marked](CARD_2.png)

## And when you make the mistake

| IRS math error notices, fiscal year 2025 | Number |
|---|---|
| For returns of tax year 2024 | 951,789 |
| For returns of tax year 2023 and earlier | 488,539 |
| Together | 1,440,328 |

A notice that raises your tax leaves you 60 days to ask that it be taken back (26 U.S. Code 6213(b)(2)). The IRS says to pay by the date on the notice "to avoid additional penalties and interest". Since November 26, 2026, a law of November 25, 2025, makes the IRS name the line with the mistake.

## What it means in plain words

The relief was figured from lost income. An income that is a thousand times too small looks like a huge loss. Somebody had noticed wrong numbers in both applications. One wrong number was used all the same, and one correction was ignored.

## What the other side says

- **HRSA** neither agreed nor disagreed with the recommendations. It wrote that the auditors had made one error and had rounded too early in 10 cases. For the two hospitals its own recalculation shows the same sum. It gave its figures "irrespective of agreement with OIG conclusions".
- HRSA said that it had received more than 100,000 applications and had to build an efficient process for emergency payments.
- HRSA will review the cases and seek repayment "as appropriate", "pending available resources".
- **The inspector general** lowered the total from $982,942,270 in the draft to $657,938,721, after HRSA showed that some money had come back before the audit.

## What speaks against a big reading

- **"Potential" overpayment is the report's word.** HRSA hasn't decided on repayment.
- **The wrong numbers stood in the hospitals' own applications.** The report faults the review and the payment, and it names no hospital and no contractor.
- **These are single cases.** They give no rate of mistakes. The same sample also had 26 providers who may have been paid too little, $131,319,346 in all.
- **Somebody outside made the first mistake in two more cases:** whoever billed Medicare used the wrong code, and the students typed cents where the form asked for whole dollars.
- **Math error notices aren't all about typos**, and the IRS table doesn't say how many of them asked for more money.

More in `LIMITS.md`.

## Sources

- HHS Office of Inspector General, report A-09-23-01006, October 29, 2026: https://oig.hhs.gov/documents/audit/11967/A-09-23-01006.pdf
- IRS Data Book, 2025, Table 3-9: https://www.irs.gov/pub/irs-pdf/p55b.pdf and 26 U.S. Code 6213: https://www.law.cornell.edu/uscode/text/26/6213
- The refund: Ninth Circuit, September 12, 2024, and the District of Arizona, April 15, 2025; Medicare: report A-09-13-02009, January 2014; student aid: Federal Student Aid, July 18 and September 4, 2014; NASA: the mishap board, March 13, 2000, and the press kit of September 1999. All addresses are in `sources.tsv`.

## Files and how to check

- `tables/mistakes.tsv`, `tables/irs_notices.tsv`, `tables/hrsa_answer.tsv`: every number above.
- `sources/passages.tsv`: the passages word for word, with page and address. `sources.tsv`: the papers with their fingerprints.
- `python3 build/count.py --check` makes the tables again and stops on a changed digit. `python3 build/draw.py` draws both cards (needs Pillow).
