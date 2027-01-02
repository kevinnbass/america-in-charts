# A pregnant Amazon worker asked for a chair in April 2025. In June she was fired

**By her lawsuit, a pregnant worker at Amazon's warehouse in Rochester, New York, asked for a seat in early April 2025. A manager told her: "If I give you a chair, I have to give everybody else a chair." On or about June 16 she was taken from the warehouse in a wheelchair and on to a hospital, on June 17 Amazon warned her by email that she could be fired, and on June 22 it fired her. Letting a pregnant worker sit is one of four things that the government's rule calls reasonable "in virtually all cases". Amazon says that the accounts in the lawsuit "contain inaccuracies and omit important details". No court has ruled on them.**

![The manager's words, cut from the complaint: No, because you don't have an accommodation. If I give you a chair, I have to give everybody else a chair. Below them four dates of 2025: April, she asks for a chair; June 16, out in a wheelchair, to a hospital; June 17, warned that she could be fired; June 22, fired](CARD.png)

## The time line, as the lawsuit tells it

| Day | What happened | Point | Page |
|---|---|---|---|
| September 2024 | Amazon hires her as a picker, a job of carrying heavy boxes and climbing ladders | 77 | 19 |
| Early April 2025 | She asks for a seat, extra breaks, no squatting again and again, no ladders, and a limit of 15 pounds | 81 | 20 |
| While she waits | She feels lightheaded and pleads with a manager for a seat. He says no | 84 | 20 |
| About April 23 | She hands in her medical provider's paperwork | 87 | 21 |
| About a week later | Amazon approves four extra breaks of 15 minutes a day, but no chair | 87 | 21 |
| A few days after May 1 | Amazon formally approves the rest and makes her a packer. She still has to stand for long periods, squat and lift heavy boxes | 88 | 21 |
| May and June | The approved breaks are taken off her unpaid time off | 90 | 22 |
| About June 16 | Severe abdominal pain after lifting. She is wheeled out in a wheelchair in view of supervisors and taken to a hospital | 92 | 22 |
| About June 17 | Amazon sends a "Termination Warning Email" | 93 | 22 |
| About June 18 | Severe vomiting. She calls out of work with a doctor's note of the same day. Her last few hours are deducted | 96 | 23 |
| June 22 | Amazon fires her over her negative balance of unpaid time off | 97 | 23 |

From her paperwork to the firing: 60 days. From the hospital to the firing: 6 days.

## The words

| Who | What it is about | The words | Where |
|---|---|---|---|
| A manager, by the lawsuit | Her plea for a seat | "No, because you don't have an accommodation. If I give you a chair, I have to give everybody else a chair." | Complaint, point 84 |
| Amazon, by the lawsuit | Why the day of the hospital cost her hours | She had "worked partially that day." | Complaint, point 94 |
| The Equal Employment Opportunity Commission (EEOC), by the lawsuit | Another plaintiff's charge, February 3, 2026: reasonable cause that Amazon | "has discriminated against a nationwide class of female warehouse associates, based on their pregnancy" | Complaint, points 15 and 159 |
| The government's rule | Water, restroom breaks, sitting or standing, breaks to eat and drink | "in virtually all cases, result in a determination that the four modifications are reasonable accommodations" | 29 CFR 1636.3(j)(4) |
| Amazon's spokesperson | The accounts of the women who sued | "contain inaccuracies and omit important details" | The Next Web, September 9, 2026 |
| Amazon's spokesperson | Requests because of a pregnancy | "approved more than 99.9% of requests in the last year" | The Next Web, September 9, 2026 |

## What it means

Amazon gives its warehouse workers a bank of unpaid hours off. Who falls below zero can be fired. By the lawsuit, breaks that Amazon had approved, and the hours in the hospital, came out of that bank. A yes to the request and a minus for using it led to the same end: she lost the job.

An "accommodation" is a change at work that the employer has approved because of a pregnancy or an illness. The Pregnant Workers Fairness Act of 2022 makes employers grant reasonable ones unless they cause an undue hardship. The rule under it names four that nearly always have to be granted. Sitting down is one.

She wasn't the only one who asked to sit. A second plaintiff says that a manager refused to let her sit in an available chair, that she left work early about four times for the emergency department, and that she got the notice of her firing on April 2, 2025 (points 150 to 155). A third says that managers refused her a seat from February to April 2026 (point 171).

## What the other side says

- **Amazon** calls the accounts inaccurate and incomplete. It says that it grants changes at work because of a pregnancy to "tens of thousands of employees annually" and approved more than 99.9 percent of requests in the last year.
- **In court** Amazon asked on November 2, 2026, for a conference before a motion. The judge set dates for a motion to dismiss. The plaintiffs filed an amended complaint on December 2, 2026, with a fifth plaintiff. Amazon had until December 20, 2026, to answer it or to serve a motion to dismiss it. On December 22, 2026, Law360 reported that Amazon had urged the judge to narrow the suit substantially. Its headline: "Amazon Says Its Policies Don't Single Out Pregnant Workers".

## What speaks against a big reading

- **It is one side's account.** The events come from her complaint. A court has neither confirmed nor rejected them.
- **"Reasonable cause" is no verdict.** It is the finding of an agency after a charge, and here it is known from the complaint.
- **Amazon did say yes, on paper.** By the lawsuit itself it approved breaks within about a week of her paperwork and the rest in early May.
- **The reason given for the firing was her hours, not her pregnancy.**
- **The law itself was in court.** The Pregnant Workers Fairness Act is one part of a spending law of December 2022. On November 20, 2026, a federal appeals court ruled that the House had passed that law without enough members present. It upheld an order that keeps the federal government from enforcing the Act, and "only against Texas", the State as an employer. This warehouse is Amazon's, in New York.
- **Five plaintiffs are no rate.** They don't show how often this happens at Amazon.

More in `LIMITS.md`.

## Files and how to check

- `tables/time_line.tsv` and `tables/quotations.tsv`: the days and the quotations, with point, page and address.
- `sources.tsv`: the sources. `sources/dates.tsv` and `sources/quotations.tsv`: what the tables are made from. `sources/complaint_page_20_point_84.png`: the two lines of the complaint that are on the card.
- `python3 build/count.py --check` makes the tables again and stops on a change. With `complaint=FILE.txt` and so on it looks up each quotation in a text that you saved yourself.
- `python3 build/draw.py` draws the card (needs Pillow).

## Sources

1. U.S. District Court, Eastern District of New York, "Class Action Complaint & Jury Demand", Barclay et al. v. Amazon.com Services, LLC, No. 1:26-cv-05531, September 8, 2026: https://ecbawm.com/wp-content/uploads/2026/09/Amazon-Dkt.-1-Complaint-9.8.26.pdf
2. U.S. Equal Employment Opportunity Commission, 29 CFR 1636.3, edition of July 1, 2025: https://www.govinfo.gov/content/pkg/CFR-2025-title29-vol4/pdf/CFR-2025-title29-vol4-sec1636-3.pdf
3. The Next Web, "Amazon accused of systematically denying pregnant warehouse workers chairs and breaks", September 9, 2026: https://thenextweb.com/news/amazon-pregnancy-discrimination-class-action
4. Civil Rights Litigation Clearinghouse, the case and its docket: https://clearinghouse.net/case/48443/
5. Law360, "Amazon Says Its Policies Don't Single Out Pregnant Workers", December 22, 2026, headline and first sentence: https://www.law360.com/employment-authority/discrimination/articles/2569736
6. U.S. Court of Appeals for the Fifth Circuit, Texas v. Blanche, No. 24-10386, November 20, 2026, pages 4 and 41: https://www.ca5.uscourts.gov/opinions/pub/24/24-10386-CV1.pdf
7. Unified Agenda, 3046-AB36, the plan to revise the rule: https://www.reginfo.gov/public/do/eAgendaViewRule?pubId=202510&RIN=3046-AB36
