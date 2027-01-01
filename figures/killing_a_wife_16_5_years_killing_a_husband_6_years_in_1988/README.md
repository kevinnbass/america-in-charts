# Killing a husband cost 6 years in prison. Killing a wife cost 16.5.

**In the 75 largest counties of the United States, in cases closed in 1988, husbands sent to prison for killing their wives got 16.5 years on average. Wives sent to prison for killing their husbands got 6. Among those whose spouse had not attacked them or threatened them with a weapon, it was 17 years and 7.**

![Average prison sentence, cases closed in 1988: husbands who killed their wives 16.5 years, wives who killed their husbands 6 years](CARD.png)

The Bureau of Justice Statistics, the statistics office of the Justice Department, published the count in September 1995.

| What | Husbands | Wives | Where in the report |
|---|---|---|---|
| Charged with killing the spouse, cases closed in 1988 (estimate) | 318 | 222 | p. iii; table 1, p. 2 |
| Arrested for first-degree murder | 69% | 71% | table 5, p. 3 |
| Not prosecuted | 11% | 16% | table 22, p. 15 |
| Pleaded guilty | 46% | 39% | table 22, p. 15 |
| Convicted of killing the spouse | 87% | 70% | p. iii; table 23, p. 15 |
| Tried by a judge or a jury (estimate) | 138 | 100 | p. iii |
| Acquitted by a judge or a jury | 6% | 31% | p. iii |
| Tried by a jury (estimate) | 91 | 59 | p. iii |
| Acquitted by a jury | 0% | 27% | p. iii |
| Convicted of killing the spouse (estimate) | 275 | 156 | p. iii; table 32, p. 18 |
| Convicted of manslaughter, not murder | 46% | 64% | p. 17 |
| Sent to prison | 94% | 81% | p. iii; table 32, p. 18 |
| Probation without prison or jail | 5% | 18% | table 32, p. 18 |
| Sentenced to life | 15% | 8% | table 32, p. 18 |
| Sentenced to death | 2% | 0% | table 32, p. 18 |
| Average prison sentence, without life and death sentences | 16.5 years | 6 years | p. iii; table 32, p. 18 |
| Average after a guilty plea, without life and death sentences | 14 years | 4 years | table 21, p. 12 |
| 20 years or more, life and death sentences included | 43% | 15% | p. iv |
| Attacked or threatened with a weapon by the victim at or around the time | 10% | 44% | p. iv; table 35, p. 21 |
| Earlier arrest or conviction for any crime | 70% | 27% | table 35, p. 21 |
| Not attacked or threatened: convicted | 88% | 86% | p. iv; p. 22 |
| Not attacked or threatened: average prison sentence | 17 years | 7 years | p. iv; p. 23 |

## What it means
The charge at arrest was first-degree murder about equally often, 69% and 71%. Wives were acquitted far more often. The Bureau gives self-defense as one likely reason: 44% of the wives, and 10% of the husbands, had been attacked or threatened with a weapon by the spouse at or around the time.

So the report also compares only the defendants who had not been attacked or threatened. There the convictions are about even, 88% and 86%. The sentences are not: 17 years and 7.

The heading over this passage reads: "No explanation for why State prison sentences were, on average, 10 years shorter for wife defendants than husband defendants".

![Only spouses who had not been attacked or threatened: convicted 88% of husbands and 86% of wives; average sentence 17 years and 7](CARD_2.png)

## What the other side says
- **Self-defense.** It can explain why more wives were acquitted or not prosecuted. The report says that the ten-year gap in sentences persists when only defendants who were alike on provocation are compared.
- **Criminal records.** 70% of the husbands and 27% of the wives had an earlier arrest or conviction for any crime. A record can lengthen a sentence. The report doesn't compare husbands and wives with like records.
- **The crime they were convicted of.** 64% of the convicted wives and 46% of the convicted husbands were convicted of manslaughter, which carries shorter sentences than murder.
- The report itself says: "Wife and husband defendants differed on factors besides provocation that might explain the 10-year difference."

## Other counts
| Paper | What it counts | Men | Women |
|---|---|---|---|
| Bureau of Justice Statistics, Violence between Intimates, November 1994 | the same 1988 cases, convictions for murder or nonnegligent manslaughter only, without life and death sentences | 17.5 years | 6.2 years |
| Bureau of Justice Statistics, Felony Sentences in State Courts, 2006, December 2009 | all murders and nonnegligent manslaughters, any victim: average maximum prison sentence | 256 months | 212 months |
| Domestic Homicide Sentencing Review, England and Wales, 2023 | murder of a partner or former partner, 81 men and 8 women: average minimum term of the life sentence | 20.8 years | 17.6 years |
| Domestic Homicide Sentencing Review, England and Wales, 2023 | the same, only murders with a starting point of 15 years, 5 women | 19 years | 14.6 years |

None of them turns the finding around, and none repeats it. The first is an earlier report on the same 1988 cases. The second covers every murder, not only spouses. The third is another country, murder alone, with 8 women; the review says that so few women prevent "any firm conclusions", and its gap is about 3 years, not 10.

## What speaks against a big reading
- These are cases closed in 1988. The report says nothing about sentences in later decades.
- Records, and the crime in the verdict, were not held equal. The numbers don't show that the sex of the defendant caused the gap.
- It is a sample: 111 husbands and 76 wives stand for an estimated 318 and 222.
- These are sentences given, not years served.
- Women fared badly in the same report: wives were the victims in 59% of the cases, and 44% of the wives who killed had been attacked or threatened around that time.

More in `LIMITS.md`.

## Sources
- **The numbers:** Bureau of Justice Statistics, Spouse Murder Defendants in Large Urban Counties, September 1995, NCJ-153256: https://bjs.ojp.gov/content/pub/pdf/spousmur.pdf
- **The earlier report:** Bureau of Justice Statistics, Violence between Intimates, November 1994, NCJ-149259: https://static.prisonpolicy.org/scans/bjs/vbi.pdf
- **All murders, 2006:** Bureau of Justice Statistics, Felony Sentences in State Courts, 2006, December 2009, NCJ 226846: https://bjs.ojp.gov/content/pub/pdf/fssc06st.pdf
- **England and Wales:** Clare Wade KC, Domestic Homicide Sentencing Review, 2023: https://assets.publishing.service.gov.uk/media/6411ce52d3bf7f79df1aa9c4/domestic-homicide-sentencing-review.pdf

Every address, day and checksum: `sources.tsv`. The sentences quoted: `sources/quotations.tsv`.

## How to check
Open the report at pages iii and iv (PDF pages 4 and 5). The averages, the jury verdicts, the attacks and the heading stand there; the page for every other number is in the table. `python3 build/count.py --check` compares the tables and this page with the numbers in `sources/` and stops on any changed digit. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow).
