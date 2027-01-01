# The VA paid about $11.2 million for suicide hotline backup that the contractor did not provide

**From mid-July 2022 through June 2023, the Department of Veterans Affairs (VA) paid about $11.2 million for backup call responders for the Veterans Crisis Line, and its inspector general found that the contractor did not provide that service. In those months two calls were sent to the hired backup, both in August 2022, and a VA data director said that they were probably not answered. Ending the backup part of the contract added a settlement of $677,575.**

![Page 6 of the report: "From mid-July 2022 through June 2023, VA paid about $11.2 million for call responder backup services the contractor did not provide." Two calls were sent to that backup](CARD.png)

## The money

| What | Amount | Page |
|---|---:|---|
| Whole contract of April 2019: backup, call routing and online chat, one year and four optional years | $32.5 million | 1 |
| Part of it for the backup responders | about $20.5 million (63%) | 1-2 |
| Paid by the end of April 2023 for backup not received | about $9.2 million | 11 |
| Paid in all for backup not provided, mid-July 2022 through June 2023 | about $11.2 million | 6, 17 |
| Settlement for ending the backup part | $677,575 | 11 |
| Both together | about $11.9 million | 11 |
| All 13 backup invoices, dated July 2022 through June 2023 | about $11.5 million | 15 |

The $11.5 million includes the first half of July 2022, which the inspector general did not question. The settlement isn't part of the questioned $11,200,000 either.

## The calls sent to the hired backup

| When | Calls | Page |
|---|---:|---|
| July 9, 2022, under the old subcontractor | 4 | 10 |
| August 2022, under the new subcontractor | 2 | 10 |
| The rest of mid-July 2022 through June 2023 | 0 | 10 |

## Who knew what, and when

![Page 8 on the meeting of November 2, 2022, and page 11 on April 5, 2023, when the contract was continued; about $9.2 million had been paid by the end of that April](CARD_2.png)

| Day | What happened | Page |
|---|---|---|
| July 15, 2022 | A new subcontractor is due to start, one day before the new number, 988 and then 1 | 2 |
| End of August and September 2022 | Hotline officials are told that the contractor may need a security approval; the contracting officer hears that its cloud system can't be used | 8 |
| November 2, 2022 | Meeting notes: the contractor can't provide the backup without that approval. The contracting officer says that it must be given a chance to comply and had to be paid | 8, 9 |
| November 10, 2022 | Meeting notes: no calls for at least nine to 18 months | 10 |
| March 1, 2023 | An e-mail inside the hotline says that its own backup isn't fully developed and that it wants another contract year | 10 |
| March 2, 2023 | An evaluation for that next year indicates satisfactory performance | 10 |
| April 5, 2023 | The contract is continued | 11 |
| June 28, 2023 | The backup part is terminated | 11 |

The exact words: `tables/3_who_knew_what_when.tsv`.

## What it means in plain words
- **What the backup was for.** Its people had to answer 10 percent of the calls that came in by 988 and then 1 and ran through the contractor, during their hours, to stay in practice. If the hotline went down, they had to handle all calls. Their hours were 12 a day, and 24 a day from September 8, 2022.
- **Why it couldn't work.** The backup would handle veterans' private data, and that needs a security approval, an "authority to operate". In 2019 officials had wrongly decided that none was needed. The new subcontractor didn't have one.
- **It was also short of people.** The plan was 50 by October 2022 and 92 a month later. It reached 50 eight months late and never reached 92.

## What the other side says
- **The price was fixed.** The official who approved the invoices said that payment was justified by the kind of contract and because the contractor was making progress toward the approval. The inspector general's answer: pay only for services received.
- **The contractor may have been told not to take calls.** The contracting officer wrote: "at one point, someone from VCL told [the contractor], without any official CO [contracting officer] authorization, to not take calls and I don't know who, why or when." VCL is the hotline. The report leaves open if that is so.
- **The department calls it an error on a checklist.** It "does not believe this issue reflects a systemic breakdown in enterprise acquisition or security governance processes".
- **The money may still be claimed.** The department agreed to ask its lawyers, with December 31, 2026 as its target. On January 1, 2027, the inspector general listed that recommendation as open and the one on security checks as closed.

## What speaks against a big reading
- **The hotline was not without any backup.** It had built one of its own, "minimally operational" by May 2022 and not fully developed in March 2023. A hotline leader later called it successful.
- **The hotline itself had its own staff,** and its calls in July through December 2022 were 12.5 percent above those of the year before.
- **No harm is shown.** Neither report ties a harmed caller to the missing backup.
- **It is one part of one contract,** and it ended in June 2023.

More in `LIMITS.md`.

## Sources
- VA Office of Inspector General, Review of Contracted Backup Services for the Veterans Crisis Line, report 23-03464-146, September 1, 2026: https://vaoig.gov/sites/default/files/reports/2026-08/vaoig-23-03466-146_final.pdf (the address says 23-03466, the cover 23-03464)
- The same report's page with the state of its recommendations: https://vaoig.gov/reports/review/review-contracted-backup-services-veterans-crisis-line
- VA Office of Inspector General, Veterans Crisis Line Implementation of 988 Press 1 Preparation and Leaders' Response, report 23-00925-227, August 22, 2024: https://vaoig.gov/sites/default/files/reports/2024-08/vaoig-23-00925-227r.pdf

Addresses, days and checksums: `sources.tsv`. The passages word for word, with their pages: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` takes every number out of the passages again and stops on any changed digit. With the two reports saved and turned into text (`pdftotext -layout`), `python3 build/count.py --check review=FILE inspection=FILE` also tests that every passage stands in them. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
