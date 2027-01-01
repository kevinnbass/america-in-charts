# Ovarian cancer screening: 1,080 operations after false alarms, no drop in deaths shown

**In a large American trial, 3,285 women who were offered yearly screening for ovarian cancer had a false alarm, 1,080 of them had surgery, and 163 of those had at least one serious complication. Over a median of 17 years the trial showed no drop in ovarian cancer deaths: 246 among the women offered screening, 209 in a group of about the same size that got its usual care. A British trial with 202,638 women showed no significant drop, either.**

![American trial: 209 ovarian cancer deaths without screening, 246 with screening, 1,080 women with surgery after a false alarm](CARD.png)

This is about testing women who have no symptoms and no known inherited high risk. The American panel quoted below says: "Women with a family history of ovarian or breast cancer or symptoms should discuss this with their health care provider."

## The American trial (PLCO, women aged 55 to 74, assigned 1993 to 2001)
| American trial | Offered screening | Usual care |
|---|---|---|
| Women assigned | 39,105 | 39,111 |
| Of them with at least one ovary, counted in the first report | 34,253 | 34,304 |
| Ovarian cancer deaths, median 12.4 years | 118 | 100 |
| Ovarian cancer deaths, median 17 years | 246 | 209 |
| The same per 10,000 women and year | 4.4 | 3.8 |
| Women with a false alarm | 3,285 | not given |
| Surgery after a false alarm | 1,080 | not given |
| At least one serious complication of it | 163 | not given |
| Ovary removal for any reason, as reported | 1,771 | 1,304 |

The offer was a blood test (CA-125) every year for six years and an ultrasound every year for four. The gap between 246 and 209 can be chance: the rate ratio is 1.18, with a 95% range from 0.98 to 1.4.

## The British trial (UKCTOCS, women aged 50 to 74, assigned 2001 to 2005)
![British trial, per 10,000 women: early-stage cancers 28 without screening and 39 with the blood test; deaths 61 and 58](CARD_2.png)

| Group | Women | Cancers found at stage 1 or 2 | Per 10,000 women | Deaths | Per 10,000 women |
|---|---|---|---|---|---|
| Yearly blood test, ultrasound if needed | 50,625 | 197 | 38.91 | 296 | 58.47 |
| Yearly ultrasound | 50,623 | 157 | 31.01 | 291 | 57.48 |
| No screening | 101,314 | 285 | 28.13 | 619 | 61.10 |

Median of 16.3 years. In the group with the blood test, cancers of stage 1 or 2 were 39.2% more frequent than without screening (95% range 16.1% to 66.9%). Deaths didn't fall significantly in either group. The trial's researchers wrote that the reduction in late-stage cancers "was not sufficient to translate into lives saved".

## Surgery on women who didn't have the cancer, both trials
| Group | Women without the cancer | Operated on | Share | With a major complication | Share of those operated on |
|---|---|---|---|---|---|
| United States: blood test and ultrasound | 34,041 | 1,080 | 3.17% | 163 | 15.1% |
| Britain: ultrasound | 50,299 | 1,634 | 3.25% | 57 | 3.5% |
| Britain: blood test first | 50,270 | 488 | 0.97% | 15 | 3.1% |

## What it means in plain words
- **Screening** means testing people who have no symptoms.
- **A false alarm** is a test result that calls for more checks in a woman who turns out not to have the cancer.
- **Why surgery:** the American panel writes that checking an abnormal result often means removing one or both ovaries and fallopian tubes, because a small tissue sample isn't what the guidelines recommend.
- **Found earlier isn't the same as saved.** In the British trial more cancers were found early, and the trial still showed no significant drop in deaths.

## What the other side says
- **"The benefit needed more time."** After a median of 11.1 years the British curves seemed to move apart. The researchers counted on, to June 30, 2020. In the data from 2015 on alone, the hazard ratio was 1.05 for the blood test (95% range 0.86 to 1.30) and 0.99 for the ultrasound (0.80 to 1.22).
- **"Treatment is better today."** That is the researchers' own caution: most women whose cancer was found by screening were treated before many newer treatments came in, and those could have improved the outcomes.
- **"The British blood test caused far less surgery."** It did: 0.97% of the women without the cancer were operated on, against 3.25% with yearly ultrasound and 3.17% in the American trial.

## What the official panels say
- **United States, February 13, 2018:** the U.S. Preventive Services Task Force, an independent panel, recommends against screening women who have no symptoms and aren't known to have a high-risk hereditary cancer syndrome (grade D).
- **Britain, November 19, 2026:** the UK National Screening Committee doesn't recommend screening the population. It has proposed to archive the question, so that it would no longer be reviewed routinely unless new evidence comes that is likely to change the advice. The proposal is open for comment until February 11, 2027.

## What speaks against a big reading
- "No drop shown" is not "nobody was helped". The British ranges run from about 18% fewer deaths to about 10% more, so a small benefit or a small harm is possible.
- The 1,080 are 3.17% of the 34,041 women in the American screening group who didn't have the cancer, or about one in three of those with a false alarm.
- Nothing here says that screening caused deaths, or that every one of the operations was avoidable.
- The two trials don't settle what is right for women with an inherited high risk.
- More in `LIMITS.md`.

## Sources
- **American trial:** National Cancer Institute, PDQ summary for health professionals, April 9, 2025: https://www.cancer.gov/types/ovarian/hp/ovarian-screening-pdq
- **British trial:** The Lancet, May 12, 2021, pp. 2182-2193 (open access, CC BY 4.0): https://doi.org/10.1016/S0140-6736%2821%2900731-5
- **Surgery in both trials:** U.S. Preventive Services Task Force, evidence summary, February 13, 2018, tables 3 and 4: https://www.uspreventiveservicestaskforce.org/uspstf/document/evidence-summary/ovarian-cancer-screening
- **American panel:** https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/ovarian-cancer-screening
- **British panel:** https://nationalscreening.blog.gov.uk/2026/11/19/uk-nsc-consults-on-screening-for-ovarian-cancer/

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` reads the official sentences and tables in `sources/` again and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: the sentence that begins "Of the 3,285 women with false-positive results" in the National Cancer Institute's summary, and tables 2 and 3 of the Lancet article.
