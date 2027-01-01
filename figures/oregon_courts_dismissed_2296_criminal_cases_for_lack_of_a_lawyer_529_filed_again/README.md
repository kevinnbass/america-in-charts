# Oregon courts dismissed 2,296 criminal cases for lack of a lawyer

**From February through August 2026, Oregon courts dismissed 2,296 criminal cases because the accused had waited too long for a court-appointed lawyer. By August 31, prosecutors had filed 529 of them again (23%). These are cases, not people.**

![Oregon ran short of public defenders. Courts threw out 2,296 cases. By kind: misdemeanors 46%, class C felonies 36%, probation violations 10%, class B felonies 7%, all others less than 1%](CARD.png)

| Kind of case, February through August 2026 | Share of the 2,296 |
|---|---|
| Misdemeanors | 46% |
| Class C felonies | 36% |
| Probation violations | 10% |
| Class B felonies | 7% |
| Class A or unclassified felonies, or contempt | less than 1% |

The Oregon Public Defense Commission prints these shares rounded.

## What it means in plain words
- **The right.** A person who is charged with a crime and can't afford a lawyer has a right to one that the state provides. In Oregon the Public Defense Commission, a state agency, is responsible for it.
- **The limit.** On February 5, 2026, the Oregon Supreme Court ruled in State v. Roberts that a case must be dismissed when the state fails to provide a lawyer for more than 60 days in a row in a misdemeanor case, or more than 90 in a felony case.
- **Dismissed isn't acquitted.** The cases are dismissed "without prejudice": prosecutors can file the charges again.
- **February was the wave.** Nearly 1,300 cases were dismissed in that month. In July and August together it was 261. The commission's November report gives an average of 157 a month after February.
- **Old cases.** The courts' own budget book counts 546 dismissed cases that had been filed before 2025, among more than 1,800 dismissed from February 5 to June 30.
- **The money.** The commission received $512 million for adult trial representation and expenses in the two-year budget for 2025-27.

## Filed again
![One square for each of the 2,296 dismissed cases: 529 had been filed again by August 31, 2026, 1,767 had not](CARD_2.png)

| By August 31, 2026 | Cases | Share |
|---|---|---|
| Filed again | 529 | 23% |
| Not filed again | 1,767 | 77% |
| All dismissed | 2,296 | 100% |

Of the cases filed again, 16% were on the list of cases without a lawyer on August 31.

## By county, to June 30, 2026

| County | Dismissed | Filed again | Share filed again |
|---|---|---|---|
| Multnomah (Portland) | 1,134 | 126 | 11% |
| Washington | 424 | 54 | 13% |
| Jackson | 307 | 53 | 17% |
| Douglas | 153 | 99 | 65% |
| All others | 17 | 0 | 0% |
| Oregon | 2,035 | 332 | 16% |

## By kind, to June 30, 2026

| Kind of case | Cases |
|---|---|
| Misdemeanors | 891 |
| Class C felonies | 766 |
| Probation violations | 201 |
| Class B felonies | 166 |
| Class A felonies | 7 |
| Unclassified felonies | 3 |
| Contempt | 1 |
| All | 2,035 |

Together 942 of these 2,035 were felonies (46%).

## People waiting for a lawyer

| Day | People | How it was counted |
|---|---|---|
| February 2025 | 4,117 | the paper says nothing of warrants |
| June 30, 2026 | 1,138 | without people in warrant status |
| August 31, 2026 | 1,104 | without active warrants |
| October 31, 2026 | 897 | without people in warrant status |
| November 25, 2026 | 787 | the paper says nothing of warrants |

## What the other side says
- **The line got much shorter.** The commission counts a fall of nearly 81% from February 2025 to November 25, 2026.
- **Most of that fall had other causes.** From February through August 2026, 11,259 cases left the list of cases without a lawyer. The 2,296 dismissals were about 20% of them. Others got a lawyer or ended in another way.
- **The fall began before the ruling.** State auditors write that the number was already decreasing, and that the ruling made the decline much sharper.
- **The commission says its staffing and money are still insufficient.** It has raised caseload limits for volunteers, hired new lawyers and set up special court days for low-level cases.

## What speaks against a big reading
- **Cases, not people.** One person can have several cases, and can have one dismissed and still wait for a lawyer on another. The commission has this count only by case.
- **More than half of the total fell in the first month.** That month took in cases that had piled up before the ruling.
- **Nobody is cleared by this number.** It says nothing about guilt, and a case can come back.
- **The auditors write of people, the commission of cases.** The audit says "more than 1,400 individual's charges were immediately dismissed statewide". The commission's reports give nearly 1,300 cases for February. This page uses the count of cases.
- **The list isn't a count of lawyers.** The state audit calls it a crisis-level shortage of public defenders since 2019, but it didn't review whether the number of public defenders is sufficient.

More in `LIMITS.md`.

## Sources
- Oregon Public Defense Commission, Unrepresented Persons Update, September 9, 2026, slides 3 and 4: https://olis.oregonlegislature.gov/liz/2025I1/Downloads/CommitteeMeetingDocument/317446
- Oregon Public Defense Commission, Interim Status Report II, August 3, 2026, pages iv and 1 to 4: https://olis.oregonlegislature.gov/liz/2025I1/Downloads/CommitteeMeetingDocument/317398
- Oregon Public Defense Commission, Comprehensive Public Defense Report IV, November 30, 2026, page 6: https://olis.oregonlegislature.gov/liz/2025I1/Downloads/CommitteeMeetingDocument/318527
- Oregon Secretary of State, OPDC Oversight Does Not Ensure Effective Public Defense, report 2026-32, December 2026, pages 2 and 3 and the agency's response, page 1: https://sos.oregon.gov/audits/Documents/2026-32.pdf
- Oregon Judicial Department, Chief Justice's Recommended Budget, 2027-29 Biennium, December 2026, page 450: https://www.courts.oregon.gov/about/Documents/2027-29CJBudget.pdf

Addresses, days and checksums: `sources.tsv`. The rows and the passages they stand in: `sources/`.

## How to check
`python3 build/count.py --check` counts everything again from `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
