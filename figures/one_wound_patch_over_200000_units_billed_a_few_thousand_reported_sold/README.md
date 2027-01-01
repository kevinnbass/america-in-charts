# One wound product: over 200,000 units billed to Medicare, a few thousand reported sold

**From April 2023 to June 2024, medical providers billed Original Medicare for over 200,000 units of one skin substitute, a covering that helps wounds heal. In the same five quarters its maker reported total sales of just a few thousand units. The inspector general of the U.S. health department published the comparison in September 2025, called it a "huge gap" and listed three possible explanations. The report picks none of them.**

![Over 200,000 units billed to Medicare against just a few thousand units that the maker reported selling, April 2023 to June 2024, with the passage of the report](CARD.png)

| One product, second quarter of 2023 through second quarter of 2024 | As the report prints it |
|---|---|
| Units that providers billed | **over 200,000** |
| Units that the maker reported as sold | **just a few thousand** |
| Medicare's payment rate for it | roughly $1,300 to $1,600 per square cm |

The report calls it "Product D" and names neither the product nor the maker. It gives no exact counts, so there is no exact ratio here either.

## What it means in plain words

Makers of these products report to Medicare each quarter how many units they sold in the United States and at what average price. Medicare then used that price, plus 6 percent, to set what it pays. The inspector general put the maker's sales reports beside the providers' bills for the same quarters.

The rate is for one square centimeter. A dime covers about two and a half.

The three possible explanations, word for word from page 8:

1. "Providers purchased hundreds of thousands of units of Product D at much lower prices before the manufacturer began reporting ASPs, holding onto them for over a year before using them on patients."
2. "The manufacturer incorrectly under-reported the number of units sold in its ASP submissions to CMS."
3. "Providers billed Medicare for a product they never actually purchased."

ASP is the average sales price. CMS is the agency that runs Medicare.

## How big the whole business became

![Yearly spending on skin substitutes by Medicare and its patients: 1.0 billion dollars in 2021, 1.6 in 2022, 4.4 in 2023, 10.1 in 2024, 18.4 in 2025](CARD_2.png)

| Year | Spending by Medicare and its patients | From |
|---|---|---|
| 2021 | $1.0 billion | printed, p. 157 |
| 2022 | $1.6 billion | 46.9 minus 45.3, p. 149 |
| 2023 | $4.4 billion | printed, p. 156 |
| 2024 | $10.1 billion | printed, p. 156 |
| 2025 | $18.4 billion | printed, p. 157, preliminary |

These are all skin substitutes, not the one product above. From 2024 to 2025 spending rose by 82 percent, and the number of patients by 1 percent, from 67,700 to 68,400.

## What the other side says

- **Providers could have bought early.** They could have stocked up at lower prices before the maker's first report. The inspector general lists this first. It takes hundreds of thousands of units, held for over a year.
- **The maker's report could be wrong.** Then the gap is a reporting error and not a billing problem.
- **These products heal wounds.** The inspector general asks for a reform under which patients who need treatment keep getting it.
- **The price has changed.** On January 1, 2026, most skin substitutes went to one flat rate of about $127.14 per square centimeter before geographic adjustments. Products licensed as biologics stayed under the old method. For 2026, products that aren't sheets were priced by Medicare's regional contractors.

## What speaks against a big reading

- **No fraud was found for this product.** The report says that the pattern "could indicate potential fraud". That is a warning sign and not a finding.
- **It is one product**, picked from among those with high spending. The report doesn't say how many others look like this.
- **Billed is not the same as paid.** The report doesn't print what Medicare paid for this product. Multiplying units by the rate would be a guess.
- **Reported sales are not production.** How many units were made or in storage isn't in the report.
- **The data were not verified independently.** The inspector general says so of the claims and of the price information.

More in `LIMITS.md`.

## Sources

- U.S. Department of Health and Human Services, Office of Inspector General, "Medicare Part B Payment Trends for Skin Substitutes Raise Major Concerns About Fraud, Waste, and Abuse", OEI-BL-24-00420, September 3, 2025: https://oig.hhs.gov/documents/evaluation/10939/OEI-BL-24-00420.pdf
- Medicare Payment Advisory Commission, "A Data Book: Health care spending and the Medicare program", Section 10, July 2026: https://www.medpac.gov/wp-content/uploads/2026/07/July2026_MedPAC_DataBook_Sec10_SEC.pdf
- Centers for Medicare & Medicaid Services, physician fee schedule for 2026, correction, November 28, 2025: https://www.govinfo.gov/content/pkg/FR-2025-11-28/pdf/2025-21458.pdf
- Centers for Medicare & Medicaid Services, physician fee schedule for 2026, November 5, 2025: https://www.govinfo.gov/content/pkg/FR-2025-11-05/pdf/2025-19787.pdf

Addresses, days and checksums: `sources.tsv`. The passages and printed numbers used: `sources/`.

## How to check

Open the inspector general's report at page 8 and read the last section. `python3 build/count.py --check` makes the tables again and stops on any changed number. With `oig=FILE medpac=FILE correction=FILE rule=FILE` it also looks up each passage in the official files that you saved. `python3 build/draw.py` draws the cards (needs Pillow).
