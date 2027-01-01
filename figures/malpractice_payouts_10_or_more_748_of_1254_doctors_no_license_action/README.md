# Ten or more malpractice payouts: 748 of 1,254 doctors had no state license action on file

**By the end of 2025, 1,254 U.S. doctors had ten or more malpractice payouts on file in the National Practitioner Data Bank. For 748 of them (60%) the public file shows no state action on the license. For 506 (40%) it shows at least one.**

![1,254 dots, one for each doctor with ten or more malpractice payouts: 748 without a state license action on file, 506 with one or more](CARD.png)

| Malpractice payouts on file | Doctors | No state license action | One or more | Share without |
|---|---|---|---|---|
| 1 | 147,608 | 135,448 | 12,160 | 91.8% |
| 2 | 49,073 | 43,491 | 5,582 | 88.6% |
| 3 to 4 | 26,809 | 22,574 | 4,235 | 84.2% |
| 5 to 9 | 8,985 | 6,916 | 2,069 | 77.0% |
| 10 to 14 | 917 | 601 | 316 | 65.5% |
| 15 to 19 | 206 | 100 | 106 | 48.5% |
| 20 or more | 131 | 47 | 84 | 35.9% |
| **10 or more** | **1,254** | **748** | **506** | **59.6%** |

The count starts with the reports of September 1990 and ends with December 31, 2025.

## What it means in plain words
- **The file:** insurers and others who pay a malpractice claim for a doctor have to report it to the National Practitioner Data Bank, a federal file, and to the state licensing board (45 CFR 60.7).
- **Payout:** one report of a payment for one doctor, out of a settlement or a judgment.
- **Doctor:** MDs and DOs, residents included. The public file gives each a number and no name.
- **State license action:** what state boards have to report, such as a revocation, a suspension, probation or a reprimand. A penalty that is stayed in full isn't reported.
- **Who can look:** hospitals, licensing boards and others named in 45 CFR 60.18. HRSA, the agency that runs the file, says that it "is prohibited by law from disclosing information to the general public". The law leaves room for disclosure under state law, and a person suing a hospital can get a report if the hospital failed to ask for it as required.

## By state
![Share of doctors with ten or more payouts who had no state license action on file: Pennsylvania 88%, New York 73%, California 35%, Texas 28%, New Mexico 27%](CARD_2.png)

| State | Doctors with ten or more | No state license action | One or more | Share without |
|---|---|---|---|---|
| New York | 350 | 257 | 93 | 73.4% |
| Pennsylvania | 224 | 196 | 28 | 87.5% |
| California | 93 | 33 | 60 | 35.5% |
| Florida | 67 | 28 | 39 | 41.8% |
| Louisiana | 57 | 32 | 25 | 56.1% |
| Michigan | 49 | 22 | 27 | 44.9% |
| Indiana | 36 | 24 | 12 | 66.7% |
| Texas | 36 | 10 | 26 | 27.8% |
| Illinois | 32 | 10 | 22 | 31.2% |
| New Jersey | 27 | 22 | 5 | 81.5% |
| Puerto Rico | 26 | 22 | 4 | 84.6% |
| Kansas | 24 | 13 | 11 | 54.2% |
| New Mexico | 22 | 6 | 16 | 27.3% |
| All others | 211 | 73 | 138 | 34.6% |

The state is the one where most of the doctor's payouts belong (work state, else home state). The license action can come from any state.

## Other ways of counting ten or more
| Way | Doctors | No state license action | Share |
|---|---|---|---|
| Every payout report | 1,254 | 748 | 59.6% |
| Reports that look like the same case counted once | 973 | 582 | 59.8% |
| Without payouts by state funds | 970 | 525 | 54.1% |
| Both | 753 | 410 | 54.4% |
| Without the 18 doctors who have 50 or more | 1,236 | 744 | 60.2% |
| Only doctors whose first payout was reported in 2000 or later | 267 | 134 | 50.2% |
| Counting different years of the alleged malpractice | 265 | 148 | 55.8% |
| No adverse report of any kind, not only from states | 1,254 | 653 | 52.1% |

## What the other side says
Federal law says that a payment in settlement "shall not be construed as creating a presumption that medical malpractice has occurred" (42 U.S.C. 11137(d)). HRSA's guidebook adds that some claims "may be settled for convenience". Insurers, not boards, decide on many settlements, and doctors in risky fields are sued more often.

## What speaks against a big reading
- **Two states carry the majority.** New York and Pennsylvania have 453 of the 748. In the rest of the country it is 295 of 680, or 43%.
- **The more payouts, the more actions.** With 20 or more payouts, 64% of the doctors had a license action.
- **One case can bring several reports,** most of all where a state fund pays on top of the insurer, as in Pennsylvania. Without such payouts Pennsylvania has 47 of 60.
- **Many payouts are old.** Of doctors whose first payout was reported in 2000 or later, half had no action.
- **The file doesn't say why** there was no action, or whether a board looked at the case.

More in `LIMITS.md`.

## Sources
- National Practitioner Data Bank (NPDB) Public Use Data File (PUF), edition of December 31, 2025, U.S. Department of Health and Human Services, Health Resources and Services Administration (HRSA): https://www.npdb.hrsa.gov/resources/publicData.jsp
- Its manual: https://www.npdb.hrsa.gov/resources/PublicUseDataFile-Format.pdf
- What boards report: https://www.npdb.hrsa.gov/guidebook/EStateLicensureActions.jsp
- What payers report: https://www.law.cornell.edu/cfr/text/45/60.7
- Who can look, and what is confidential: https://www.law.cornell.edu/cfr/text/45/60.18 and https://www.law.cornell.edu/uscode/text/42/11137

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts the tables again and stops on any changed number. HRSA gives its file to everybody who accepts its Data Use Agreement. `python3 build/count.py --from FILE.csv` counts everything anew out of that file. `python3 build/draw.py` draws the cards (needs Pillow).

**Terms for the counts in `sources/`:** they are totals from HRSA's file. Its Data Use Agreement forbids using the data, alone or with other data, to identify any person or organization, and asks that whoever passes data on holds the next user to the same.
