# Your bank can report you to the government. It can't tell you.

**Banks and credit unions sent the government 2.8 million suspicious activity reports in fiscal 2025, and federal law forbids them to tell the customer. When customers were the ones who lost money, banks paid back little: of 25,061 Zelle payments disputed over scams and bad deals in 2020, Wells Fargo refunded none, and JPMorgan Chase refunded three of 41,390.**

![The words of the law: no bank may notify any person involved in the transaction that the transaction has been reported. 2.8 million reports by banks and credit unions in fiscal 2025](CARD.png)

## The secret report
| What | What it is | What it says |
|---|---|---|
| When a bank must report | rule, 31 CFR 1020.320(a)(2) | From $5,000 up, if it knows, suspects or has reason to suspect one of three things. One is that the payment isn't normal for this customer and the bank knows of no reasonable explanation after looking at the facts |
| May it tell the customer | law, 31 U.S.C. 5318(g)(2) | No. It may not notify "any person involved in the transaction that the transaction has been reported" |
| What it may say | guidance of September 2, 2026 | It may talk about the payments and say that a closure may be related to suspected fraud, as long as it doesn't reveal that a report exists |
| If somebody gets a subpoena | rule, 31 CFR 1020.320(e) | The bank "shall decline to produce the SAR or such information" |
| If the bank was wrong | law, 31 U.S.C. 5318(g)(3) | It "shall not be liable to any person" for the report or for not giving notice of it |
| Who can search the reports | count, fiscal 2025 | 464 federal, state and local agencies |

| Who filed, fiscal 2025 | Reports (rounded by FinCEN) |
|---|---|
| Banks, savings institutions and credit unions | 2,800,000 |
| Money services businesses | 1,260,000 |
| Other | 550,000 |
| Securities and futures | 101,000 |
| Casinos and card clubs | 77,000 |
| Loan or finance companies | 44,000 |
| Insurance companies | 6,000 |

| Fiscal year | All reports |
|---|---|
| 2022 | 4.3 million |
| 2023 | 4.6 million |
| 2024 | 4.7 million |
| 2025 | 4.8 million |

## Zelle: the payment that you were talked into
![Zelle disputes in 2020: JPMorgan Chase 41,390 and 3 paid back, Wells Fargo 25,061 and 0 paid back. Share paid back in 2023: 2, 4 and 24 percent](CARD_2.png)

| Year | Bank | Disputed over scams, goods or services | Paid back in full | Share |
|---|---|---|---|---|
| 2019 | JPMorgan Chase | 14,978 | 33 | 0.22% |
| 2019 | Wells Fargo | 10,271 | 1 | 0.01% |
| 2020 | JPMorgan Chase | 41,390 | 3 | 0.01% |
| 2020 | Wells Fargo | 25,061 | 0 | 0.00% |
| 2019 | The two together | 25,249 | 34 | 0.13% |
| 2020 | The two together | 66,451 | 3 | 0.00% |

| Bank, 2023 | Share of disputes paid back |
|---|---|
| JPMorgan Chase | 2% |
| Wells Fargo | 4% |
| Bank of America | 24% |
| The three together | 12% |

If a thief sends the money, Regulation E generally leaves the loss with the bank. If the customer was tricked into sending it, the rule doesn't require a refund. Zelle belongs to Early Warning Services, which seven big banks own.

## The savings account
New York sued Capital One on May 14, 2025. These are its claims, not findings. Page 20 of the complaint shows an instruction to the staff: "You must only be reactive in mentioning 360 Performance Savings to 360 Money Market or 360 Savings account holders". New York's arithmetic: $10,000 from September 18, 2019 to October 1, 2024 earned about $186 in the old account and would have earned about $1,090 in the new one, 5.9 times as much.

A class action of savers was settled for $425 million. A judge approved it on April 20, 2026. An appeal was open on December 22, 2026, and no money goes out before it ends. New York has said that it will drop its claims if the settlement takes effect.

## The closed account
The Office of the Comptroller of the Currency, which oversees national banks, read hundreds of closure letters from the nine largest. Customers "frequently received vague account closure letters, often without forewarning, that provided little to no reason for the account closure". One notice said that "continuing a relationship is not in the best interest of either party". The office writes that banks "are not required to, and often do not, explain the basis for an account termination". It also found that all nine had policies between 2020 and September 2025 that could limit service over political or religious beliefs or lawful business. The review was ordered in the President's Executive Order of August 7, 2025.

## January 2021
The House Judiciary Committee printed the emails. On January 15, 2021 an FBI official sent Bank of America "thresholds" ahead of the inauguration: customers with purchases in Washington on January 5 and 6, with further signs, such as a hotel or Airbnb booking in the area or "ANY historical purchase [going back 6 months generally, for weapons or weapons related-vendor purchases]". On January 16 the bank wrote that it "should have something out before the end of the weekend". On January 17, a Sunday, it told the FBI to expect its filing. A witness from the FBI later recalled that 211 people in the filing met the thresholds. When the committee demanded the filing with a subpoena, the bank declined: federal law "still would prevent the Bank from disclosing certain documents".

## What the other side says
- **The banks:** these customers sent the money themselves, and the law doesn't make the bank pay. Since June 30, 2023 Zelle's rules refund some scams in which a crook poses as a bank, an agency or a service provider.
- **Capital One:** the staff were allowed to explain the better account when a customer asked, and old customers could open it. Its rate was advertised on the bank's website. Since August 2026 both accounts are reported to pay the same rate.
- **The nine banks:** all say that nobody should be refused over political or religious beliefs, and all report new or revised policies.
- **Law enforcement:** the reports work. In fiscal 2025 the FBI arrested 5,957 people in cases tied to such reports and to reports on cash.
- **The FBI in January 2021** was looking for threats to the inauguration, days after the attack on the Capitol.

## What speaks against a big reading
- No single bank is shown to do all of this. Each part is about its own bank, its own year and its own document.
- A report isn't an accusation by a court. Most customers will never be the subject of one.
- The Zelle counts of 2020 hold disputes over goods and services, too. By 2023 the three banks together paid back 12%.
- More in `LIMITS.md`.

## Sources
Every address, day and checksum: `sources.tsv`. The passages, word for word, with their pages: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` counts again from `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: the Zelle numbers are on page 31 of the Senate report, the instruction on page 20 of the complaint, the 2.8 million on page 11 of FinCEN's review.
