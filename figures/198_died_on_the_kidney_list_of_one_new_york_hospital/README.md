# 198 died waiting for a kidney at one New York hospital

![198 died waiting for a kidney at one New York hospital. Bars: why 2,040 names came off the kidney waiting list of Montefiore in the Bronx, January 2021 to January 2026. Got a transplant from a donor who had died 927, other reasons 434, too sick for a transplant 231, died 198, got a transplant from a living donor 142, got a transplant at another hospital 50, moved to another hospital's list 34, got better without a transplant 24. Under the bars: the same hospital signed a contract to treat the patients that Abu Dhabi sends, at 400% of Medicare's rate for a hospital stay. No paper links the contract to these deaths. Montefiore says that it treats U.S. and international patients the same, and that a federal review found no violations.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

The hospital is Montefiore, in the Bronx. From January 1, 2021 to January 31, 2026, 2,040 names came off its kidney waiting list, by [the federal transplant data of HRSA](https://data.hrsa.gov/DataDownload/DD_Files/Organ_Donation_and_Transplantation_Data.xlsx). 198 came off because the patient had died, and 231 because the patient was too sick for a transplant.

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

The rule of the count: the row "Montefiore Medical Center (NY)", organ "Kidney", all eight reasons that HRSA prints, added up. [The table](tables/kidney_list_removals.tsv).

## The contract

The same hospital signed a contract in 2019 to treat the patients that Abu Dhabi sends, at 400% of Medicare's rate for a hospital stay. It is printed in [a report by the majority staff of the House Committee on Ways and Means](https://waysandmeans.house.gov/wp-content/uploads/2026/12/FINAL-OPO-Staff-Report-with-HRSA-Memo-12.28.26.pdf), December 29, 2026, page 63.

When the committee asked for its contracts, Montefiore answered on February 27, 2026 (page 61):

> “[t]he memoranda of understanding and contract produced to the Committee are not executed.”

On its answer of June 5, 2026 the report says, on the same page:

> Montefiore later acknowledged, however, that its agreement with the Department of Health – Abu Dhabi was in fact executed.

The price list, all quotations and the rule of the transplant network stand on [the page about the contract](../abu_dhabi_got_its_own_transplant_rate_at_a_new_york_hospital/README.md).

## What speaks against a big reading

1. **They are two facts about one hospital.** No paper ties the deaths to the contract, and the report names no American who lost an organ through it.
2. **Most names came off for other reasons,** 927 of them because the patient got a kidney from a donor who had died.
3. **The contract covers all care,** not only transplants.
4. **Montefiore says that it treats U.S. and international patients the same** when it selects candidates (page 65), and that a federal review found no violations in its transplant programs. [The Express Gazette](https://www.express-gazette.com/health/house-report-says-bronx-hospital-struck-organ-transplant-deal-with-abu-dhabi-341255) adds that the spokesman didn't say whether the review covered the foreign agreements.

## Check it

`python3 -B build/count.py --check` compares the table, the page and every pixel of the card. `sha256sum -c MANIFEST.sha256` compares the files.
