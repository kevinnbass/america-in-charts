# One vehicle, one day, 35 patients, 3,000 miles on the bill

**Medi-Cal is California's health program for people with low incomes. It also covers rides to the doctor. In October 2026 the California State Auditor described one ride provider, "Transportation Provider J": one vehicle on his enrollment papers, and claims for trips of 35 patients on a single day. Nine of those trips were longer than 340 miles each. Driven separately, they make more than 3,000 miles, which is 125 miles an hour for 24 hours. In fiscal year 2024-25 he claimed more than $11 million. In the same year more than 130 ride providers received nearly $31 million more than the allowed rate, because taxis, wheelchair vans and other vehicles were billed at the rate of an ambulance.**

![The auditor's passage on one driver with the words only one vehicle, 35 beneficiaries on a single day and more than 3,000 miles on that day marked in yellow, and under it 125 mph](CARD.png)

## The numbers

| One driver, "Transportation Provider J" | Number | Page of the report |
|---|---|---|
| Vehicles on his enrollment papers | 1 | 19 |
| Patients billed for on a single day | 35 | 19 |
| Of these, trips longer than 340 miles each | 9 | 19 |
| Miles of these nine trips, driven separately | more than 3,000 | 19 |
| Other trips claimed that day | 26 | 19 |
| Miles an hour for 3,000 miles in 24 hours | 125 | our arithmetic |
| Miles claimed for one patient, almost every day for five months | more than 300 a trip | 19 |
| Paid above the allowed rate for that one patient | more than $105,000 | 19, 20 |
| Claimed for all patients, fiscal year 2024-25 | more than $11 million | 19, 20 |
| Referrals about him already on file with the state | 2 | 19 |

| All ride providers, fiscal year 2024-25 | Number | Page |
|---|---|---|
| Billed the nonemergency ambulance rate for other vehicles | more than 130 | 17 |
| Received above the allowed rate | nearly $31 million | 17 |

| What Medi-Cal allowed for a mile, 2024-25 | Dollars | Page |
|---|---|---|
| Car, taxi, bus or other ordinary ride | 1.30 | 18 |
| Wheelchair van or litter van | 1.50 | 18 |
| Nonemergency ambulance | 3.55 | 18 |

![Bars of the allowed rate per mile: car or taxi 1.30 dollars, wheelchair van 1.50, nonemergency ambulance 3.55](CARD_2.png)

## What it means in plain words
Medi-Cal covers two kinds of planned rides: ordinary ones for patients who have no other way to get there, and medical ones, in a wheelchair van or an ambulance, for patients who can't use an ordinary vehicle. Each has its own price per mile.

The driver's ordinary rides were paid at $3.55 a mile instead of $1.30. That is $2.25 too much for every mile.

The price is one thing and the miles are another. The health plan that paid him had told its providers to use the wrong price. The auditor writes that neither the plan nor the state's Department of Health Care Services, which runs Medi-Cal, recognized "the mistaken billing rate or the extreme mileage" (page 19).

For ordinary rides the usual limit is four round trips a month for certain rides. For more, the policy asks for a paper from the ride provider that the patient said they were needed (page 21).

## What the other side says
- **The rate was the health plan's mistake.** The plan "had erroneously instructed providers to make claims at the nonemergency ambulance rate" (page 19).
- **The trips have to be investigated first.** A specialist of the department told the auditor that it would need "a full investigation to confirm that the trips occurred as reported and that the claims were compliant with Medi-Cal policy" (page 19).
- **The department says that it saw the risk itself** and is tightening the rules: plans are to review trips beyond set limits of miles, frequency and kind of service (pages 37 and 38). It agreed that "proactive research and investigation in this specific area" is appropriate (page 37).
- **The department disagrees with the label.** It does not accept that its oversight of payments belongs on the auditor's high-risk list (pages 23 and 38).
- **Known overpayments are taken out** when the state sets what it pays the plans in later years (pages 24 and 25). The auditor answers that this does not protect the state from overpayments that nobody has detected (page 4).

## What speaks against a big reading
- **Claimed is not driven.** The 3,000 miles are on the claims. Whether the trips took place is not established, and the report does not call this driver's claims a fraud.
- **One by one is the auditor's assumption.** Two patients in the vehicle at once, or a second vehicle that is not on the papers, would change the miles of that day.
- **He is one example,** picked because his billing stood out. He does not stand for all ride providers.
- **The $11 million is what he claimed,** not what was overpaid. It can't be added to the $31 million. The report has a second sum of more than $11 million, billed by three other providers together (pages 11 and 12). The two must never be added.
- **The $31 million went from health plans to ride providers.** The state pays the plans a fixed amount per patient, so it is not shown that the state lost the same sum.
- **A complaint against him was not proven.** It alleged that he offered patients payment and gifts for requesting rides they didn't need (page 19). The plan suspected "potential fraud, waste, or abuse" but "could not substantiate misconduct with its available resources". It ended his contract in June 2025 "for business reasons" (page 19).
- **It is small beside the whole program,** which has about $200 billion in payments a year (page 23).

More in `LIMITS.md`.

## Sources
1. California State Auditor, "State High-Risk Program: Assessment of Department of Health Care Services Oversight of Medi-Cal Provider Payments", report 2025-605, October 15, 2026: https://www.auditor.ca.gov/wp-content/uploads/2026/10/2025-605-Report.pdf
2. The same report as a web page, with the answer of the Department of Health Care Services of October 2, 2026: https://www.auditor.ca.gov/reports/2025-605/

Addresses, days and checksums: `sources.tsv`. The sentences that the numbers come from: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` takes each number out of the auditor's sentences again and stops on a change. To compare the sentences with the report itself, save the PDF, run `pdftotext -layout 2025-605-Report.pdf report.txt` and then `python3 build/count.py --check report=report.txt`. `python3 build/draw.py` draws the cards (needs Pillow). By hand: 9 x 340 = 3,060 miles, and 3,000 / 24 = 125.
