# Abu Dhabi got its own transplant rate at a New York hospital

![On top, cut out of the House committee's letter: a former financial coordinator for transplants at Montefiore on patients who had been waiting their turn, "and then someone from Kuwait would come and jump the line". Panel 1, the contract's price list: a hospital stay is paid at 400% of Medicare's rate; organ acquisition and implant costs at 50% of what Montefiore bills. Panel 2: the national transplant network prohibits contracts with foreign agencies or governments for the transplant of non-U.S. residents. Panel 3, bars: why 2,040 names came off Montefiore's kidney list, January 2021 to January 2026; 198 had died, 231 were too sick, 927 got an organ from a donor who had died. The foot: the contract covers all care; the report names no American who lost an organ through it; no paper links the 198 to the contract; Montefiore says that a federal review found no violations.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

Montefiore, a tax-exempt hospital in the Bronx, signed a contract in 2019 to treat the patients that Abu Dhabi sends. It pays 400% of Medicare's rate for a hospital stay. Acquiring and implanting an organ has a line of its own: 50% of what Montefiore bills. The price list is printed in [a report by the majority staff of the House Committee on Ways and Means](https://waysandmeans.house.gov/wp-content/uploads/2026/12/FINAL-OPO-Staff-Report-with-HRSA-Memo-12.28.26.pdf), December 29, 2026, page 63.

> Inpatient services – Based on the Medicare DRG for the services rendered will be paid at 400% of the fully loaded Medicare DRG which equates to a base rate of $14,525 multiplied by 4.00 equaling $58,100 multiplied by the service intensity weight.

> Organ Acquisition and Implant Costs shall be reimbursed at 50% of Provider’s billed charges.

> The Patient shall be examined and treated by the chief physician. The patient is entitled to a single room that also accommodates a family member.

DRG is Medicare's fixed rate for a hospital stay, by diagnosis. The provider is Montefiore.

## The four rates of the price list

| Service | Abu Dhabi pays |
| --- | --- |
| Hospital stay | 400% of Medicare’s rate |
| Outpatient care | 300% of Medicare’s rate |
| Acquiring and implanting an organ | 50% of what the hospital bills |
| All other medical services | 65% of what the hospital bills |

[The table](tables/price_list.tsv)

## The rule

The House report, page 60, on the policy of the national transplant network (OPTN):

> OPTN policy also prohibits transplant hospitals from entering into “contracts with foreign agencies or governments for the transplant of non-U.S. residents/non-U.S. citizens.”

## Why names came off Montefiore's kidney list

From January 1, 2021 to January 31, 2026, 2,040 names came off the list, by [the federal transplant data of HRSA](https://data.hrsa.gov/DataDownload/DD_Files/Organ_Donation_and_Transplantation_Data.xlsx).

| Why the name came off | Names |
| --- | ---: |
| Got a transplant from a donor who had died | 927 |
| Other reasons | 434 |
| Too sick for a transplant | 231 |
| Died | 198 |
| Got a transplant from a living donor | 142 |
| Got a transplant at another hospital | 50 |
| Moved to another hospital’s list | 34 |
| Got better without a transplant | 24 |
| All | 2,040 |

The rule of the count: the row "Montefiore Medical Center (NY)", organ "Kidney", all eight reasons that HRSA prints, added up. [The table](tables/kidney_list_removals.tsv). [All six organ lists of the hospital](tables/all_organ_lists.tsv): HRSA withholds many of the smaller counts, so no total for all organs stands here.

## Who waits, and who comes from overseas

[The committee's letter to Montefiore](https://waysandmeans.house.gov/wp-content/uploads/2026/01/Letters-Combined.pdf) of January 27, 2026, page 3, gives two passages of The New York Times of December 16, 2025. By the newspaper's count, "overseas patients make up 20 percent of lung transplant recipients at Montefiore Medical Center". And a former financial coordinator for transplants at the hospital told it:

> “[w]e had patients who we’d been working with, who had been waiting their turn, and then someone from Kuwait would come and jump the line.”

Montefiore says that it treats U.S. and international patients the same when it selects candidates (House report, page 65).

## Every quotation

[All 27 quotations, with who speaks, document, page, day and address](tables/quotations.tsv). Among them: the ride from the airport, the lodging and the visa renewals (page 63), the clause on silence (page 63), Montefiore's two answers to Congress (page 61), and the Saudi draft (pages 64 and 65).

## What speaks against a big reading

1. **The contract covers all care.** It isn't a contract for transplants alone. The organ line is one of four rates. The use that the report documents is care after a transplant: a child's heart transplant, in May 2021.
2. **No American is shown to have lost an organ through it.** The Express Gazette on the report: "The committee's findings do not identify any American who lost an organ to a foreign patient at Montefiore, and they do not document a transplant performed under the Abu Dhabi contract."
3. **The hospital says that a federal review found no violations.** Its spokesman: "The CMS recently completed a thorough review and found no regulatory violations across any Montefiore transplant programs". [The Express Gazette](https://www.express-gazette.com/health/house-report-says-bronx-hospital-struck-organ-transplant-deal-with-abu-dhabi-341255) prints the statement, made to the New York Post, and adds that the spokesman did not say whether the review covered the foreign agreements.
4. **The Saudi draft is unsigned.** The report adds that Saudi patients were sponsored at Montefiore under negotiated prices all the same, and quotes a letter of January 2023 for a kidney transplant patient: “[a]ll charges for Medical Services shall be at the agreed upon discounts between the HCP and the SHM.” (page 65).
5. **The report speaks of concerns.** Its words on pages 5 and 6: "these arrangements still raise serious concerns about compliance with policies prohibiting transplant contracts with foreign governments". It also says that treating foreign patients "is currently a legal activity" (page 60).
6. **Montefiore says that it treats U.S. and international patients the same.** Page 65: "Montefiore maintains that it treats U.S. and international patients the same when selecting transplant candidates".
7. **The deaths on the kidney list are a separate fact.** No document here ties them to a patient from abroad. Most names came off for other reasons, 927 of them because the patient got an organ from a donor who had died.
8. **The sentence on the line is one former employee's.** It speaks of Kuwait and not of Abu Dhabi. The hospital's position is point 6.
9. **It is a report of one side.** The majority staff of the committee wrote it.

## Check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved documents, `--papers FOLDER` looks up every quotation on its page and counts the kidney list again. [Addresses, days and file hashes](sources.tsv). The passages on the card are cut out of page 3 of the letter and pages 60 and 63 of the report; the marks are ours.
