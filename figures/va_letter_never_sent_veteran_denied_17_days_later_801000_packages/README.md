# The VA packed the letter, never sent it, then denied the veteran

**On March 12, 2018, a letter to a veteran's former employer was packed in the mail program of the Department of Veterans Affairs (VA), with the employer's name and address on it. It was never sent. 17 days later, the veteran's claim was denied. Of the letter packages made from January 2018 through October 2022, 2,105,758 were still marked new or draft on November 10, 2022, and the department's inspector general estimates that about 801,000 of them had no evidence of having been sent to at least one person who was meant to get the letter.**

![Two sentences of the report with 17 days between them: the package was never sent; the veteran's claim was prematurely denied](CARD.png)

## The case, word for word (page 8 of the report)

> In January 2018, VBA received a veteran's claim for increased compensation based on unemployability. On March 12, 2018, a package was created to send a required follow-up letter to one of the veteran's former employers requesting evidence to help support the claim. The employer's name and address were added to the package, but the package was never sent. On March 29, 2018, the veteran's claim was prematurely denied since there was no evidence the follow-up letter was sent to the veteran's employer.

VBA is the Veterans Benefits Administration, the part of the department that decides on claims. The footnotes are left out.

## Every number

| Packages made January 2018 through October 2022, as marked on November 10, 2022 | Packages |
|---|---|
| New: no recipient entered | 470,359 |
| Draft: at least one recipient's copy not sent off | 1,635,399 |
| Together | 2,105,758 |

| What the inspector general estimates had become of them | Estimate | 90% range | In the sample of 96 |
|---|---|---|---|
| No evidence that the letter was sent to anyone | 375,027 | 214,885 to 535,169 | 19 |
| Sent to at least one, no evidence for all | 425,684 | 272,126 to 579,242 | 18 |
| **Both together** | 800,711 | 596,449 to 1,004,972 | 37 |
| Sent to all another way, not meant to be sent, or deleted | 1,305,047 | 1,100,786 to 1,509,309 | 59 |

![Three bars: 375,000 with no evidence of sending to anyone, 426,000 sent to some, 1,305,000 sent another way, not needed or deleted](CARD_2.png)

## What it means

From 2018, staff put letters into electronic packages that a contractor printed and mailed. Making a package did not mail it. Somebody had to click "send package", and to click it once more for each further recipient. The department had a check for packages that failed to print after the click. It had none for packages that nobody had sent off, and no office had been charged with looking for them. Its leaders said that they had not expected it.

A second case is on pages 8 and 9. In April 2022 a widow's claim for burial benefits was denied and closed in the computer. No recipient was entered in the package with the letter to her, and it was never sent. The report says that she "may not be aware that a decision was made".

## What is mended and what is open

- **February 2022:** a banner warned staff of unfinished steps in certain cases. It didn't stop them from finishing a claim.
- **June 3, 2024:** every regional office had to review a list of unsent packages each week.
- **August 29, 2024:** the department agreed with both recommendations of the inspector general.
- **January 12, 2026:** the inspector general closed the recommendation on the existing packages as implemented.
- **January 1, 2027:** the recommendation to oversee unsent packages and to check from time to time that this works was still marked open.

## What the other side says

- Most of the 2.1 million packages were no lost letters: the letter went out another way, wasn't needed, or the package had been deleted. That is the 1,305,047 in the table.
- The department deleted 235,277 automatic drafts of letters on records requests, which it called obsolete and "duplicative of the letters created by employees". The report doesn't say how many of them are among the 2.1 million.
- Some claims were granted without the evidence that an unsent letter asked for.

## What speaks against a big reading

- **The report couldn't determine what would have happened if the letter to the employer had been sent.** The veteran might have been denied all the same.
- **"No evidence" is not "never sent".** An employee could have printed and mailed a letter by hand without a record.
- **The 801,000 is an estimate** from 96 packages, and its range is wide.
- **Packages are not people.** One veteran can have several, and the missing copy can be that of a representative, a doctor or an employer.
- **Over 37 million packages** were made in the program in those years.

More in `LIMITS.md`.

## Sources

1. VA Office of Inspector General, "VBA Did Not Ensure Employees Sent Some Letters Using Its Package Manager Application", report 23-00547-187, November 14, 2024: https://vaoig.gov/sites/default/files/reports/2024-11/vaoig-23-00547-187.pdf
2. The report's page, with the state of the recommendations on January 1, 2027: https://vaoig.gov/reports/review/vba-did-not-ensure-employees-sent-some-letters-using-its-package-manager-application
3. Department of Veterans Affairs, "Decision reviews FAQs", updated September 30, 2025 (used in `LIMITS.md`): https://www.va.gov/resources/decision-reviews-faqs/

Day and checksum of each: `sources.tsv`.

## How to check

`python3 build/count.py --check` takes the numbers out of the passages in `sources/` again and stops on any changed digit. With `REPORT=FILE` it also looks up each passage in the text of the report that you saved yourself (`pdftotext -raw`). `python3 build/draw.py` draws the cards (needs Pillow). By hand: the case is on page 8 of the report, the packages on page 13, the estimates on pages 14 and 15.
