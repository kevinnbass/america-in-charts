# Social Security denied a child over murder allegations its files didn't support

**In August 2021, somebody applied for survivor's benefits for an 8-year-old on the work record of the child's dead mother. A Social Security employee denied the claim over "allegations the child murdered the mother". The child was 6 when the mother died. Social Security's inspector general found that the agency's system "contained no evidence supporting the allegation of the child's involvement" and that the employee should have allowed the benefits.**

![The passage on page 4 of the inspector general's report, with the child's age, 6, in large type](CARD.png)

## The child's claim

| What the report says | |
|---|---|
| Age when the claim was filed, August 2021 | 8 |
| Age when the mother died | 6 |
| Staff should assume no involvement, absent evidence to the contrary | under 11 |
| Projected underpayment, August 2021 through July 2031 | about $94,000 |

Survivor's benefits are monthly payments on the work record of a parent who has died. The $94,000 is a projection up to the month before the child turns 18. The report doesn't say in which year's dollars it is.

The passage is on page 4 of the report: `sources/audit_page_4.png`.

## What the rules say

- **The federal rule.** Somebody who killed a worker can't collect on that worker's record. It applies to a person "convicted of a felony or an act in the nature of a felony of intentionally causing that person's death". For somebody in the juvenile justice system, it asks that they "were found by a court of competent jurisdiction to have intentionally caused that person's death" (20 CFR 404.305(b)).
- **Children under 11.** "Absent evidence to the contrary, assume that a claimant younger than age 11 at the time of the death was not involved in the homicide." (Staff manual, GN 00304.075, section A.)
- **Suspects.** "Do not delay entitlement based on a grand jury indictment or any other official act by law enforcement agencies only charging the claimant in the homicide of the number holder (NH)." (Staff manual, GN 00304.080, section A. The number holder is the worker who died.)

Both manual pages are the August 2023 editions. The inspector general judged the claim by the first of them.

## 100 denied claims, drawn at random

![100 squares: 50 claims denied correctly, 38 that couldn't be settled, 12 denied wrongly](CARD_2.png)

| Result | Claims |
|---|---|
| Denied correctly | 50 |
| Denied wrongly | 12 |
| Couldn't be determined | 38 |

These 100 came from 75,424 claims that had been denied and were still not approved in July 2023. This child's claim is one of the 12. Six of the 12 children were underpaid. The other six were not, for example because the family already got the most that can be paid on one record. In the 38, staff had not completed all the steps that policy requires.

## The estimate for all such claims

| Group | Claims | Wrong in the sample | Estimated wrong | 90 percent limits |
|---|---|---|---|---|
| Denied first, approved by July 2023 | 21,533 | 72 of 100 | 15,504 | 13,717 to 17,074 |
| Not approved as of July 2023 | 75,424 | 12 of 100 | 9,051 | 7,488 to 10,613 |
| Both | 96,957 | | 24,555 | |

The claims were filed from January 2019 through July 2023. Denials based on a finding that the child was not disabled are not in them. In the first group the auditors counted a denial as wrong when an appeal or a new, similar claim succeeded later.

## What it means
A child was refused money over an accusation that the agency's own records did not support, although its policy says to assume the opposite for a child that young. The auditors picked the claim at random. They were not looking for a case like it.

## What the other side says
- Social Security answered on September 19, 2025: "We agree with the recommendations."
- It agreed to review and correct, as appropriate, 48 of the 100 claims: 10 of the 12 wrong ones and the 38 open ones. The other two wrong ones had been approved already.
- As of January 29, 2026, it reported that the review was under way and that it was weighing a computer alert that reminds staff what to document before a denial.
- By the fall of 2026, the inspector general's list of open recommendations had only the second one left: controls to prevent new errors.

## What speaks against a big reading
- **One case.** The report describes no other claim denied over a homicide. The 24,555 are denials for many different reasons.
- **"No evidence" is about the agency's system.** The report doesn't say what police, a court or anybody else had.
- **Half of the 100 denials were right.**
- **The $94,000 is a projection, not a sum already due.** The report doesn't say if the child was paid later.
- **The report doesn't know why.** "We could not determine why employees did not develop and adjudicate these claims as policy required."

More in `LIMITS.md`.

## Sources
1. Social Security Administration, Office of the Inspector General, "Denied Child's Insurance Benefit Claims", September 29, 2025: https://oig.ssa.gov/~assets/uploads/032317.pdf
2. 20 CFR 404.305, "When you may not be entitled to benefits": https://www.law.cornell.edu/cfr/text/20/404.305
3. Staff manual, GN 00304.075, "Determining if Homicide is an Issue", August 4, 2023: https://secure.ssa.gov/poms.nsf/lnx/0200304075
4. Staff manual, GN 00304.080, "Payment of Benefits if Homicide is an Issue", August 11, 2023: https://secure.ssa.gov/poms.nsf/lnx/0200304080
5. Inspector general, recommendations not implemented as of January 29, 2026, page 8: https://oig.ssa.gov/~assets/uploads/002612.pdf
6. Inspector general, "Semiannual Report to Congress", fall 2026, pages 44 and 45: https://oig.ssa.gov/~assets/semiannual/2026-fall-sar.pdf

Every address, day and checksum: `sources.tsv`.

## How to check
Read page 4 of the report. `python3 build/count.py --check` makes the tables again from the passages in `sources/` and stops on any changed number; it needs Python alone. With `audit=FILE` it also compares the passages with a text of the report that you saved yourself (`pdftotext -layout`). `python3 build/draw.py` draws the cards (needs Pillow).
