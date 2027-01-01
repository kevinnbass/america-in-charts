# ICE paid $17 million for unused hotel beds in 2021, and border officials paid $4.2 million for an empty building in 2022

**Between April and June 2021, Immigration and Customs Enforcement (ICE) spent $16.98 million on unused beds at six hotels for migrant families. The fullest hotel used 45 percent of its paid beds on average, the emptiest 21 percent. In 2022, Customs and Border Protection (CBP) paid $4.2 million to keep an empty temporary building in Donna, Texas, for three months. Both numbers come from the inspector general of the Department of Homeland Security.**

![Two bars, each the beds that ICE paid for: the fullest hotel, in Phoenix, used 45 percent, the emptiest, in El Paso, 21 percent](CARD.png)

## The hotels, 2021

| What | Number | Page of the report |
|---|---|---|
| Contract with Endeavors, a faith-based nonprofit | $86.9 million | 2 |
| Beds that ICE had to pay for, used or not | up to 1,239 | 6 |
| Fullest hotel, in Phoenix, beds used on average | 45% | 6 |
| Emptiest hotel, in El Paso, beds used on average | 21% | 6 |
| **Spent on unused beds at six hotels, April to June 2021** | **$16.98 million** | 6 |

Endeavors sent ICE a proposal for the hotels "without ICE requesting such a proposal" (page 5, note 12). No other contractor was given the opportunity to submit one, not even the one that ICE was using for other hotel services in 2021 (page 6). ICE's records showed that Endeavors had no experience with the services of this contract, and only had experience providing staffing for other migrant services (page 6).

## The family centers that ICE already had

![People held on average from January to June 2021 and places under contract: Dilley 540 of 2,400, Karnes 150 of 830, Berks 6 of 96](CARD_2.png)

| Center | People held on average, January to June 2021 | Places | Percent |
|---|---|---|---|
| Dilley, Texas | 540 | 2,400 | 22.5 |
| Karnes, Texas | 150 | 830 | 18.1 |
| Berks, Pennsylvania (occupied only in January and February) | 6 | 96 | 6.3 |
| **Dilley and Karnes together** | **690** | **3,230** | **21.4** |

Page 7 of the report. The last row is added up here. ICE's guidance of March 2020 told facilities to reduce usage to 75 percent of capacity because of Covid.

## The empty building, 2022

| What | Number | Page of the report |
|---|---|---|
| The Border Patrol's Rio Grande Valley sector recommends closing it | September 2022 | 8 |
| Time on hold, empty | 3 months | 8 |
| **Paid to maintain it in that time** | **$4.2 million** | 8 |
| Reopened | end of December 2022 | 8 |

The sector gave two reasons: "the unsustainably high cost and a drastic reduction in encounters" (the report's words). CBP's leadership kept the building on hold.

People in custody in that sector, on an average day (page 9):

| July 2022 | August | September | October | November | December | January 2023 |
|---|---|---|---|---|---|---|
| 2,914 | 1,896 | 2,846 | 2,031 | 1,980 | 1,906 | 883 |

## What it means in plain words
- **Unused beds:** the inspectors took the beds under contract at each hotel, from its opening to June 30, 2021, subtracted the beds in use, and multiplied the rest by the contract's daily rate.
- **Both cases together** come to $21.18 million. The sum is made here. The two amounts are from two agencies, two reports and two years.

## What the other side says
- **ICE** rejected the finding on the contract. It said that it had used "a valid exception to competition given the urgency of the migrant crisis", that Homeland Security's procurement office had approved it, and that Endeavors was the only known qualified source able to meet the immediate needs (page 12). The inspectors answered that ICE had no supporting documents for that last point (page 13).
- **ICE** agreed to assess its need for family housing before it signs a similar contract (pages 13 and 14). It closed the last two hotels on March 31, 2022, and did not extend the contract.
- **CBP** agreed with both recommendations of the second report. One of them is to check regularly if a temporary building is still needed and worth its cost (pages 10 and 11).

## What speaks against a big reading
- ICE expected a surge. Empty beds are partly the price of being ready, and the report doesn't say how many were needed as a reserve.
- The $16.98 million covers the hotels' first weeks, up to June 30, 2021. The report gives no share for the whole contract.
- The building in Donna was used again from the end of December 2022.
- ICE said that some of the low use of its family centers was due to Covid.

More in `LIMITS.md`.

## Sources
- Department of Homeland Security, Office of Inspector General, ICE Spent Funds on Unused Beds, Missed COVID-19 Protocols and Detention Standards while Housing Migrant Families in Hotels, OIG-22-37, April 12, 2022: https://www.oig.dhs.gov/sites/default/files/assets/2022-04/OIG-22-37-Apr22.pdf
- Department of Homeland Security, Office of Inspector General, CBP Could Do More to Plan for Facilities Along the Southwest Border, OIG-23-45, August 29, 2023: https://www.oig.dhs.gov/sites/default/files/assets/2023-09/OIG-23-45-Aug23.pdf

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` takes every number again out of the text of the reports' pages in `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
