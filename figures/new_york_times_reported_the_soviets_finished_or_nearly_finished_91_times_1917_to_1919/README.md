# The Times reported the Soviets finished or nearly finished 91 times

**From November 1917 to November 1919 The New York Times reported at least 91 times that the Soviets were at their end or close to it. The Soviets were still in power when the study closed in March 1920.**

![Twelve bars, what The New York Times reported of the Soviets from November 1917 to November 1919: power on the wane 30 times, a serious counter-revolutionary menace 20, collapse in progress 14, certain to collapse 5, tottering 5, then in red Lenin and Trotsky planning to flee 4, a fall that was imminent 3, in red already fled 3, Lenin in prison 3, Lenin planning to retire 2, desertions from the Red army 1, in red Lenin killed 1](CARD.png)

[The card in words](ALT.txt) · [The table behind it](tables/reports.tsv) · [What this page does not show](LIMITS.md)

Walter Lippmann and Charles Merz made the count. The New Republic printed it on August 4, 1920, as part of their study “A Test of the News” ([scan](https://archive.org/details/LippmannMerzATestoftheNews)). Their sentence, page 10:

> “In the two years from November, 1917, to November, 1919, no less than ninety-one times was it stated that the Soviets were nearing their rope's end, or actually had reached it.”

## The twelve kinds of report

| What the Times reported | Times | Page |
| --- | ---: | --- |
| The Soviets’ power was on the wane | 30 | 10 |
| A serious counter-revolutionary menace | 20 | 10 |
| The collapse was in progress | 14 | 10 |
| The regime was certain to collapse | 5 | 10 |
| The Soviets were “tottering” | 5 | 10 |
| Lenin and Trotsky were planning to flee | 4 | 10 |
| The fall of the Soviets was “imminent” | 3 | 10 |
| Lenin and Trotsky had already fled | 3 | 10 |
| Lenin was thrown in prison | 3 | 11 |
| Lenin planned to retire | 2 | 11 |
| Red army desertions alarmed the government | 1 | 10 to 11 |
| Lenin had been killed | 1 | 11 |

30 + 20 + 14 + 5 + 5 + 4 + 3 + 3 + 3 + 2 + 1 + 1 = 91. 13 of the 91 reports are about Lenin, or Lenin and Trotsky, themselves. The study's exact words for each row: [tables/reports.tsv](tables/reports.tsv).

The authors' verdict on the whole of the news about Russia, page 3: “a case of seeing not what was, but what men wished to see.”

## What speaks against a big reading

1. **50 of the 91 are the two milder kinds:** power “on the wane” and a “serious counter-revolutionary menace”. The study counts them as reports of “an early break-up”.
2. **The Times was often passing on what others said.** The study credits 29 of the 91 reports to sources with “some measure of authority”: men cited by name, officials, the Soviet government itself. Of the other 62 it says that the source, “where cited, is vague at best”.
3. **The authors charge no plot.** Page 3: “there is no reason to charge a conspiracy by Americans.” They write “with much admiration” for the “many excellent qualities” of the Times.
4. **The Times printed the other side, too.** In the winter of 1917–18 it had cables by which “Lenin was firm in the saddle” (page 11).

[All of it](LIMITS.md).

## Sources

| Paper | Day | For |
| --- | --- | --- |
| [Walter Lippmann and Charles Merz, “A Test of the News,” supplement to The New Republic, scan at the Internet Archive](https://archive.org/details/LippmannMerzATestoftheNews) | August 4, 1920 | every number and quotation; printed page 10 is page 12 of the PDF |
| [The same issue of The New Republic, a second scan](https://archive.org/details/newRepublic-19200804) | August 4, 1920 | the twelve counts once more |

Both were opened on January 1, 2027. The checksums of the copies that were read: [sources.tsv](sources.tsv). Who stood behind the reports: [tables/sources_of_the_reports.tsv](tables/sources_of_the_reports.tsv). Every quotation with its page: [tables/quotations.tsv](tables/quotations.tsv).

## How to check it

By hand: open the scan, go to printed pages 10 and 11, and add up the twelve numbers. Or:

```
python3 -IB build/count.py --check
python3 -IB build/count.py --check --papers FOLDER
python3 -IB build/draw.py OUT.png
```

The first adds up the counts, holds the numbers and quotations of this page against the tables and draws the card again. The second also takes each count out of the words of the saved scans, named as in sources.tsv. The third draws the card, and needs Pillow.
