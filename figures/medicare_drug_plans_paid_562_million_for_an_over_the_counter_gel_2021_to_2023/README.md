# Medicare's drug plans paid $562 million in prescriptions for an over-the-counter gel

**From 2021 through 2023, Medicare's drug plans paid pharmacies $562,073,487 for 15,870,464 filled prescriptions of generic Voltaren, an arthritis gel, more than a year after the brand went on sale without a prescription. The count is the one of the health department's inspectors.**

![The passage of the inspectors' report on generic Voltaren, with $562.1 million, almost 16 million and more than 1 year after marked in yellow, and the number 15.9 million filled prescriptions](CARD.png)

| Drug (generic versions) | Brand switched | Filled prescriptions | Paid by the plans | Share of the dollars | Drug codes |
|---|---|---|---|---|---|
| Voltaren (diclofenac sodium) | 2/14/2020 | 15,870,464 | $562,073,487 | 95.64% | 12 |
| Pataday (olopatadine hydrochloride) | 2/14/2020 | 885,950 | $25,506,367 | 4.34% | 16 |
| Astepro (azelastine hydrochloride) | 6/17/2021 | 2,414 | $95,703 | 0.02% | 5 |
| Lastacaft (alcaftadine) | 12/10/2021 | 13 | $3,413 | 0.00% | 1 |
| Sklice (ivermectin) | 10/27/2020 | 6 | $1,469 | 0.00% | 1 |
| Total |  | 16,758,847 | $587,680,439 | 100.00% | 35 |

Source: audit OAS-24-02-004, table on page 6. The shares are worked out here. For the gel it is $35.42 a filled prescription on average; the report doesn't say how many grams were in one.

## What it means
Medicare's drug benefit, Part D, is run by private insurers under contract. The law limits it to drugs that need a prescription. In February 2020 the FDA approved the sale of Voltaren without one, and the brand came on the market that way in 2020. Its generic versions kept the old label, "Rx-only". The inspectors name two reasons why the plans paid all the same:

- Medicare's list of drugs for the plans was updated with FDA data that carried the old labels.
- Medicare "did not set a timeframe" for the plans to begin rejecting such payments.

Eight generic versions of Voltaren were sold as prescription-only during 2023.

## By year, for all five drugs
![Bars: $184 million in 2021, which is not a full year, $195 million in 2022, $209 million in 2023](CARD_2.png)

| Year | Paid by the plans, dollars of that year |
|---|---|
| 2021 | $184.00 million |
| 2022 | $194.54 million |
| 2023 | $209.14 million |

The first year after each switch isn't counted, so 2021 is not a full year for the gel. Compare 2022 with 2023. The gel is 96% of the three-year total; the report gives no yearly number for the gel alone.

## What the other side says
- **Old stock was allowed.** Medicare's manual says that stock made under the old label stays covered. The inspectors left out the first year after each switch for that reason. They also write that some generic makers "continued producing and selling" drugs under the old label.
- **The plans followed the rules they were given.** The inspectors ask for no money back, "because these payments by Part D sponsors complied with" Medicare's list and its guidance on old stock.
- **Medicare relies on the FDA.** In its letter of July 20, 2026, Medicare writes that its process depends on FDA data, and that the FDA had set no time limit for the makers of generics.
- **It is being changed.** On December 8, 2025, the FDA set out that generic makers should send in new labels within six months after such a switch. Medicare agreed with the inspectors and wrote that it "will issue guidance". On January 1, 2027, the inspectors' page listed the recommendation as open, with an update expected on February 27, 2027.

## What speaks against a big reading
- It is not a sum that could have been saved. A patient may have needed another drug instead, and that would have cost money, too.
- The inspectors don't accuse plans, pharmacies or patients of anything.
- It is the years 2021 through 2023, not today.
- More in `LIMITS.md`.

## Sources
- **The count:** HHS Office of Inspector General, audit OAS-24-02-004, August 31, 2026: https://oig.hhs.gov/documents/audit/11864/OAS-24-02-004.pdf
- **The six months:** FDA, Manual of Policies and Procedures 5200.11, December 8, 2025: https://www.fda.gov/media/190014/download
- **The rule on old stock:** Medicare Prescription Drug Benefit Manual, chapter 6, section 10.10: https://www.cms.gov/medicare/prescription-drug-coverage/prescriptiondrugcovcontra/downloads/part-d-benefits-manual-chapter-6.pdf
- **The switch:** FDA, Prescription to Nonprescription Switch List: https://www.fda.gov/about-fda/center-drug-evaluation-and-research-cder/prescription-nonprescription-switch-list

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` adds up the five rows and the three years again and stops on any changed number. With `--pdf` and the official audit as a file, it also compares the rows and passages with the paper (needs pdftotext). `python3 build/draw.py` draws the cards (needs Pillow). By hand: the table is on page 6 of the audit, the three years in note 27 on page 5.
