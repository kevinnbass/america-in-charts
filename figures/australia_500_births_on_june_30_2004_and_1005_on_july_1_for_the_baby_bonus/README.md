# Australia's baby bonus: 500 births on June 30, 2004, and 1,005 on July 1

**In May 2004 Australia announced a bonus of 3,000 Australian dollars for every baby born from July 1, 2004 on. On June 30 there were 500 births. On July 1 there were 1,005, the most on any of the 10,958 days from 1975 to 2004. These births were moved, not added: the bonus had been announced seven weeks before.**

![Births a day in Australia from June 3 to July 28, 2004: 500 on June 30, 1,005 on July 1](CARD.png)

| Day or days | Births |
|---|---|
| June 30, 2004, a Wednesday | 500 |
| July 1, 2004, a Thursday | 1,005 |
| July 2, 2004, a Friday | 928 |
| Last seven days of June | 3,978 |
| First seven days of July | 5,367 |
| Average weekday, 1975 to 2004 | 733 |
| Average weekend day, 1975 to 2004 | 519 |

All 56 days of the chart: `tables/1_births_a_day_2004.tsv`.

## How many births were moved
The authors compare the weeks before and after July 1 with the same weeks of other years.

| Days before and after July 1 | 2004, bonus of 3,000 begins | 2006, bonus rises by 834 |
|---|---|---|
| 7 | 737 | 433 |
| 14 | 920 | 616 |
| 21 | 1,067 | 697 |
| 28 | 1,170 (6% of births) | 687 (4% of births) |

- **Mostly planned deliveries.** Virtually all of the drop in June was in cesareans and induced births. Of the rise in July, half were cesareans, three-tenths were births that weren't induced, and two-tenths were induced.
- **One doctor's week.** The study cites a television report of July 1, 2004: one obstetrician had one planned delivery in the last three days of June and 14 in the first two days of July.
- **Heavier babies.** Babies born in the first week of July weighed 75 grams more on average than those of the week before, in the three states and territories that gave data. The study found no rise in infant deaths that its data could show.

## Did the bonus bring more babies in the end?
![Births per woman in Australia, 1995 to 2025: 1.77 in 2004, 1.98 in 2008, 1.50 in 2025](CARD_2.png)

The studies differ.

| Study | What it says |
|---|---|
| Parr and Guest, 2011 | The effects of the bonus and of a child care rebate "are slight" |
| Sinclair, Boymal and de Silva, 2012 | About 119,000 births from the bonus, at about 39,000 Australian dollars per extra child |
| e61 Institute, 2025 | 6.5% more births, about 16,250 in the first year. Mothers exposed to the bonus had 6.8% more children by 2022. About 50,000 Australian dollars per extra birth, in 2004 dollars |

Births per woman went from 1.75 in 2003 to 1.98 in 2008, then fell in every year to 2013, while the bonus was still paid. The bonus ended on March 1, 2014. From then on, families eligible for a family benefit got an extra payment instead, 2,000 Australian dollars for a first child. In 2025 it was 1.50. Every year: `tables/3_births_per_woman.tsv`.

Peter Costello was the treasurer who introduced the bonus. In an interview of November 2, 2025 he said: "The most important thing was not the bonus itself." And: "I think it was the message that made the difference." He also said there that he thinks the bonus had an effect, and that it wasn't made to raise births.

## What speaks against a big reading
- **The jump on July 1 says nothing about how many children people have.** It shows when they were born.
- **The newest study does find more births later,** and more children per mother, not only earlier ones.
- **The fall after 2008 has no single known cause here.** From January 2009 the bonus had an income limit, and it was paid in installments. The chart shows the years, not a reason.
- **The old rules paid something, too.** Before July 2004 there were a tax refund and an allowance of 842.64 Australian dollars for eligible families. So 3,000 wasn't the full difference for every family.

More in `LIMITS.md`.

## Sources
- Joshua Gans and Andrew Leigh, "Born on the first of July: An (un)natural experiment in birth timing", Journal of Public Economics 93 (2009), pp. 246-263: http://andrewleigh.org/pdf/BabyBonus.pdf
- World Bank, births per woman, Australia, December 16, 2026
- Informed Decisions, November 24, 2026, with the count of the Australian Bureau of Statistics for 2025
- e61 Institute, release of October 7, 2025
- Nick Parr and Ross Guest, Demographic Research 25, article 6, 2011
- Department of Social Services, "A more sustainable family payments system", May 14, 2013
- Peter Costello in The Joe Walker Podcast, November 2, 2025, transcript

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts again and stops on a changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
