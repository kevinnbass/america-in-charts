# Wells Fargo's software wrongly refused 870 homeowners, and 545 of them lost their homes

**Between 2010 and 2018, software of Wells Fargo wrongly turned down homeowners who should have qualified for easier terms on their mortgages. A federal court put them at 870 in June 2019, and 545 of those lost their homes in foreclosure. By the court's account the bank discovered the error in October 2015 and did not disclose it until 2018. That count was not the last one: shortly after the settlement of October 2020, the bank identified 741 more borrowers who had been refused through the same error and whose homes it had sold in foreclosure.**

![870 small houses for 870 homeowners, 545 of them in the strong color for those who lost their homes](CARD_2.png)

## The people

| What the orders count | Number | Order | Page |
|---|---:|---|---:|
| Customers incorrectly denied a loan modification | 870 | June 3, 2019 | 3 |
| Of them lost their homes in foreclosure | 545 | June 3, 2019 | 3 |
| Homeowners denied who should have qualified, "approximately" | 870 | October 12, 2020 | 2 |
| Of them lost their homes, "over" | 500 | October 12, 2020 | 2 |
| People in the first settlement (homes sold in foreclosure) | 510 | October 12, 2020 | 10 |
| People whose claims it resolved, five had opted out | 505 | January 9, 2022 | 6 |
| More borrowers of the same kind, identified by the bank afterwards | 741 | January 9, 2022 | 6 |
| Both lists together | 1,251 | addition | |

The 870 and the 1,251 are different things. The 870 are all who were refused, as counted by 2019. The 1,251 are only those whose homes the bank sold in foreclosure, as counted by 2022.

![1,251 small houses: 510 in the settlement of 2020 and 741 named after it](CARD.png)

## What went wrong

The software decided who qualified for easier terms, among others under the government's Home Affordable Modification Program. It counted attorney's fees that were too high. So people who should have passed failed the test.

## When the bank knew

The order of June 3, 2019, page 2, says:

> "in October 2015, Wells Fargo discovered a calculation 'error' in a software tool it used to determine whether to issue a mortgage modification."

> "Despite this ongoing oversight by the OCC, Wells Fargo did not disclose the 2015 error until 2018."

The OCC is the Office of the Comptroller of the Currency, the federal regulator of national banks. In May 2016 it fined the bank for failing to detect a separate software error, which had hit 184 customers. At that time, the order says, the error of 2015 had not been disclosed "to regulators or borrowers". The order doesn't say who in the bank discovered it, nor what the bank did about the software between 2015 and 2018. The federal appeals court in Cincinnati gives the bank's own account (Monday-West v. Wells Fargo, No. 20-6381, November 9, 2022, page 5): in its report for the second quarter of 2018 it told its shareholders of about 625 borrowers wrongly refused, in the court's words "until it discovered and corrected the error on October 20, 2015". Its next report raised that to about 870, with about 545 foreclosures.

In the order of October 12, 2020, the court writes: "In 2018, the bank publicly admitted the error." Borrowers got letters and checks. One of them had lost a condominium to the bank in 2015. The letter of 2018 spoke of a miscalculation and came with a check for about $15,000.

## The money

| What | Dollars | Order | Page |
|---|---:|---|---:|
| Paid by the bank itself to the first group | 15,000,000 | October 12, 2020 | 3 |
| First settlement, for 510 people, before lawyers and costs | 18,500,000 | October 12, 2020 | 3 |
| Damage to this group by the plaintiffs' own expert | 65,000,000 | October 12, 2020 | 9 |
| The least that each of them was to have received in all | 24,000 | October 12, 2020 | 10 |
| Second settlement, for the 741, with lawyers and costs | 21,864,673 | January 9, 2022 | 7 |

Dollars as paid, not adjusted for prices.

## What the other side says

- The bank published the error itself, sent checks before there was a settlement, and didn't oppose either settlement.
- It argued that the mortgage contracts didn't require it to offer easier terms. The court first agreed on the contract claim, then let it back in with new facts.
- It argued that damage should be measured at the time of the foreclosure, when many homes were worth less than the loans on them.

## What speaks against a big reading

- **These homeowners were behind on their loans.** The orders say that they lost their homes after the wrong refusal. They don't say that each would have kept the home with easier terms.
- **The order of June 2019 is an early one.** It decides on a motion to dismiss, and its account of October 2015 cites the plaintiffs' complaint. There was no trial.
- **"Approximately" and "over" are the court's own words** in 2020.
- **The $65 million is the estimate of the plaintiffs' expert.** With lost equity alone, the same expert came to $22.9 million (order of January 9, 2022, p. 10).

More in `LIMITS.md`.

## Files and how to check

- `tables/1_people.tsv`, `tables/2_money.tsv`: every number with its order and page.
- `sources/passages.tsv`: the sentences that the numbers come from, word for word.
- `sources.tsv`: the six orders with address, day and sha256.
- `python3 build/count.py --check` counts again and stops on one changed digit. With `pdfs=FOLDER` it looks up each sentence in the orders that you saved there.
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. U.S. District Court, Northern District of California, case 3:18-cv-07354, order re motion to dismiss, June 3, 2019: https://www.govinfo.gov/content/pkg/USCOURTS-cand-3_18-cv-07354/pdf/USCOURTS-cand-3_18-cv-07354-1.pdf
2. The same case, order re final approval of class settlement, October 12, 2020: https://www.govinfo.gov/content/pkg/USCOURTS-cand-3_18-cv-07354/pdf/USCOURTS-cand-3_18-cv-07354-7.pdf
3. The same case, order granting preliminary approval of supplemental class settlement, July 26, 2021: https://www.govinfo.gov/content/pkg/USCOURTS-cand-3_18-cv-07354/pdf/USCOURTS-cand-3_18-cv-07354-8.pdf
4. The same case, order granting final approval of supplemental class action settlement, January 9, 2022: https://www.govinfo.gov/content/pkg/USCOURTS-cand-3_18-cv-07354/pdf/USCOURTS-cand-3_18-cv-07354-9.pdf
5. U.S. District Court, Southern District of Ohio, case 1:19-cv-00638, order granting final approval, January 25, 2022: https://www.govinfo.gov/content/pkg/USCOURTS-ohsd-1_19-cv-00638/pdf/USCOURTS-ohsd-1_19-cv-00638-0.pdf
6. U.S. District Court, District of New Jersey, case 2:24-cv-00362, opinion, December 12, 2024: https://www.govinfo.gov/content/pkg/USCOURTS-njd-2_24-cv-00362/pdf/USCOURTS-njd-2_24-cv-00362-0.pdf
7. U.S. Court of Appeals for the Sixth Circuit, Monday-West v. Wells Fargo Bank, No. 20-6381, November 9, 2022: https://www.courtlistener.com/opinion/8510712/
