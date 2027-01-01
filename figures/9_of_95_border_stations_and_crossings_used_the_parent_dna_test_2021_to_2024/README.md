# Only 9 of 95 border posts used the DNA test for parents

**From September 12, 2021 to September 30, 2024, U.S. Customs and Border Protection (CBP) ran 314 DNA tests to check if an adult was a child's biological parent. In 45 of them (14.3 percent) the adult was not. Of the 95 Border Patrol stations and ports of entry at the Southwest border, 9 used the test. In fiscal years 2021 to 2024, CBP counted 2,666,367 people in family units there.**

![95 squares, one for each Border Patrol station or port of entry at the Southwest border: 9 used the DNA test, 86 didn't](CARD.png)

| Fiscal year | Tests | Biological parent | Not the biological parent | People in family units, Southwest border |
|---|---|---|---|---|
| 2021 (tests only from September 12) | 12 | 4 | 8 | 479,728 |
| 2022 | 207 | 178 | 29 | 560,646 |
| 2023 | 81 | 73 | 8 | 821,537 |
| 2024 | 14 | 14 | 0 | 804,456 |
| **All** | **314** | **269** | **45** | **2,666,367** |

| Border Patrol stations and ports of entry, Southwest border | Number |
|---|---|
| Used the test | 9 |
| Didn't use it | 86 |
| All | 95 |

![Bars of DNA tests by fiscal year: 12, 207, 81 and 14, of which 8, 29, 8 and 0 showed that the adult was not the biological parent](CARD_2.png)

## What it means in plain words
The test compares a cheek swab of the adult with one of the child. Agents could offer it when they suspected that an adult falsely claimed to be a child's parent. A supervisor had to approve it, and the adult had to agree.

- **Tucson.** The Tucson, Arizona, sector and field office recorded 172,355 people in family units in 2024, the most at the Southwest border, and ran no test that year.
- **Training.** A Border Patrol agent at the Tucson processing center said that agents get no formal training on spotting false family claims.
- **Officers who didn't know.** Inspectors spoke with agents and officers at eight locations. Several said that they didn't know they could offer the test.
- **The lab.** CBP ended its contract with the lab in May 2023, partly because results took too long. After that, Border Patrol sectors had to order and pay for tests one by one, at a quoted $1,081.21 each.
- **The files.** Border Patrol tested 14 people after May 2023. Four of their files mention the test, and none has the result.
- **The box.** At the San Diego sector's processing center, the inspectors photographed an unopened box of test kits with "Do Not Use" and "Do Not Open" written on it. The report doesn't say who wrote it, when or why.

![Detail of figure 4 of the report, turned and enlarged: handwriting on a cardboard box, "Familial DNA Kit, Do Not Use"](sources/figure_4_detail.png)

## What the other side says
- Officials in the Tucson sector said that agents could determine family relationships through interviews and observations.
- CBP has no legal authority to make anybody take the test.
- In July 2025 CBP agreed to two of three recommendations: a lasting way to test when needed, and new procedures with training. It said that mail-in tests were still available, and that 25 rapid test machines had been ordered with Immigration and Customs Enforcement (ICE) in May 2025. A protest against that contract had stopped the work.
- It refused the third, to track how often the test is offered, how often it is refused, and the results. "The collection of the specific information requested by the OIG is not mandated by any existing laws or authorities." It called the tracking a burden without "any discernible operational benefits" and wrote that the data would not prove any element of a crime.
- On March 31, 2026, the third recommendation was still unresolved. The other two were agreed and still open.

## What speaks against a big reading
- **14.3 percent is no rate for families.** Agents picked these cases because they were suspicious, and only adults who agreed were tested.
- **A negative test isn't proof of a crime.** It rules out a biological parent. It doesn't rule out an uncle, another relative or a legal guardian.
- **The last year had 14 tests, and all 14 matched.**
- **Tests and people are different units.** The report itself sets 314 tests against 2.7 million people and calls it about 0.01 percent. The people are counted at each encounter, so one person can be in it more than once, and fiscal 2021 began eleven months before the first test.
- **What followed the 45 tests isn't in the report.** More in `LIMITS.md`.

## Sources
- Department of Homeland Security, Office of Inspector General, "CBP's Lack of Familial DNA Testing Limits Detection of Fraudulent Relationships", OIG-25-31, July 17, 2025: https://www.oig.dhs.gov/sites/default/files/assets/2025-07/OIG-25-31-Jul25.pdf
- U.S. Customs and Border Protection, "Privacy Impact Assessment for the Operational Use of Familial DNA", September 10, 2021: https://www.dhs.gov/sites/default/files/publications/privacy-pia-cbp071-operationaluseoffamilialdna-september2021.pdf
- Department of Homeland Security, Office of Inspector General, "Semiannual Report to Congress", October 1, 2025 to March 31, 2026, pp. 34-36 and 42: https://www.oig.dhs.gov/sites/default/files/assets/SAR/2026/oig-sar-oct25-mar26.pdf

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` adds everything up again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: figure 3 on p. 6 of the report gives 4 + 8, 178 + 29, 73 + 8 and 14 + 0 tests, together 314. `sources/passages.tsv` has the sentences used, with their pages.
