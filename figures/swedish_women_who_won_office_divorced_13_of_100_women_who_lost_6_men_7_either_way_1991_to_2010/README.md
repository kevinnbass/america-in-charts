# Swedish women who won office divorced twice as often as women who lost

**Of 100 married Swedish women who ran for mayor or Parliament and won, 13 were divorced within four years of the election. Of 100 who lost, 6 were. For men it was about 7 of 100, whether they won or lost. Elections from 1991 to 2010.**

![Four bars: divorced within four years, women who lost 6 of 100, women who won 13, men who lost 7, men who won 7](CARD.png)

| | Lost | Won |
|---|---|---|
| Women | 6.1 percent | 13.2 percent |
| Men | 6.5 percent | 7.0 percent |

The numbers come from a study by two economists, Olle Folke and Johanna Rickne, published in the *American Economic Journal: Applied Economics* in January 2020. They used Sweden's registers of marriages and its lists of candidates. The published summary says that a promotion to one of these jobs "doubles the baseline probability of divorce for women, but not for men".

## What it means
The study sets winners beside losers. All of them wanted the job, and all of them were married four years before the vote. In the years before the election the marriages of later winners and later losers ended at the same pace. After it, the women who won went their own way, and the men who won did not.

The main comparison has 641 candidacies of married women and 1,246 of married men.

## In which couples it happened
![Two lines over eight years: 14 extra divorces per 100 in the fourth year where the husband was at least four years older, close to none where the two were closer in age](CARD_2.png)

Extra marriages ended for every 100, winners compared with losers:

| Years after the election | All women | All men | Women, husband at least 4 years older (95 percent range) | Women, less than 4 years apart (95 percent range) |
|---|---|---|---|---|
| 1 | 3.4 | 0.3 | 5.5 (-0.3 to 10.5) | 0.5 (-2.4 to 3.5) |
| 2 | 4.8 | 0.6 | 8.8 (2.4 to 14.9) | 0.1 (-4.1 to 4.9) |
| 3 | 7.0 | 0.6 | 11.6 (4.1 to 18.6) | 2.3 (-4.3 to 8.9) |
| 4 | 7.5 | 0.1 | 13.9 (5.9 to 22.2) | 0.1 (-6.5 to 7.0) |
| 5 | 8.4 | 1.1 | 13.6 (4.9 to 22.7) | 2.6 (-5.4 to 10.5) |
| 6 | 9.5 | 0.8 | 14.8 (5.7 to 23.8) | 3.9 (-4.6 to 12.2) |
| 7 | 10.4 | 0.4 | 16.1 (6.2 to 25.7) | 4.7 (-4.1 to 13.5) |
| 8 | 9.5 | 0.5 | 15.3 (4.9 to 25.4) | 3.5 (-5.7 to 12.7) |

The first two columns are printed in the journal's appendix (tables W3 and W4). Every value for women there is clear of zero. No value for men is.

The authors looked at a second sign, the paid leave after a birth. Where the wife had taken at least 90 percent of it, divorces rose after her victory. Where the husband had taken more, they didn't. These groups are smaller and their ranges wide. The published summary says: "women in more gender-equal couples are unaffected".

## What it wasn't
- **Her pay passing his.** "The estimated effect of a woman being promoted and surpassing her husband in earnings is basically the same as for being promoted without starting to earn more" (appendix, section W6.1). Becoming the main earner, with more than 60 percent of the couple's pay, did go with more divorces: 15 percent of 54 couples against 6 percent of 53. The authors warn that this "should not be overstated".
- **Meeting somebody new.** Of the winning women who divorced, 22 percent had married again eight years after the election. Among the women who lost it was 35 percent.

## Not only politics
Women promoted to run a company with more than 100 employees were more than twice as likely to be divorced three years later as men promoted to the same job (105 women, 715 men). Here nobody who missed the job could be compared, so it shows a difference between women and men and not what the promotion did.

## What speaks against a big reading
- **The closest elections.** They come nearest to a coin toss. With the narrowest margin the authors tried, the gap for women in the third year shrinks from 7.0 to 3.2 points and can't be told from zero. For couples still married in the election year it is 6.8 instead of 8.2, also not certain. These groups are small.
- **Mayors and members of Parliament differ.** In the third year the gap is 11 points for women in Parliament and 5 for women mayors.
- **Most marriages lasted.** 87 of 100 winning women weren't divorced within four years.
- **One country, one study.** Sweden, elections from 1991 to 2010.
- **Who left isn't in the data.** "We also lack data on which spouse initiated the divorce" (draft of 2018, note 15).
- More in `LIMITS.md`.

## Sources
- **The study, published:** Folke and Rickne, "All the Single Ladies: Job Promotions and the Durability of Marriage", American Economic Journal: Applied Economics 12 (1), January 2020, pp. 260-87, summary: https://www.aeaweb.org/articles?id=10.1257%2Fapp.20180435
- **Its online appendix:** https://www.aeaweb.org/content/file?id=11256
- **Draft of January 2019,** with the charts used here (figures 5, 9 and 11): https://bfi.uchicago.edu/wp-content/uploads/Folke-Rickne-Job-promotion-and-divorce-180315.pdf
- **Draft of February 2018:** https://www.iipf.org/papers/Folke_Rickne_Job_promotion_and_divorce_180301.pdf

Every address, day and checksum: `sources.tsv`. The sentences used, word for word: `sources/words.tsv`.

## How to check
`python3 build/count.py --check` counts again from the rows in `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow).
