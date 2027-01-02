# 23 big Minnesota hospitals had $1.08 billion left from discounted drugs in 2024. The 16 clinics for the poor had $8.1 million

**A federal law of 1992 makes drug companies sell at a deep discount to hospitals and clinics that serve many poor and uninsured patients. The law doesn't require them to pass the discount on to the patient. Minnesota makes them report what is left: in 2024 it was $1.08 billion for 23 big hospitals, after paying for the drugs and for running the program, and $8.1 million for the 16 clinics for the poor. In North Carolina, from 2020 to 2022, one treatment with a cancer drug cost a hospital with the discount an estimated $7,895. The health plan for teachers and state workers and the patient together paid $21,512.**

![Three bars for 23 big hospitals: $1.15 billion paid for the drugs, $126 million paid to run the program, $1.08 billion left after that; below, the words "no legal obligation to pass these discounts on to patients"](CARD.png)

## Minnesota, 2024

| Group | Number | Paid for the drugs | Running the program | Payments received, with estimated missing ones | Left | Share |
|---|---|---|---|---|---|---|
| **Big general hospitals** | **23** | $1,146.3 million | $126.3 million | $2,354.9 million | **$1,082.4 million** | **80.8%** |
| Small, mostly rural hospitals | 70 | $128.9 million | $22.1 million | $286.3 million | $135.4 million | 10.1% |
| Children's, rural referral and sole community hospitals | 9 | $151.1 million | $7.6 million | $250.9 million | $92.3 million | 6.9% |
| Clinics and centers for single diseases | 63 | $95.0 million | $4.9 million | $121.9 million | $22.0 million | 1.6% |
| **Clinics for the poor** | **16** | $9.4 million | $3.9 million | $21.5 million | **$8.1 million** | **0.6%** |
| All | 181 | $1,530.6 million | $164.8 million | $3,035.6 million | $1,340.3 million | 100% |

The numbers are the hospitals' and clinics' own. They are not audited. "Left" is what the report calls net 340B revenue, after the section of the law.

![26 bars, hospital by hospital, from $334.7 million down to $7.0 million](CARD_2.png)

One hospital, the University of Minnesota Medical Center in Minneapolis, had $334.7 million. All 26 names with towns are in `tables/hospitals.tsv`. Each of the first 23 on that list had more than the 16 clinics together.

## One cancer drug in North Carolina, 2020 to 2022

Pembrolizumab, average for one claim of the State Health Plan for Teachers and State Employees:

| | Hospitals with the discount | Hospitals without it |
|---|---|---|
| Claims | 1,545 | 528 |
| Cost of the drug to the hospital, estimated | $7,895 | $12,563 |
| Paid by the plan and the patient together | $21,512 | $24,299 |
| Difference | $13,617 | $11,736 |

**The hospitals without the discount were paid more for this drug, not less.** So the table doesn't show that hospitals with the discount charged teachers more than others did. It shows what stayed in the hospital after the drug was paid for. The average sales price of one treatment was $12,090, so the discount itself was about $4,195. The same table for all six drugs in the report is in `tables/cancer_drugs.tsv`: for four of them the hospitals without the discount were paid more, for two of them less.

## What it means

The discount goes to the hospital. Whether a patient gets any of it is up to the hospital. The Congressional Research Service wrote on September 10, 2026: "Covered entities may pass their discounts on to patients, but the statute does not require them to do so." The North Carolina treasurer's report says that these hospitals have "no legal obligation to pass these discounts on to patients or to invest the savings in vulnerable communities."

Federally funded health centers are in another position. Minnesota's report calls giving such a drug for free or at a reduced rate "a requirement for FQHCs that serve a high number of low-income or uninsured patients". FQHC stands for Federally Qualified Health Center. That is one reason why so little is left to them.

## What the other side says

- **The money pays for care.** The North Carolina Healthcare Association, which speaks for the hospitals: "340B savings help fund a variety of services that might otherwise be unavailable to North Carolinians". It names emergency care in rural places, cancer treatment, care for women and mobile clinics.
- **The discount was never meant for insurers.** The same association: "Congress did NOT create the 340B program for price discounts to be passed to insurance companies." It called the treasurer's picture of hospitals "false" and the report's theories "half-baked" and "funded by special interest group Arnold Ventures".
- **The hospitals need it.** The Minnesota Hospital Association wrote to the state senate in January 2025, on the first report, that two-thirds of Minnesota's hospitals ran at a loss in 2023, and that the sums are savings and not revenue.
- **No tax money pays for the discount.** The drug companies give it.

## What speaks against a big reading

- **Big hospitals treat far more people than small clinics.** Minnesota's report says that hospitals generally prescribe a greater volume of drugs. The gap between $1.08 billion and $8.1 million is above all a gap in size: the big hospitals bought drugs for $1,146.3 million, the clinics for $9.4 million, 122 times less. For each dollar spent on the drugs the hospitals had 94 cents left and the clinics 87.
- **The report doesn't say what the money was used for.** The legislature had not asked for that. The money may have paid for care of the poor.
- **The Minnesota numbers are self-reported.** More than half of those who reported used estimates for drugs given in the clinic. The department thinks that the state total is rather too low, and that the payments are "likely inaccurate" in a direction it can't tell.
- **The $7,895 is an estimate:** the average sales price less the usual discount of 34.7 percent. The real price is confidential.
- **Hospitals without the discount also keep a difference** between what a drug costs them and what they are paid.

More in `LIMITS.md`.

## Files and how to check

- `sources/minnesota_report_pages_3_7_19_20_42_43_44.pdf` and `sources/north_carolina_report_pages_5_7_17_32.pdf`: the pages with the numbers.
- `sources/*.tsv`: the rows typed out of those pages. `sources/quotations.tsv`: each quotation with its page.
- `python3 build/count.py --check` counts again and stops if a table differs. `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. Congressional Research Service, "Overview of the 340B Drug Discount Program", September 10, 2026: https://www.everycrsreport.com/files/2026-09-10_IF13311_ace9c44f1e029d6e1e43b14b833f7a4f89835e4c.pdf
2. North Carolina State Health Plan and State Treasurer, "Overcharged: State Employees, Cancer Drugs, and the 340B Drug Pricing Program", May 8, 2024: https://www.shpnc.org/documents/overcharged-state-employees-cancer-drugs-and-340b-drug-price-program/download?attachment
3. North Carolina State Treasurer, press release, May 8, 2024: https://www.nctreasurer.gov/news/press-releases/2024/05/08/state-treasurer-folwell-releases-report-finding-north-carolina-340b-hospitals-overcharged-state
4. Minnesota Department of Health, "340B Covered Entity Report", February 27, 2026: https://www.health.state.mn.us/data/340b/docs/2025report.pdf
5. North Carolina Healthcare Association, statement, May 8, 2024: https://www.ncha.org/ncha-statement-on-treasurers-340b-report/
6. Minnesota Hospital Association, letter to the state senate, January 21, 2025: https://www.lrl.mn.gov/archive/minutes/senate/2025/health/20250121/Health_20250121_MN-Hospital-Association-340B-Report-Comment-Letter.pdf
