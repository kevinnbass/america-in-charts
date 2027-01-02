# Washington's 2012 pat-down rule for prisons covers women, and 93 percent of the prisoners were men

**A federal rule of 2012 says that guards of the other sex may not pat down women in prisons and jails, except in an emergency. It has no such ban for men. The Justice Department wrote that men were 93 percent of the people in prison and 88 percent of those in jail. It gave two reasons: a ban for men would cost much and could limit jobs for women, and women had far more often been abused before. In juvenile facilities the same set of rules bans the pat-down by the other sex for boys and girls alike.**

![The rule's sentence with the words "of female inmates" marked; 93% of the people in prison were men; the Justice Department's reason: a ban for men "would impose significant financial costs and could limit employment opportunities for women"](CARD.png)

## The rule, place by place
| Place | Section | Women and girls: pat-down by the other sex banned | Men and boys: banned |
|---|---|---|---|
| Prisons and jails | 28 CFR 115.15(b) | yes | no |
| Community confinement, such as halfway houses | 28 CFR 115.215(b) | yes | no |
| Juvenile facilities | 28 CFR 115.315(b) | yes | yes |
| Lockups, such as police cells | 28 CFR 115.115 | no | no |

Each ban has an exception for emergencies ("exigent circumstances"). The rules describe a pat-down as "a running of the hands over the clothed body" to find contraband.

## What the Justice Department wrote, June 20, 2012, page 37134
- "The Department has chosen not to include in the final standard a similar prohibition on female staff conducting pat-down searches of male inmates."
- "a ban on cross-gender pat-down searches of male inmates would impose significant financial costs and could limit employment opportunities for women."
- "Male inmates are far less likely than female inmates to have a history of traumatic sexual abuse and are less likely to experience the retraumatization that may affect female inmates due to a cross-gender pat-down search."
- "To be sure, in adopting a one-way ban, the Department does not suggest that male inmates are less likely to have experienced cross-gender sexual abuse while incarcerated than female inmates."

## Prisoners who reported sexual misconduct by staff
| Survey | Place | Men | Women |
|---|---|---|---|
| 2008-09, quoted in the rule | prisons | 2.9% | 2.1% |
| 2008-09, quoted in the rule | jails | 2.1% | 1.5% |
| 2023-24 | prisons | 2.2% | 2.3% |

## Staff found responsible for sexual misconduct
![Women were 26% of prison officers and 31% of jail officers in 2019, and 64% of the staff found responsible for sexual misconduct in 2021-22](CARD_2.png)

| Group | Years | People | Men | Women |
|---|---|---|---|---|
| Staff found responsible for sexual misconduct | 2016-18 | 1,598 | 32.6% | 67.4% |
| The same | 2019-20 | 1,019 | 32.7% | 67.3% |
| The same | 2021-22 | 1,010 | 36.3% | 63.7% |
| Staff found responsible for sexual harassment | 2016-18 | 716 | 69.4% | 30.6% |
| The same | 2019-20 | 454 | 68.5% | 31.5% |
| The same | 2021-22 | 430 | 63.9% | 36.1% |
| Security staff in prisons | 2019 | 240,024 | 73.7% | 26.3% |
| Correctional officers in local jails | 2019 | 184,060 | 69.2% | 30.8% |

"Found responsible" means that the prison or jail looked into the case and found it more likely than not. The Bureau of Justice Statistics calls this substantiated.

## What it means in plain words
The ban protects the smaller group. For the larger one the department saw less benefit and higher costs, and the rule leaves the decision to each prison system.

## What the other side says
- Many more women in prison had been abused before. The department wrote that a pat-down by a man can bring that back. It cited a ruling of a federal appeals court of 1993 that struck down such searches of women.
- Women were less than 7 percent of federal prisoners, and they lodged 45.6 percent of the allegations of criminal sexual abuse by staff of the other sex there (2001 to 2008).
- The department wrote that in places with many female staff there could be too few male staff to search the men, and that a ban could keep women out of posts and promotions.

## What speaks against a big reading
- **Women are harmed more often for their number.** They were 31.0 percent of the victims of proven staff sexual misconduct in 2021-22, and a much smaller share of the prisoners.
- **Strip searches are different.** The same rule bans strip searches by the other sex for men and women.
- **The rule doesn't order anybody to let women search men.** A State or a prison may ban it.
- **The newest survey shows men and women about even**, 2.2 and 2.3 percent.
- **Misconduct is a wide word.** It includes relationships that both sides call willing.

More in `LIMITS.md`.

## Newest version
The annual edition of July 1, 2025 has the rule as quoted. The government's list of versions shows no later change of the section up to December 30, 2026. On December 3, 2026 the department proposed new wording for these rules. It replaces "cross-gender" by "cross-sex" and keeps "of female inmates" in the same sentence. Comments were due by January 4, 2027.

## Files and how to check
- `tables/rule_by_place.tsv`, `tables/staff_and_misconduct.tsv`, `tables/survey_of_prisoners.tsv`: every number above.
- `sources/`: the five sections of the rule as official PDFs, the quoted passages and the numbers taken out of the reports.
- `sources.tsv`: address, day and sha256 of each source.
- `python3 build/count.py --check` makes the tables again and stops on a changed digit. With `rule2012=FILE` it also looks up each quotation in a PDF that you saved yourself.
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources
1. Justice Department, "National Standards To Prevent, Detect, and Respond to Prison Rape", 77 FR 37106, June 20, 2012: https://www.govinfo.gov/content/pkg/FR-2012-06-20/pdf/2012-12427.pdf
2. 28 CFR 115.15, edition of July 1, 2025: https://www.govinfo.gov/content/pkg/CFR-2025-title28-vol2/pdf/CFR-2025-title28-vol2-sec115-15.pdf
3. Justice Department, proposed rule, 91 FR 77791, December 3, 2026: https://www.govinfo.gov/content/pkg/FR-2026-12-03/pdf/2026-24581.pdf
4. Bureau of Justice Statistics, staff cases 2021-22: https://bjs.ojp.gov/document/svraca2122st.pdf ; 2019-20: https://bjs.ojp.gov/document/svraca1920st.pdf ; 2016-18: https://bjs.ojp.gov/document/sisvraca1618.pdf
5. Bureau of Justice Statistics, prison census 2019: https://bjs.ojp.gov/content/pub/pdf/csfacf19st.pdf ; jail census: https://bjs.ojp.gov/media/65261/download
6. Bureau of Justice Statistics, survey of prisoners 2023-24: https://bjs.ojp.gov/document/csvpri2324st.pdf
