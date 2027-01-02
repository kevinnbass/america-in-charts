# A $5,000 birth center in Georgia needed a hospital's signature. The three hospitals nearby didn't sign

**In August 2021 a mother from the Augusta area asked Georgia for a permit to open a birth center. By her complaint she planned to charge $5,000 for an uncomplicated birth without insurance; the three local hospitals charged $7,371, $15,024 and $22,552. Georgia's rules asked for a written agreement with a hospital. Two of the hospitals wrote to the state against her center, and none of the three signed. On December 22, 2021, the state said no. The missing signatures were one of the reasons. Georgia changed its law in 2024. In January 2026 the hospitals still hadn't signed, and the center wasn't open.**

![Four bars from zero: her birth center $5,000, hospital A $7,371, hospital B $15,024, hospital C $22,552. Below them a sentence of her complaint, marked in yellow: getting permission from their direct competitors: hospitals](CARD.png)

The case is *Chubb v. Noggle*, No. 1:22-cv-03289, in the federal court in Atlanta. Katie Chubb founded the Augusta Birth Center and has told her story in public.

## The charges

| Who | On the card | Charge | More than hers |
|---|---|---|---|
| Augusta Birth Center, planned | Her birth center | $5,000 | |
| University Health Care System (now Piedmont Augusta) | Hospital A | $7,371 | $2,371 |
| AU Medical Center | Hospital B | $15,024 | $10,024 |
| Doctors Hospital of Augusta | Hospital C | $22,552 | $17,552 |

Point 29 of her complaint gives the $5,000 and the three differences, from the state's Annual Hospital Questionnaire of 2020. The three sums are ours.

## What happened

| Day | What happened | Where |
|---|---|---|
| August 23, 2021 | She applies: 821 pages | Complaint, point 47 |
| Afterwards | Two hospitals write to the state against it: their own services are enough | Complaint, points 49 and 50 |
| By the decision | All three local hospitals refuse the agreement | Complaint, point 51 |
| The day she filed | One hospital that had agreed pulls out | Institute for Family Studies |
| December 22, 2021 | The state says no | Complaint, point 52; order, page 3 |
| August 16, 2022 | She sues | Order, page 4 |
| February 24, 2023 | A federal judge dismisses the case for lack of standing and doesn't reach the merits | Order, page 14 |
| April 2024 | Georgia changes its law: no more old permit for birth centers, on conditions. In July both sides ask the appeals court to end the suit | House Bill 1339, lines 732 to 763 |
| January 7, 2026 | The hospitals still haven't signed; the center is in "legal limbo" | The 19th |
| April 8, 2026 | The state's list of licensed facilities has four birthing centers: two in Atlanta, one in Savannah and one in Forsyth. None is in Augusta | Copy of the list |
| April 30, 2026 | The state posts the final version of a changed rule on transfer, 111-8-7-.07 | Public notices |
| October 9, 2026 | The state posts the final version of changed birth center rules, 111-8-7 | Public notices |

## What it means

A birth center takes women with low-risk pregnancies, outside a hospital. Midwives run the births and a doctor supervises. Hospitals nearby do births, too, so they compete for the same mothers.

Georgia asked a new center for "a written agreement for transfer and emergency services with a backup hospital(s)". One hospital was enough. But all of them were competitors, and a hospital could say no.

Hospitals in Medicare that have an emergency department must examine anybody who comes, and treat or properly transfer a woman in labor when there is an emergency, with or without such an agreement (42 U.S.C. 1395dd).

By a survey of October 2025, 18 states asked for a formal written transfer agreement with a hospital, and 17 states had no birth center.

## What the other side says

- **The state** says that the application failed on three more points: being part of a regional system of care for births, proof of agreements with ambulances, and fitting the state's health plan (order, page 4, note 4).
- **The two hospitals** wrote, by her complaint, that her services weren't needed because theirs served the area adequately.
- **The reason for the paper:** a birth can go wrong in minutes, and an agreement settles beforehand where a mother or a baby goes.

## What speaks against a big reading

- **It is mostly her side's account.** The judge took the facts of the complaint as true only for that one motion.
- **She lost in the first court.** The judge found that her application had failed on other points, too, so a ruling on the signature wouldn't have helped her.
- **The $5,000 was a plan.** The center never opened, and a charge isn't what a patient ends up paying.
- **The survey comes from the law group that represented her.**
- **Others got through.** One of Georgia's four licensed birth centers, in Atlanta, got its license in September 2025, after the change of the law.
- **The rules have moved since.** The law of 2024 accepts doctors with admitting privileges at a hospital in place of an agreement, and it says that hospitals "shall not unreasonably deny" one. The state changed its birth center rules in April and in October 2026. What is said here about the signatures is as of January 2026.

More in `LIMITS.md`.

## Files and how to check

- `tables/prices.tsv`, `tables/time_line.tsv`, `tables/quotations.tsv`: the charges, the days and the quotations, with place and address.
- `sources.tsv`: the sources. `sources/`: what the tables are made from.
- `python3 build/count.py --check` makes the tables again and stops on a change. With `complaint=FILE.txt` and so on it looks up each quotation in a text that you saved yourself.
- `python3 build/draw.py` draws the card (needs Pillow).

## Sources

1. Complaint, Chubb v. Noggle, August 16, 2022: https://pacificlegal.org/wp-content/uploads/2022/08/2022-08-17-chubb-v-boyd-stamped-complaint.pdf
2. Opinion and Order, February 24, 2023: https://www.govinfo.gov/content/pkg/USCOURTS-gand-1_22-cv-03289/pdf/USCOURTS-gand-1_22-cv-03289-0.pdf
3. Institute for Family Studies, "The Battle for Birth Centers", January 14, 2026: https://ifstudies.org/blog/labor-of-love-one-womans-fight-to-give-women-more-birth-options
4. Pacific Legal Foundation, "State Regulation of Birth Centers: A 50-State Survey of Women's Birth Freedom", October 14, 2025: https://pacificlegal.org/research/state-regulation-of-birth-centers/
5. Georgia General Assembly, House Bill 1339, as passed: https://www.legis.ga.gov/api/legislation/document/20232024/228450
6. The 19th, "Freestanding birth centers are closing as maternity care gaps grow", January 7, 2026: https://19thnews.org/2026/01/freestanding-birth-centers-closing-maternity-care-gaps/
7. Georgia, rule 111-8-7-.07, version of 2020: https://www.law.cornell.edu/regulations/georgia/Ga-Comp-R-Regs-R-111-8-7-.07
8. Georgia, rule 111-2-2-.25, repealed: https://www.law.cornell.edu/regulations/georgia/Ga-Comp-R-Regs-R-111-2-2-.25
9. Georgia Department of Community Health, public notices: https://dch.georgia.gov/meetings-notices/public-notices
10. 42 U.S.C. 1395dd, edition of 2023: https://www.govinfo.gov/content/pkg/USCODE-2023-title42/pdf/USCODE-2023-title42-chap7-subchapXVIII-partE-sec1395dd.pdf
11. Georgia Department of Community Health, facility search: https://forms.dch.georgia.gov/hfrd/FACSEARCH.aspx
