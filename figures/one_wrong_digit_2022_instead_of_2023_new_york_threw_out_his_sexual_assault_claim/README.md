# One wrong digit, and New York threw out a sexual assault claim

**A man in a New York prison said that a guard had sexually assaulted him twice. The claim that he filed against the State in November 2023 named the guard and gave two dates: January 20 and June 9, 2022. The year should have been 2023. In February 2024 his own lawyer pointed out the mistake and asked the State to agree to correct it. The State declined and then opposed his motion to correct it. The Court of Claims threw out the claim. On April 16, 2026, five appeals judges called the result "harsh" and upheld it.**

The accusation has not been tried in this case. The ruling speaks of "alleged" assaults, and nothing here says whether they happened.

![The two dates in the claim, January 20, 2022 and June 9, 2022, beside the dates it should have had, January 20, 2023 and June 9, 2023, with the last digit marked, and the court's sentence that the result is harsh](CARD.png)

| | The claim said | It should have said | Digits wrong |
|---|---|---|---|
| First day | January 20, 2022 | January 20, 2023 | **1** |
| Second day | June 9, 2022 | June 9, 2023 | **1** |

| When | What happened |
|---|---|
| November 2023 | He files the claim |
| February 2024 | His lawyer tells the court and the State about the wrong year, three months after filing |
| After that | The State declines to agree to a correction. He asks the court for it. The State opposes |
| November 22, 2024 | The Court of Claims refuses the correction and dismisses the claim |
| April 16, 2026 | The appeals court upholds that, five judges to none |

## What it means in plain words
Whoever wants money from the State of New York has to sue in a court of its own, the Court of Claims, and the claim has to say when the thing happened. The courts read that rule strictly. A wrong date counts as a missing one: the court then has no power over the case at all, and so no power to let the mistake be corrected either.

His argument was that he had given two exact dates "with only a one-digit mistake in the year". The judges answered: "The point is well taken." Then they wrote that the courts of the state "have consistently held" the other way, and that they saw no basis to depart from that.

## It is a rule and no accident
![Three other rulings: a notice two days off, thrown out in 2019; a notice five days off, thrown out in 2022; a claim eight days off, correction allowed in 2019](CARD_2.png)

| Ruling | What the claim was about | Date given | Right date | Days off | Outcome |
|---|---|---|---|---|---|
| May 8, 2019 | A man's death after care in a state-owned hospital | April 5, 2012 (notice) | April 3, 2012 | 2 | Thrown out |
| November 8, 2019 | Treatment of a prisoner's infected hip | May 20, 2014 (claim) | May 28, 2014 | 8 | **Correction allowed** |
| December 14, 2022 | Hot wax on a patient's face at a state dental school | October 15, 2016 (notice) | October 20, 2016 | 5 | Thrown out, one judge against |
| April 16, 2026 | This case | January 20 and June 9, 2022 | January 20 and June 9, 2023 | 365 | Thrown out |

These are rulings that the 2026 ruling itself names. In a further one, of October 18, 2023, a claim of sexual abuse in a state psychiatric center for children was thrown out because its range of dates wasn't right.

## What the other side says
- **The State has to be able to look into a claim quickly.** The law wants the date "with sufficient definiteness to enable the State to investigate the claim promptly and ascertain its potential liability".
- **The State doesn't have to let itself be sued at all.** It allows it on conditions, and the courts hold everybody to them. To change the conditions "is for the Legislature, not this Court".
- **That the State suffered no harm from the mistake doesn't help.** He argued that, too, and the judges turned it down.

## What speaks against a big reading
- **A new law exempts some claims from this rule.** Note 1 of the ruling: the Legislature "recently" exempted certain claims for injuries suffered in custody. His wasn't one of them, and his lawyer conceded that.
- **Another appeals court has let a wrong date be corrected.** In the hip case of 2019 the Fourth Department reinstated the claim. There the first notice to the State had the right date, and only the later claim was off. The 2026 ruling names it with the word "compare".
- **Corrections of other gaps have been allowed.** In 2007 the Second Department let a man complete a claim for unjust conviction, and the 2026 ruling names that one with "compare", too, next to a decision of 1967.
- **The mistake was on his side.** The ruling doesn't say who made it. Nobody disputes that the claim had the wrong year.
- **It is one case.** How many claims are thrown out over a date, the ruling doesn't say. More in `LIMITS.md`.

## Sources
1. New York Appellate Division, Third Department, "Moore v State of New York", 2026 NY Slip Op 02312, April 16, 2026: https://www.courtlistener.com/opinion/10849393/moore-v-state-of-new-york/
2. Second Department, "Matter of DeMairo v State of New York", 172 AD3d 856, May 8, 2019: https://www.courtlistener.com/opinion/4617779/matter-of-demairo-v-state-of-new-york/
3. Fourth Department, "Gang v State of New York", 177 AD3d 1300, November 8, 2019: https://www.courtlistener.com/opinion/4677417/gang-v-state-of-new-york/
4. Second Department, "Sacher v State of New York", 211 AD3d 867, December 14, 2022: https://www.courtlistener.com/opinion/9330699/sacher-v-state-of-new-york/
5. Second Department, "Musumeci v State of New York", 220 AD3d 877, October 18, 2023: https://www.courtlistener.com/opinion/9433708/musumeci-v-state-of-new-york/
6. Court of Appeals, "Kolnacki v State of New York", 8 NY3d 277, March 22, 2007, where the "harsh" sentence comes from: https://www.courtlistener.com/opinion/5639369/kolnacki-v-state/
7. Second Department, "Harris v State of New York", 38 AD3d 144, January 16, 2007: https://www.courtlistener.com/opinion/5864821/harris-v-state/

The texts were taken from a court database; days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` compares the dates digit by digit, counts the days and stops on any change. With `ruling=FILE` it also finds each quotation in a copy of the ruling that you saved yourself. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: search the ruling for "one-digit mistake", "well taken" and "harsh".
