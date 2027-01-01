# IRS stimulus payments of January 2025: 300,843 of 1.2 million went to taxpayers who weren't eligible, $447.8 million

**In January 2025 the Internal Revenue Service (IRS) sent out 1.2 million automatic stimulus payments for 2021, $2.4 billion in all. 300,843 of them, one in four, went to taxpayers who weren't eligible: $447.8 million. The largest group were 225,028 nonresident aliens, a tax class that the law had left out. The next were 68,071 taxpayers who had already received their 2021 stimulus. By May 2025 the IRS had recovered $42.2 million. The count is by the Treasury Inspector General for Tax Administration (TIGTA).**

![Stimulus payments sent in error in January 2025, by reason: $317.1 million to nonresident aliens, $117.1 million to people who already had their 2021 stimulus, $7.5 million, $5.1 million and $1.1 million to three smaller groups](CARD.png)

| Who was paid in error | Payments | Dollars | Share of the 1.2 million payments | Share of the $2.4 billion |
|---|---|---|---|---|
| Nonresident aliens (filed Form 1040-NR, "U.S. Nonresident Alien Income Tax Return") | 225,028 | $317.1 million | 18.8% | 13.2% |
| Had already received the 2021 payment or credit | 68,071 | $117.1 million | 5.7% | 4.9% |
| Holders of an Individual Taxpayer Identification Number (ITIN) who claimed no dependent with a valid Social Security number | 4,880 | $7.5 million | 0.4% | 0.3% |
| Residents of U.S. territories | 2,350 | $5.1 million | 0.2% | 0.2% |
| Income above the limit | 514 | $1.1 million | 0.0% | 0.0% |
| **All errors** | **300,843** | **$447.8 million** | **25.1%** | **18.7%** |

The number of payments and the dollars are TIGTA's. The shares are our arithmetic on its rounded 1.2 million and $2.4 billion; TIGTA prints 25 percent. To the dollar, the errors came to $447,779,609.

## What it means in plain words
- **The payments.** The stimulus law of 2021, the American Rescue Plan Act, gave up to $1,400 a person. People who hadn't got it in advance could claim it on the 2021 tax return as the Recovery Rebate Credit. Some eligible people left that line empty or wrote $0. The January 2025 payments were meant for them, without a new form to file.
- **The days.** The Treasury Department directed the IRS to make the payments. The IRS announced them on December 20, 2024, under Commissioner Danny Werfel. TIGTA dates the payments to January 2025. Werfel was commissioner until January 20, 2025; Douglas O'Donnell was acting commissioner from January 21. The report names nobody who signed the order and gives no day for it, and it doesn't split the payments by day.
- **Nonresident alien is a tax class, not an immigration status.** TIGTA's glossary describes it by two tests, no green card or no substantial presence in the United States. Its examples are a foreign athlete or entertainer performing here, a foreign student on a scholarship and an employee of a foreign government. The number says nothing about who was in the country unlawfully.
- **How it happened.** IRS managers told the auditors that nonresident aliens stood in the criteria as not eligible, and that they learned after the payments that the group hadn't been taken out. The IRS's written reply of February 9, 2026 calls it "an oversight in interpreting the eligibility requirements".
- **The second payment.** For those who already had their money, the same reply says that "one week of tax year 2021 data had not been loaded" to the archives the payments were drawn from.

## What came back
![$447.8 million sent in error, $42.2 million recovered by May 2025](CARD_2.png)

| By May 2025 | Sent in error | Recovered | Not recovered |
|---|---|---|---|
| All errors | 300,843 | 28,798 | 272,045 |
| Nonresident aliens (by subtraction) | 225,028 | 24,219 | 200,809 |
| The four other groups | 75,815 | 4,579 | 71,236 |

Numbers of payments. In dollars it was $42.2 million of $447.8 million, 9.4%. Recovered includes money paid back, canceled checks and undeliverable mail. By June 2025 the IRS had sent 42,033 letters asking for the money within 21 days.

Generally the IRS has two years from the payment to recover it. For a payment of January 2025 that is January 2027. The IRS planned to keep back tax refunds until then and to send Form 1099-C, "Cancellation of Debt", to those who hadn't repaid. It can't use a lien or a levy, because the error was its own.

## What the other side says
- It was an administrative error. The report describes no fraud by the people who were paid and no intent at the IRS.
- The IRS had found the largest group, the 225,028, before the auditors told it.
- It agreed with the recommendation to recover the money and began to.
- It was a single batch. TIGTA saw no need to change computer programs for it.

## What speaks against a big reading
- **Three of four payments weren't counted as errors.** Most of this money went to the people it was meant for.
- **One in four is of payments.** In dollars the errors were 18.7% of the batch.
- **It is one batch of 2025,** not the stimulus programs of 2020 and 2021. It says nothing about the error rate of those.
- **Sent isn't lost.** May 2025 is the last count of recovered money in the audit. TIGTA's report to Congress of November 24, 2026 lists the recovery as not completed and gives no newer total.
- **Sent isn't cashed.** Some checks were canceled or couldn't be delivered.

More in `LIMITS.md`.

## Sources
- Treasury Inspector General for Tax Administration, Recovery Rebate Credit Payments Were Issued to 300,000 Ineligible Taxpayers, report 2026-406-007, February 23, 2026: pages 1 to 3, 6, 8, 10 and 11. https://www.tigta.gov/sites/default/files/reports/2026-02/2026406007fr.pdf
- Internal Revenue Service, release IR-2024-314, December 20, 2024. https://www.irs.gov/newsroom/irs-announces-special-payments-going-this-month-to-1-million-taxpayers-who-did-not-claim-2021-recovery-rebate-credit-encourages-non-filers-about-approaching-deadline-to-claim-credits
- Internal Revenue Service Data Book, 2025, June 5, 2026, page 83: commissioners. https://www.irs.gov/pub/irs-pdf/p55b.pdf
- TIGTA, Semiannual Report to Congress, April 1 to September 30, 2026, November 24, 2026, pages 28 and 30. https://www.tigta.gov/sites/default/files/100/TIGTA_Semiannual_Report_to_Congress_FALL_2026_508.pdf

Addresses, days and checksums: `sources.tsv`. The passages used, word for word with their pages: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. With `audit=FILE`, a plain text of the report that you saved yourself, it also looks up the passages and the rows of figure 2 there. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
