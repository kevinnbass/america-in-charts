# 103.6 million matured savings bonds had not been cashed in November 2026

**On November 30, 2026, 103,607,088 U.S. savings bonds had stopped earning interest and had not been cashed. In January 2019 it was 67,348,648. The Treasury owed $34.6 billion on matured savings securities. Its public search tool for old bonds, Treasury Hunt, was shut down on September 30, 2025.**

![Line of U.S. savings bonds that stopped earning interest and were not cashed, every month from January 2019 to November 2026: 67.3 million, then 103.6 million](CARD.png)

| Date | Matured and not cashed | Share of all bonds still out |
|---|---|---|
| January 31, 2019 | 67,348,648 | 17% |
| December 31, 2019 | 72,146,430 | 19% |
| December 31, 2020 | 78,026,611 | 21% |
| December 31, 2021 | 83,151,867 | 24% |
| December 31, 2022 | 90,056,259 | 27% |
| December 29, 2023 | 94,880,278 | 30% |
| December 31, 2024 | 97,663,860 | 33% |
| December 31, 2025 | 101,082,264 | 36% |
| November 30, 2026 | 103,607,088 | 39% |

On September 30, 2025, the day the tool ended, it was 100,115,211. Every month: `tables/1_matured_uncashed_bonds_every_month.tsv`.

## What it means in plain words
- **A savings bond is a loan to the government.** It earns interest until its final maturity, generally for 20 to 30 years. After that it earns nothing and the Treasury still owes the money.
- **The count is of paper bonds, not of people.** One owner can have many.
- **The dollars:** $34,577.7 million on November 30, 2026, in the line "Total Matured United States Savings Securities" of the Treasury's monthly debt statement.

| Series | Matured | Cashed | Not cashed | Cashed |
|---|---|---|---|---|
| Series E | 4,599,418,701 | 4,579,735,799 | 19,682,902 | 99.6% |
| Series EE | 1,459,108,567 | 1,375,817,352 | 83,291,215 | 94.3% |
| Savings Notes | 30,850,113 | 30,716,261 | 133,852 | 99.6% |
| Series H | 16,386,525 | 16,359,878 | 26,647 | 99.8% |
| Series HH | 14,941,799 | 14,493,656 | 448,143 | 97.0% |
| Series A-D | 18,559,885 | 18,552,030 | 7,855 | 100.0% |
| Series F | 5,624,339 | 5,615,247 | 9,092 | 99.8% |
| Series G | 17,260,002 | 17,254,483 | 5,519 | 100.0% |
| Series J | 793,354 | 791,587 | 1,767 | 99.8% |
| Series K | 936,780 | 936,684 | 96 | 100.0% |
| All Series | 6,163,880,065 | 6,060,272,977 | 103,607,088 | 98.3% |

## The search tool, the states and the serial number
| Day | What happened |
|---|---|
| December 2019 | The Treasury opens Treasury Hunt, a website where people can check for matured bonds issued in 1974 or later |
| December 18, 2020 | President Trump's Executive Order 13968 tells the Treasury to make its bond records searchable, with the names and registered addresses of the owners. It names more than 75 million bonds and about $27 billion |
| Fiscal 2021 | The Treasury begins mailings to "a subset of customers within TreasuryDirect" |
| December 29, 2022 | A law orders the Treasury to give states the names and addresses of owners, for bonds more than three years past maturity |
| December 18, 2024 | The Treasury's rule: a state must sign an agreement first, and may publish the names only with the Treasury's written approval. It doesn't provide for giving states the serial numbers |
| September 30, 2025 | Treasury Hunt is shut down. The search goes to the states |
| May 11, 2026 | The Treasury publishes the privacy notice for sharing the records with states, to apply from June 10, 2026 |

![The federal rule on lost savings bonds: no claim filed six years or more after final maturity is entertained unless the claimant supplies the serial number](CARD_2.png)

**If the bond is lost,** the Treasury takes no claim filed six years or more after final maturity without the bond's serial number (31 CFR 353.29(c) and 315.29(c)). **If you still hold the bond,** it can be cashed at any time.

Kansas and Arkansas went to court to cash bonds that they didn't hold. They lost in 2019 before the U.S. Court of Appeals for the Federal Circuit: federal law comes before their state laws, and they didn't have the serial numbers.

USAGov, the government's guide for the public, still told readers on January 1, 2027 to search with Treasury Hunt. That page is dated November 13, 2025.

## What you can do
1. Look for the paper bond and write down its serial number.
2. If you have it, a bank that pays savings bonds can cash many Series EE and I bonds. The Treasury takes the others, and claims for lost bonds and estates. The forms are at TreasuryDirect.gov.

## What the other side says
- **The money is safe.** Savings bonds never expire, and the Treasury pays whenever an owner comes.
- **Secrecy protects owners.** The Treasury counted more than $40 million in cashed counterfeit bonds from 2021 to December 2024, and says that public records of uncashed bonds would help forgers.
- **Most bonds are cashed.** 98.3% of all matured bonds have been. In a budget document of April 2022 the Treasury says it pays about 7.2 million matured bonds a year, worth $4 billion.

## What speaks against a big reading
- **The dollars have fallen while the count rose:** from $39.2 billion at the end of 2023 to $34.6 billion in November 2026, in dollars of each day.
- **Part of the rise is the calendar.** Bonds sold 30 years earlier reach maturity now. The Treasury said so in its budget document for 2021.
- **The end of the tool shows no jump.** The count rose by 4.0 million in the 14 months before and by 3.5 million in the 14 months after. That says nothing about cause.
- **Some of these bonds may be lost,** and some owners are dead. The table doesn't say how many.

More in `LIMITS.md`.

## Sources
- U.S. Treasury, Fiscal Data, Paper Savings Bonds Issues, Redemptions, and Maturities by Series: https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/savings_bonds_report?filter=series_desc:eq:All%20Series&sort=-record_date&page%5Bsize%5D=1000
- U.S. Treasury, Monthly Statement of the Public Debt, table 3: https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/debt/mspd/mspd_table_3?filter=security_class1_desc:eq:Total%20Matured%20United%20States%20Savings%20Securities&sort=-record_date&page%5Bsize%5D=1000
- Disclosure of Records, final rule, 89 FR 102735, December 18, 2024: https://www.govinfo.gov/content/pkg/FR-2024-12-18/html/2024-29988.htm
- 31 U.S.C. 3105(f): https://www.govinfo.gov/content/pkg/USCODE-2024-title31/pdf/USCODE-2024-title31-subtitleIII-chap31-subchapI-sec3105.pdf
- 31 CFR 353.29 and 315.29: https://www.law.cornell.edu/cfr/text/31/353.29 and https://www.law.cornell.edu/cfr/text/31/315.29
- U.S. Treasury, TreasuryDirect, "Treasury Hunt", the notice on the end of the tool: https://treasurydirect.gov/savings-bonds/treasury-hunt/
- FOX 29 Philadelphia, July 6, 2026, on the end of the tool and the states: https://www.fox29.com/news/us-treasury-holding-billions-uncashed-matured-us-savings-bonds
- Fiscal Service, budget justification for 2021, pages 6 and 26: https://home.treasury.gov/system/files/266/14.-Fiscal-FY-2021-CJ.pdf
- Treasury, Budget in Brief for 2023, page 73: https://home.treasury.gov/system/files/266/Combined-FY-2023-BIB.pdf

All addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: 103,607,088 / 266,260,859 = 38.9%.
