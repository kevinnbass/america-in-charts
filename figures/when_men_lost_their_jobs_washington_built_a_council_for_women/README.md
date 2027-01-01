# When men lost their jobs, Washington built a council for women

**In January 2009, Barack Obama's own economists wrote that women had about 20% of the lost payroll jobs, so men had about 80%. Two months later Obama founded a White House Council on Women and Girls. The order says that women "have been seriously affected" by the crisis. It has no word on the jobs that men had lost.**

![Two bars from the report: of the jobs lost from November 2007 to November 2008, men had about 80 percent and women 20; of the new jobs forecast for the end of 2010, men 58 percent and women 42](CARD.png)

| What | Men | Women | Cutoff | Source |
|---|---|---|---|---|
| Payroll jobs lost | about 80% | roughly 20% | November 2007 to November 2008 | [1] |
| New jobs, forecast for a model plan | about 58% (2,146,000) | roughly 42% (1,529,000) | last quarter of 2010 | [1] |
| Unemployed | 9.6% | 7.6% | March 2009 | [2] |
| Payroll jobs lost in the whole recession | 71% | 29% | December 2007 to June 2009 | [5] |
| Payroll jobs after the recession | +768,000 | -218,000 | June 2009 to May 2011 | [5] |
| Fewer people at work | 2,555,000 | 743,000 | December 2007 to September 2012, household survey | [6] |

The report prints the women's shares of the lost and of the new jobs. The men's are our subtraction. For the whole recession Pew prints the men's share, and the women's is our subtraction.

## In order
- **January 9, 2009.** Christina Romer and Jared Bernstein, two economists of the incoming administration, publish a forecast [1]. Page 9: the numbers "could reflect that the stimulus package skews job creation somewhat toward women". The same page counts male workers among those who "tend to suffer disproportionately during recessions".
- **March 11, 2009.** Obama signs Executive Order 13506 [3]. The council is advisory only. All 15 heads of Cabinet departments are members. In his speech Obama says that women are the majority of students in the colleges [4].
- **February 27, 2014.** Obama founds My Brother's Keeper, for "boys and young men of color" [7].

![Three sentences of page 9 of the report with the key words marked](CARD_2.png)

## The tables
- `tables/1_new_jobs_by_industry.tsv`: the forecast of new jobs in 14 industries, for women and for men.
- `tables/2_every_number_with_its_cutoff.tsv`: every number of the post, its months and how it was counted.
- `tables/3_every_sentence_on_men_or_sons_in_the_order.tsv`: the four sentences of the order with the words "men" or "sons".

`sources.tsv` has the ten documents with their addresses, the day they were opened and a checksum of each file.

## How to check
Open page 9 of the report [1]; the two shares stand in its last paragraph. `python3 build/count.py --check` adds up the industries again, makes the subtractions and stops on any changed number. `python3 build/draw.py` draws the cards (needs Pillow).

What speaks against a big reading: `LIMITS.md`.
