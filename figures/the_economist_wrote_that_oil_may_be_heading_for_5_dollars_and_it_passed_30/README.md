# The Economist wrote that oil may be heading for $5. It passed $30.

**March 1999: “We may be heading for $5.” October 2000: $36.**

![Thirteen bars, West Texas oil in dollars a barrel, every second month: $12 in February 1999, then in red the $5 that The Economist wrote of in March 1999, then $17 in April 1999, $26 in December 1999, $33 in October 2000 and $28 in December 2000](CARD.png)

[The card in words](ALT.txt) · [The table behind it](tables/oil.tsv) · [What this page does not show](LIMITS.md)

In March 1999 oil had fallen by half in two years. The Economist wrote: “Yet here is a thought: $10 might actually be too optimistic. We may be heading for $5.” ([full copy of the article, March 8, 1999](https://casi.org.uk/discuss/1999/msg00181.html)).

West Texas oil averaged $12 a barrel that February. It averaged $17 in April, $26 in December and $33 in October 2000. By October 12, 2000 it had reached $36 ([Oil & Gas Journal](https://www.ogj.com/general-interest/companies/article/17221237/outlook-for-oil-in-new-century-remains-solid-despite-bouts-of-volatility)).

## What speaks against a big reading

1. **It wrote “may”.** And for prices “to be halved again”, it said, there needed to be “a shift in the policy of the world's biggest producer, Saudi Arabia”.
2. **Others saw a glut of oil, too.** Oil & Gas Journal wrote that The Economist's cover title, “Drowning in Oil”, “expressed a worldwide consensus for that particular moment”.
3. **It is one article about one price.** It doesn't measure the magazine's other forecasts.

[All of it](LIMITS.md).

## Every month of the two years

West Texas oil, monthly average, dollars a barrel. Bold: on the card.

| Month | 1999 | 2000 |
| --- | ---: | ---: |
| January | 12.5 | 27.3 |
| February | **12.0** | **29.3** |
| March | 14.7 | 29.9 |
| April | **17.3** | **25.8** |
| May | 17.8 | 28.8 |
| June | **17.9** | **31.9** |
| July | 20.1 | 30.0 |
| August | **21.3** | **31.3** |
| September | 23.9 | 33.9 |
| October | **22.6** | **33.0** |
| November | 24.9 | 34.4 |
| December | **26.1** | **28.4** |

Five monthly averages of 2000 are above $30: June, August, September, October and November.

## Sources

| Paper | Day | For |
| --- | --- | --- |
| [World Bank, Commodity Price Data (The Pink Sheet), monthly](https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/related/CMO-Historical-Data-Monthly.xlsx) | updated December 2, 2026 | the price of every month; sheet Monthly Prices, column E |
| [The Economist, “Cheap Oil: The next shock?”, full copy in the archive of the Campaign Against Sanctions on Iraq](https://casi.org.uk/discuss/1999/msg00181.html) | March 8, 1999 | what The Economist wrote |
| [Oil & Gas Journal](https://www.ogj.com/general-interest/companies/article/17221237/outlook-for-oil-in-new-century-remains-solid-despite-bouts-of-volatility) | January 1, 2001 | the $36, and the cover of March 6, 1999 |
| [EU Referendum](https://eureferendum.blogspot.com/2008/05/what-do-they-know.html) | May 22, 2008 | the same words once more, and the day of the article, March 4, 1999 |
| [Peter McKenzie-Brown at Resilience](https://www.resilience.org/stories/2007-10-14/one-decade-new-era/) | October 14, 2007 | OPEC's cuts that month |

Each with the checksum of the copy that was read: [sources.tsv](sources.tsv). Every quotation: [tables/quotations.tsv](tables/quotations.tsv).

## How to check it

```
python3 -IB build/count.py --check
python3 -IB build/count.py --check --papers FOLDER
python3 -IB build/draw.py OUT.png
```

The first holds every price on this page against the table and draws the card again. The second also reads the saved papers, named as in sources.tsv. The third draws the card, and needs Pillow.
