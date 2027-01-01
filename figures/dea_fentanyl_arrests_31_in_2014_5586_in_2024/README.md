# DEA fentanyl arrests: 31 in 2014, 5,586 in 2024

**In fiscal year 2014, 31 of the 29,549 drug arrests by agents of the Drug Enforcement Administration (DEA) were for fentanyl, 0.1%. In fiscal year 2024 it was 5,586 of 23,608, 23.7%. The share peaked in 2023 at 25.1%. Over the same ten years, heroin arrests fell from 4,852 to 633.**

![Share of drug arrests by DEA agents that were for fentanyl, every fiscal year from 2014 to 2024: 0.1% in 2014, 25% in 2023, 24% in 2024](CARD.png)

| Fiscal year | All DEA drug arrests | Fentanyl | Fentanyl, share of all | Heroin | All opioids, share of all |
|---|---|---|---|---|---|
| 2014 | 29,549 | 31 | 0.10% | 4,852 | 23.4% |
| 2015 | 31,593 | 60 | 0.19% | 6,340 | 26.1% |
| 2016 | 29,486 | 248 | 0.84% | 5,926 | 25.4% |
| 2017 | 27,223 | 697 | 2.56% | 5,452 | 26.6% |
| 2018 | 27,348 | 1,227 | 4.49% | 5,078 | 26.5% |
| 2019 | 27,543 | 1,759 | 6.39% | 4,837 | 27.0% |
| 2020 | 26,696 | 2,305 | 8.63% | 3,707 | 24.8% |
| 2021 | 28,224 | 3,138 | 11.12% | 2,661 | 22.7% |
| 2022 | 26,233 | 4,924 | 18.77% | 1,523 | 26.3% |
| 2023 | 25,110 | 6,313 | 25.14% | 922 | 30.3% |
| 2024 | 23,608 | 5,586 | 23.66% | 633 | 27.6% |

Heroin includes morphine and opium base. All opioids are heroin, fentanyl and "other opioids" such as oxycodone and hydrocodone. The shares are worked out from the counts.

## Heroin and fentanyl

![Arrests by DEA agents for heroin and for fentanyl, every fiscal year from 2014 to 2024: heroin from 4,852 to 633, fentanyl from 31 to 5,586](CARD_2.png)

Fentanyl arrests passed heroin arrests in 2021. In 2014 there were about 157 heroin arrests for every fentanyl arrest. In 2024 there were 8.8 fentanyl arrests for every heroin arrest.

## Every drug

| Drug | 2014 | 2023 | 2024 | 2014 to 2024 | 2023 to 2024 |
|---|---|---|---|---|---|
| Methamphetamine | 7,005 | 7,381 | 7,246 | +3.4% | -1.8% |
| Fentanyl | 31 | 6,313 | 5,586 | 180 times as many | -11.5% |
| Powder cocaine | 5,582 | 4,597 | 4,926 | -11.8% | +7.2% |
| Other nonopioids | 3,197 | 2,778 | 2,505 | -21.6% | -9.8% |
| Marijuana | 5,082 | 1,769 | 1,530 | -69.9% | -13.5% |
| Crack cocaine | 1,782 | 975 | 881 | -50.6% | -9.6% |
| Heroin | 4,852 | 922 | 633 | -87.0% | -31.3% |
| Other opioids | 2,017 | 375 | 301 | -85.1% | -19.7% |
| All drug arrests | 29,549 | 25,110 | 23,608 | -20.1% | -6.0% |

Methamphetamine had the most arrests in every one of the 11 years.

## What it means in plain words
- **An arrest, not a person.** Somebody whom the DEA arrested twice in a year counts twice.
- **By DEA agents, inside the United States.** State and federal cases are both in it. Arrests made only by other police are not.
- **For fentanyl** means the type of drug recorded for the arrest. The table doesn't say how an arrest with several drugs is sorted.
- **A fiscal year** runs from October 1 through September 30 and is named for the year in which it ends.

## What the other side says
- **Arrests show what agents go after.** That is right. The table measures the work of one agency. A new target and a new market look the same in it.
- **The agency makes fewer arrests, so a share grows more easily.** All drug arrests fell by 20.1%. The number of fentanyl arrests also rose on its own, by 5,555.
- **Fentanyl arrests have turned down.** In 2024 there were 727 fewer than in 2023, a fall of 11.5%. Heroin arrests fell by 31.3% in the same year.

## What speaks against a big reading
- **It isn't a measure of drug use, supply or deaths,** and it gives no reason for the change.
- **The starting year matters.** From 2014 the share rises by 23.6 points, from 2019 by 17.3, from 2022 by 4.9. From 2023 it falls by 1.5.
- **The number of arrests for all opioids together fell,** from 6,900 to 6,520, or 6%. Their share rose because all drug arrests fell faster.
- **That America traded heroin for something worse is an opinion.** The table counts arrests and doesn't weigh one drug against another.

More in `LIMITS.md`.

## Sources
- Bureau of Justice Statistics, Federal Justice Statistics, 2024, NCJ 311951, December 28, 2026: appendix table 4 (page 30), text and figures 4 and 5 (page 5), method (page 24). https://bjs.ojp.gov/document/fjs24.pdf
- Its data tables: https://bjs.ojp.gov/document/fjs24.zip
- Bureau of Justice Statistics, Federal Justice Statistics, 2023, March 2025: appendix table 4 (page 30). https://bjs.ojp.gov/document/fjs23.pdf

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again from the official rows and stops on any changed number. `python3 build/count.py --zip fjs24.zip` compares those rows with the Bureau's own workbooks. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
