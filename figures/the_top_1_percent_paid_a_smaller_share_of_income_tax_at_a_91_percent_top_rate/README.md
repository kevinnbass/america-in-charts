# The top 1% paid a smaller share of the income tax when the top rate was 91%

The top 1% paid an estimated 20% of America's federal individual income tax in 1963, the last year of the 91% rate. In 2023 it paid 38% of the tax, at a top rate of 37%.

From 1944 to 1981 the top rate was never under 69%. No year of those comes up to 2023. The closest is 36% in 1946.

The top 1%'s share of adjusted gross income went from 8% to 21%. What it paid out of that income in federal income tax went from 30% to 26%.

![Two lines, 1944 to 2023. Share of the federal individual income tax paid by the top 1% of tax returns: 36 percent in 1946, 20 percent in 1963, 38 percent in 2023. Their share of adjusted gross income: 8 percent in 1963, 21 percent in 2023](CARD.png)

| Tax year | Top tax rate | Top 1%: share of the income tax | Top 1%: share of adjusted gross income | Top 1%: tax out of its income | Lower half: share of the income tax | Lower half: share of adjusted gross income |
|---|---:|---:|---:|---:|---:|---:|
| 1944 | 94% | 31.1% | 10.6% | 40.7% | 10.9% | 22.9% |
| 1946 | 86.45% | 36.0% | 11.6% | 37.0% | 8.9% | 21.9% |
| 1950 | 84.36% | 34.5% | 11.3% | 31.2% | 9.2% | 22.3% |
| 1951 | 91% | 29.4% | 10.5% | 33.7% | 10.4% | 22.1% |
| 1963 | 91% | 19.6% | 8.4% | 30.2% | 10.8% | 19.8% |
| 1980 | 70% | 19.2% | 8.5% | 34.9% | 7.1% | 17.7% |
| 1986 | 50% | 25.8% | 11.3% | 33.1% | 6.5% | 16.7% |
| 2001 | 39.1% | 33.2% | 17.4% | 27.6% | 4.9% | 14.4% |
| 2018 | 37% | 40.1% | 20.9% | 25.4% | 2.9% | 11.6% |
| 2021 | 37% | 45.8% | 26.3% | 25.9% | 2.3% | 10.4% |
| 2023 | 37% | 38.4% | 20.6% | 26.3% | 3.3% | 12.3% |

Every year: `tables/1_who_paid_the_income_tax_1944_2023.tsv`. The top 1% are the 1% of federal tax returns with the highest adjusted gross income: 635,000 returns in 1963, 1.53 million in 2023. They are not the billionaires alone.

## Any start year
The top 1% paid between 20% and 29% of the tax in the years 1951 to 1963, when the top rate was 91% or 92%. In the years 2018 to 2023, at 37%, it paid between 38% and 46%. The lowest year with a rate of 37% is above the highest year with a rate of 69% or more.

The years 1944 to 1950 are the hardest for a big reading. The top 1% then paid 31% to 36% of the tax, at top rates of 82% to 94%. So the share didn't climb all the way from the war to now. It fell to 18% in 1981 and rose after that.

## How many returns actually faced the 91% rate?
- In 1961 just 446 of 61,499,420 returns had any income taxed at 91%. That rate applied to $66.6 million of the $218.3 million of tax base on those returns (IRS, 1961 volume, page 11).
- High earners sheltered income by keeping profits in companies in the 1960s and 1970s. Counting those profits and corporate taxes as income, the economist David Splinter finds little change in the top 1%'s average rate over time ("U.S. Tax Progressivity and Redistribution", National Tax Journal, December 2020, pages 1014 to 1016).

## Did the top 1% simply make more of the money?
Yes. The top 1%'s share of adjusted gross income grew faster than its share of the tax: 2.4 times against 2.0 times from 1963 to 2023.

## All federal taxes
For 2025, Treasury estimated that the top 1% of families would bear 31% of all federal taxes, including payroll taxes. It put the lower half's share at 4%.

| Families, 2025 | Cash income | All federal taxes | Individual income tax | Payroll taxes |
|---|---:|---:|---:|---:|
| Top 1% | 19.7% | 30.7% | 44.4% | 6.4% |
| Lower half | 14.3% | 4.1% | -5.6% | 16.9% |

An estimate of the U.S. Treasury for 2025 under the law of June 2024. It ranks families by cash income adjusted for family size. The lower half is below zero in the income tax because tax credits that are paid out count against it.

## The 400 returns with the highest adjusted gross incomes
In 2014, the last year of the IRS table, the 400 returns with the highest adjusted gross incomes paid 2.13% of the income tax. They had 1.30% of adjusted gross income, and they paid 23.1% of it in income tax. All years from 1992: `tables/3_the_400_highest_incomes_1992_2014.tsv`.

## Sources
- Shares 2001 to 2023: IRS, table 4.1: https://www.irs.gov/pub/irs-soi/23in41ts.xlsx and, for the lower half, table 4.2: https://www.irs.gov/pub/irs-soi/23in42ts.xls
- Shares 1986 to 2000: IRS, table 5: https://www.irs.gov/pub/irs-soi/09in05tr.xls
- 1944 to 1985: our estimates from income groups in table 1 (in later years table 1.1) of the yearly volumes "Statistics of Income, Individual Income Tax Returns". For 1963: https://www.irs.gov/pub/irs-soi/63inar.pdf
- Highest regular bracket rates through 2018: IRS, Historical Table 23: https://www.irs.gov/pub/irs-soi/histab23.xls and for 2023: https://www.irs.gov/newsroom/irs-provides-tax-inflation-adjustments-for-tax-year-2023
- The 400 returns with the highest adjusted gross incomes: IRS, December 2016: https://www.irs.gov/pub/irs-soi/14intop400.pdf
- All federal taxes: U.S. Treasury, Office of Tax Analysis, June 12, 2024: https://home.treasury.gov/system/files/131/Distribution-of-Tax-Burden-Current-Law-2025.pdf
- The paper: https://www.davidsplinter.com/Splinter-TaxProgressivity-NTJ.pdf

All addresses, page numbers, days and checksums: `sources.tsv`.

## How to check
```
python3 build/count.py --check
sha256sum -c MANIFEST.sha256
```

The check makes the four tables again from `sources/` and compares them. It counts the main shares again with a straight line between the income groups, and sets our way beside the IRS's own shares for 1986. It compares the percentages in the first lines above, the eleven rows of the first table and five numbers in ALT.txt. The other sentences of this page and the picture are outside it. `python3 build/count.py --papers FOLDER` compares `sources/` with the saved official files: checksums, IRS workbooks cell by cell, and of the scanned volumes only the numbers that their text layer holds. It prints how many those are. `python3 build/draw.py` draws the card (needs Pillow).

By hand: open table 4.1, column "Top 1 percent", last row of the block "Total income tax share". For 1963 open the volume at page 34 of the PDF: 1.2% of the returns, those from $25,000 up, paid 21.0% of the tax.

## What speaks against a big reading
- The top 1% pays a bigger share of the tax mainly because it has a bigger share of the income.
- Out of its reported income it paid less in 2023 than in 1963, 26.3% against 30.2%. In 1963 only half of a long-term capital gain counted as income. Under our estimate for gains counted in full the 30.2% is about 27.3%.
- 1946 comes close, with 36.0% against 38.4%.
- This is the income tax. In all federal taxes the top 1% has 30.7%, not 44.4% (Treasury, 2025).
- Some profits kept in corporations escape individual income tax.

More: [LIMITS.md](LIMITS.md).
