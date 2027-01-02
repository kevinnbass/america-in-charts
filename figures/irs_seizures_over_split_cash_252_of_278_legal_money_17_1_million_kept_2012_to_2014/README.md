# In 252 of 278 IRS seizures over split cash, the money was legal

**The inspector general who watches the IRS checked 278 cases from fiscal 2012 through 2014 in which the IRS had seized money because cash was split to avoid a bank report. In 252 of them (91%) the report found no evidence that the money came from an illegal source or was part of any other illegal activity. In 231 of those there was no evidence of hidden income, either, and $17.1 million was forfeited to the government.**

![278 squares, one for each case: 252 in strong color for legal money, 26 in grey for a crime behind the money](CARD.png)

## The rule
A bank must report cash transactions of more than $10,000. Splitting cash to avoid that report is called structuring. It is a crime of its own, wherever the money comes from, with a fine, up to five years in prison, or both (31 U.S.C. 5324). Property involved in it could be seized. So these seizures had a basis in the law as it stood, and in 282 of the 301 cases checked there was a warrant (report, p. 14).

The report says what the reporting rule is for: "detecting and deterring criminal behavior" (p. 2).

## The 278 cases
| Group | Cases | Percent of 278 |
|---|---|---|
| money legal, no other crime found | 252 | 91 |
| of these: tax violation established | 21 | 8 |
| of these: no evidence of hidden income | 231 | 83 |
| crime behind the money | 26 | 9 |
| all cases that could be judged | 278 | 100 |

![The report's sentences on pages 9 and 10, key words marked in yellow](CARD_2.png)

## Whose money it was
| The 252 cases with legal money | Cases | Percent of 252 |
|---|---|---|
| money of a business | 210 | 83 |
| money of an individual | 42 | 17 |
| from savings | 19 | 8 |
| from a loan, gift or inheritance | 14 | 6 |
| other | 9 | 4 |
| cash paid in | 205 | 81 |
| cash taken out | 41 | 16 |
| both, or not determined | 6 | 2 |

Percents are worked out here; the report prints 3 for the last line. The businesses were shops, wholesalers, restaurants, gas stations, car businesses and others that handle cash.

## One farm
A dairy farmer from Maryland told Congress in February 2015 that a bank teller had said to his wife: "Well, next time, just keep it under $10,000, and I don't have to fill out a form." She did. In February 2012 about $63,000 was seized. The couple settled and gave up $29,500. The Justice Department granted their petition for that money in June 2016. In the hearing of 2015 he gave the sums from memory as 66 (thousand), "around $62,000" plus a later deposit of $5,000, and $29,000; the figures used here are those of the written petition. The report doesn't say whether this farm is one of the 278 cases.

## What came after
- **October 17, 2014:** the IRS said that it would no longer seize money from a legal source for structuring alone, absent "exceptional circumstances". The Justice Department followed in March 2015.
- **From June 2016:** the IRS wrote to owners that they could ask for their money back. By June 2018 all petitions were decided:

| Decided by | Petitions | Granted | Denied | Million dollars returned |
|---|---|---|---|---|
| IRS | 208 | 174 | 34 | 9.9 |
| Justice Department | 256 | 41 | 215 | 1.9 |
| all | 464 | 215 | 249 | 11.8 |

The Justice Department declined to return $22.2 million. It gave as reasons, among others, criminal convictions, other crimes and splitting that went on after the seizure. The IRS had recommended granting 194 of those 256. These petitions reach back to October 2009 and are not the 231 cases above; the hearing's record doesn't say how much of the $17.1 million went back. If all of the $11.8 million had belonged to those 231 cases, $5.3 million would still not have come back.
- **July 1, 2019:** section 1201 of the Taxpayer First Act. The IRS may seize property for structuring only if it came from an illegal source or the cash was split to hide the breach of another criminal law. The owner gets a notice within 30 days and can ask for a hearing. The 2024 edition of the U.S. Code has the same words.

## Civil seizures over split cash, by fiscal year
| Fiscal year | Investigations | Assets seized | Million dollars, each year's own |
|---|---|---|---|
| 2012 | 241 | 513 | 41.0 |
| 2013 | 227 | 464 | 51.6 |
| 2014 | 171 | 411 | 31.8 |
| 2015 | 22 | 56 | 6.2 |

## What the other side says
The IRS disagreed with the $17.1 million finding: "Structuring investigations are not required to be tied to illegal source of funds. The audit incorrectly made this distinction throughout the report" (pp. 12-13). Its answer also says that its program "never violated the structuring laws and related forfeiture provisions" (p. 55). It agreed to the recommendation on giving money back, and pointed to its petitions. Its commissioner told Congress in 2015 that in 60 percent of the cases nobody comes forward for the money.

## What speaks against a big reading
- Splitting cash to avoid the report was and is a crime, also with legal money.
- In 166 of 229 interviews the owner admitted keeping transactions under $10,000 on purpose, and in 39 the owner said that the aim was to keep them from the government.
- "No evidence" is not proof of the opposite. The report says that the pattern in many cases "may indicate tax avoidance", and that in most of the 231 cases there was no evidence that the IRS had looked into a tax crime.
- In 23 more cases the source of the money couldn't be determined.
- Part of the money went back later. More in `LIMITS.md`.

## Sources
- **The cases:** Treasury Inspector General for Tax Administration, report 2017-30-025, March 30, 2017: https://www.tigta.gov/sites/default/files/reports/2025-08/201730025fr.pdf
- **The farmer and the commissioner:** House hearing, February 11, 2015: https://waysandmeans.house.gov/wp-content/uploads/2016/10/20150211OS-Transcript.pdf
- **The farm's petition:** https://waysandmeans.house.gov/wp-content/uploads/2016/10/20160525OS-SFRs.pdf
- **The petitions:** House hearing, June 20, 2018: https://waysandmeans.house.gov/wp-content/uploads/2018/12/20180620-OS-Transcript-.pdf
- **The law of 2019:** https://www.govinfo.gov/content/pkg/PLAW-116publ25/pdf/PLAW-116publ25.pdf

Every address, day and checksum: `sources.tsv`. The passages, word for word with their pages: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` takes the numbers out of the passages again and stops on any changed digit. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open the report and read pages 8 to 10.
