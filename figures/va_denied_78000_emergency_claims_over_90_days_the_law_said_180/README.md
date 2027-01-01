# The VA denied about 78,000 emergency claims over 90 days. The law said 180

**On December 29, 2022, Congress set a limit of 180 days for hospitals and others to bill the Department of Veterans Affairs (VA) for a veteran's emergency care outside the VA. The VA went on using its own limit of 90 days until October 2025. About 78,000 claims, with more than $373 million billed, were denied for missing the 90 days after the law had changed. In June 2026 the VA said that it was reviewing them and updating its rules.**

![About 78,000 claims denied and more than $373 million billed, with the sentence of the VA's inspector general, key words marked](CARD.png)

| What | Number | Where it stands |
|---|---|---|
| Claims denied for missing the 90 days after the law changed | about 78,000 | inspector general, page 2 |
| Billed on those claims | more than $373 million | inspector general, page 2 |
| Limit in the VA's rule of 2001 | 90 days | inspector general, page 1 |
| Limit in the law of December 29, 2022 | 180 days after the last treatment | 136 Stat. 5424 |
| From the law to a VA notice that still gave 90 days (August 22, 2024) | 602 days | Federal Register, page 67865 |
| From the law to the day when claims staff could use 180 days (October 1, 2025) | 1,007 days | inspector general, page 3 |
| From the law to the last day on which the VA's rule is known to be unchanged (May 7, 2026) | 1,225 days | inspector general, page 2 |

The days are counted here from the dates in the papers.

## What it means in plain words
A veteran has an emergency and is treated in a hospital that the VA doesn't run. Under one law, 38 U.S.C. 1725, the VA can pay for that care even though it didn't authorize it and the illness has nothing to do with the veteran's service. The hospital, the doctor, or a person or organization that paid for the veteran sends the VA a claim. If the claim comes too late, it is denied.

Until 2022 the law named no deadline. The VA had set one itself, 90 days. Then Congress wrote 180 days into the law for everybody who files in place of the veteran.

## How long it took
![Three bars in days: the VA's limit 90, the limit of Congress 180, until the VA started using it 1,007](CARD_2.png)

| Day | What happened |
|---|---|
| 2001 | The VA's rule sets 90 days for everybody who files a claim. |
| December 29, 2022 | The law sets 180 days for hospitals and others. |
| February 22, 2023 | The VA changes another paragraph of the same rule. The paragraph with the 90 days stays. |
| August 22, 2024 | In a notice on claims held up by the outage at Change Healthcare, the VA writes that under section 1725 and its rules "claims must be submitted to VA within 90 days of the later of any of several dates or events." |
| July 30, 2025 | The chairman of the Senate Committee on Veterans' Affairs sends a whistleblower's complaint to the VA's inspector general. |
| October 1, 2025 | Claims staff begin to use 90 or 180 days, whichever they believe helps the veteran most. |
| November 26, 2025 | The VA's health care arm gives the inspector general its count. |
| December 19, 2025 | VA officials had not reviewed the claims for errors "or taken steps to compensate claimants when required." |
| May 7, 2026 | The VA's rule still hasn't been changed. |
| June 4, 2026 | The VA's Under Secretary for Health writes that corrective work is under way. |
| July 17, 2026 | The inspector general publishes the memorandum and closes it. It has no formal recommendations. |

## What the other side says
- **The VA's own rule still said 90 days.** The Under Secretary for Health wrote: "The interaction between the amended statute and the still-effective regulatory text presented implementation challenges."
- **The VA says that it is correcting it:** "reviewing the affected claims, refining internal claims-processing guidance, and expediting necessary policy and regulatory updates".
- **The 90 days could last longer than the 180.** They ran from the latest of three dates: the discharge, a death in emergency care or on the way there, or the day on which the veteran's efforts to get another payer to pay had failed. The 180 days run from the last treatment. VA officials told the inspector general that the new law could leave less time in some cases. The inspector general adds that the law sets its deadline only for third parties, so "it is unclear what the specific concern involves" (page 3).
- The inspector general's conclusion was that using the 90 days for hospitals and others "appears inconsistent with the Cleland-Dole Act", the part of the 2022 law with the 180 days.

## What speaks against a big reading
- **Not every denial was wrong.** Some of these claims may have missed the 180 days, too, or failed for another reason. The VA's answer of November 2025 was that they "may be eligible for payment". The papers give no number for how many were.
- **$373 million is what was billed,** not what the VA would have paid, and not a debt of veterans.
- **The same law protects the veteran.** A veteran can't be held liable for the emergency care if the hospital's claim was late because of an administrative error, and a late filing is named as an example (`sources/public_law_117_328_section_142.txt`, subsection (g)).
- **Claims that veterans file themselves are something else.** Their 90 days stayed in force.
- **No yearly numbers, no number of veterans, no share of all claims** is in the memorandum.
- **The count is the VA's own.** The inspector general printed it. The list of claims isn't public.

More in `LIMITS.md`.

## Sources
1. VA Office of Inspector General, "Denials of Emergency Care Claims", 26-01111-117, July 17, 2026: https://vaoig.gov/sites/default/files/reports/2026-07/vaoig-26-01111-117-final.pdf
2. Its page, with a summary: https://vaoig.gov/reports/management-advisory-memo/denials-emergency-care-claims
3. Public Law 117-328, division U, section 142, December 29, 2022: https://www.govinfo.gov/content/pkg/PLAW-117publ328/html/PLAW-117publ328.htm
4. Department of Veterans Affairs, "Reimbursement for Emergency Treatment", February 22, 2023, Federal Register, page 10841: https://www.govinfo.gov/content/pkg/FR-2023-02-22/pdf/2023-03339.pdf
5. Department of Veterans Affairs, "Processing Certain Claims for Payment for Transportation, Care, and Services", August 22, 2024, Federal Register, pages 67863 to 67865: https://www.govinfo.gov/content/pkg/FR-2024-08-22/html/2024-18651.htm

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` takes every number out of the passages in `sources/passages.tsv` again, counts the days and stops on any change. With `report=FILE` it also compares each passage with a text of the memorandum that you saved yourself. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: page 2 of the memorandum, the paragraph that begins "As to impact".
