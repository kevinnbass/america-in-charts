# Auditors drew 200 monthly records of Medicaid autism therapy. All 200 had improper or potentially improper payments

**Federal auditors drew 100 monthly records of children's autism therapy paid by Indiana's Medicaid and 100 paid by Colorado's. Every one of the 200 had at least one payment that was improper or potentially improper. In 190 of them at least one payment was improper outright. The audits are by the Office of Inspector General of the U.S. Department of Health and Human Services, December 2024 and February 2026.**

![Bars: of 200 records, 200 had an improper or potentially improper payment, 194 had notes that did not fully describe the therapy, 190 had a payment found improper outright, 188 broke the documentation rules, 173 had possible meal, break or nap time billed as therapy, 149 play, schoolwork or care that may not be covered, 104 possible group activity billed as one-on-one, 44 staff without the appropriate credentials, 43 missing session notes, 29 no documented evaluation or referral](CARD.png)

[The card in words](ALT.txt) · [the table behind it](tables/1_findings.tsv) · [all 200 records, one row each](sources/appendix_d.tsv) · [what this page does not show](LIMITS.md)

## The findings, state by state
| Finding | Indiana, of 100 | Colorado, of 100 | Both, of 200 | The auditors call it |
|---|---|---|---|---|
| Any improper or potentially improper payment | 100 | 100 | 200 | one or the other |
| Notes did not fully describe the therapy | 98 | 96 | 194 | potentially improper |
| At least one payment found improper outright | 97 | 93 | 190 | improper |
| Notes or visit records broke the documentation rules | 95 | 93 | 188 | improper |
| Possible meal, break or nap time billed as therapy | 97 | 76 | 173 | potentially improper |
| Play, schoolwork or care that may not be covered | 61 | 88 | 149 | potentially improper |
| Possible group activity billed as one-on-one | 37 | 67 | 104 | potentially improper |
| Staff without the appropriate credentials | 26 | 18 | 44 | improper |
| Session notes missing for one or more days | 17 | 26 | 43 | improper |
| Required diagnostic evaluation or referral not documented | 22 | 7 | 29 | improper |

One record can have several findings. Adding the two states together is our sum.

## The money in the 200 records
| | Paid | Improper | Potentially improper | In order |
|---|---|---|---|---|
| Indiana | $967,294 | $433,472 | $530,962 | $2,860 |
| Colorado | $610,933 | $189,608 | $420,463 | $862 |

Improper outright was 45 percent of the dollars in Indiana's records and 31 percent in Colorado's. The auditors left the potentially improper part to the states to settle.

From the records they estimated what the states had paid:

| | Months audited | Medicaid payments audited | Improper, at least | Potentially improper, estimate |
|---|---|---|---|---|
| Indiana | 2019 and 2020 | $151.1 million | $56.5 million | $76.7 million |
| Colorado | 2022 and 2023 | $289.5 million | $77.8 million | $207.4 million |

## What it means in plain words
- **The therapy** is applied behavior analysis, a common treatment for the symptoms of autism.
- **A record** is what Medicaid paid for one child in one month. The auditors call it an enrollee-month.
- **Improper** means that a payment broke a federal or state rule. **Potentially improper** means that the notes were too thin or too unreliable to tell.
- **An example from Indiana:** on one day "the child took a 45-minute nap (3 units), which was not deducted from the time billed" (page 12).

## What the other side says
- **Indiana** neither agreed nor disagreed with the auditors. It listed steps that it has taken and plans to take.
- **Colorado** disagreed that it should refund $42.6 million to the federal government. It said that it can't validate the sample or the estimate, and that it can't assess whether certain findings invalidate a payment. The auditors answered: "we maintain that our findings and recommendations are valid" (page 26).

## What speaks against a big reading
- **Most outright findings are about documentation.** 188 of the 200 records broke documentation rules. In 123 of the 190 with an improper payment, that was the only outright finding (our count).
- **One bad line is enough.** A record counts when a single payment in it was improper or potentially improper. 17 of Indiana's records and 9 of Colorado's also had a payment that was in order.
- **The auditors did not judge the need for the therapy.** "We did not conduct a medical review to determine whether ABA was medically necessary" (Colorado, page 8; Indiana, page 6, says the same).
- **Colorado pays for this therapy for other diagnoses, too.** "Most children who receive ABA in Colorado have an autism diagnosis" (page 1).

What this page does not show: [LIMITS.md](LIMITS.md).

## Sources
- HHS Office of Inspector General, Indiana Made at Least $56 Million in Improper Fee-for-Service Medicaid Payments for Applied Behavior Analysis Provided to Children Diagnosed With Autism, A-09-22-02002, December 2024: https://oig.hhs.gov/documents/audit/10123/A-09-22-02002.pdf
- HHS Office of Inspector General, Colorado Made at Least $77.8 Million in Improper Fee-for-Service Medicaid Payments for Applied Behavior Analysis Provided to Children, A-09-24-02004, February 2026: https://oig.hhs.gov/documents/audit/11493/A-09-24-02004.pdf

Both were opened on January 2, 2027. Checksums: [sources.tsv](sources.tsv). The sentences behind the page, word for word with their pages: [sources/passages.tsv](sources/passages.tsv).

## How to check
```
python3 -IB build/count.py --check
python3 -IB build/draw.py OUT.png
sha256sum -c MANIFEST.sha256
```
The first line counts every finding twice, from the auditors' sentences and from the marks in Appendix D, record by record. The second draws the card again and compares it with the one here, pixel for pixel (needs Pillow). `python3 -IB build/read_audits.py INDIANA.pdf COLORADO.pdf FOLDER` reads Appendix D out of the two reports again and looks up every sentence on its page (needs pdftotext).
