# How schools get a "conservative, tax-sensitive" town to vote yes

![Sentences cut out of a consultant's web page, side by side. Fallbrook, $76 million in school bonds: predominantly conservative, tax-sensitive community; without increasing the existing tax rate. Hemet, $225 million: conservative-leaning, tax-sensitive community; without raising local tax rates. Below, Fallbrook in time: the old school tax ends in 2030, the new bonds run until 2063. Then Hemet's ballot: a court had No-Tax-Rate-Increase replaced with Rate-Extension. At the foot, the dissenting judge: Measure I does not raise tax rates.](CARD.png)

California school districts have a consultant for that, CliffordMoss. In November 2026 two of its districts, Fallbrook and Hemet, won $301 million in school bonds. The firm calls both towns conservative and "tax-sensitive", and it says that both campaigns stressed a tax rate that doesn't go up. In Fallbrook the old school tax ends in 2030, and the new bonds run until 2063.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

## What the consultant wrote

[CliffordMoss put its wins of 2026 on its website](https://www.cliffordmoss.com/2026_case_studies) on December 10, 2026. On Fallbrook, Measure K:

> Polling showed support for a school bond extension hovering just above the 55% voter approval threshold, signaling a challenging path forward in a predominantly conservative, tax-sensitive community.

It says that its strategy was "emphasizing a central feature of Measure K: repairing and modernizing local elementary and junior high schools without increasing the existing tax rate".

On Hemet, Measure I:

> Thus, Hemet USD was challenged with asking its conservative-leaning, tax-sensitive community to support a new bond.

> During the campaign, messaging heavily focused on supporting Hemet schools without raising local tax rates.

It also reports "making over 130,000 phone calls to HUSD voters". HUSD is Hemet's school district.

[Every quotation, with who says it, address and day](tables/quotations.tsv)

## Fallbrook: from 2030 to 2063

[KPBS, the public broadcaster in San Diego](https://www.kpbs.org/news/politics/2026/10/02/your-guide-to-all-san-diego-county-school-bond-measures), on October 2, 2026:

> Property taxes would go up by an average of $30 per $100,000 of assessed property value until 2063.

> Property owners will stop paying off Prop X, which voters approved in 2002, in 2030.

> District leaders say repayment of the 2026 would start after Prop X retires, resulting in no tax increase.

> The total debt service, including the principal and interest, would be nearly $167 million if all of the bonds are issued and sold.

[The years as a table](tables/fallbrook_in_time.tsv)

## Hemet: the words on the ballot

The school board wrote "No-Tax-Rate-Increase" into the title of the measure. A voter sued. The district told the court:

> Without this language, voters would likely assume that a new bond measure would increase the aggregate tax rate by adding a new rate on top of the rate being paid for outstanding bonds.

On August 28, 2026, [a California appeals court](https://www.fearnotlaw.com/wsnkb/articles/vinkov-v-superior-court-ca4-2a-84798.html) decided, two judges to one, that the term in the title and the question on the ballot "is impermissibly misleading". It ordered "rate-extension" in its place.

The firm isn't new there. In January 2018 [Hemet's school board "approved contracts with CliffordMoss, a consulting firm"](https://idyllwildtowncrier.com/2018/01/23/husd-considering-bond-measure-fall-ballot/), before the bond vote of that November.

## The whole page of the firm, counted

Six school districts are on it. The firm calls two of them conservative and none liberal.

| District | Measure | The firm's words on the town or the mood | Yes, the firm's figure | Yes, California City Finance |
| --- | --- | --- | ---: | ---: |
| Fallbrook Union Elementary School District | Measure K | "predominantly conservative, tax-sensitive community" | 56.02% | 55.9% |
| Cambrian School District | Measure Q | "amid concerns about rising taxes and affordability" | 67.86% | 67.8% |
| Hemet Unified School District | Measure I | "conservative-leaning, tax-sensitive community" | 61.21% | 60.4% |
| Acalanes Union High School District | Measure W | "five distinct communities" | 71.75% | 71.8% |
| Los Banos Unified School District | Measure C | "politically turbulent and tax-conscious environment" | 63.29% | 63.3% |
| Inglewood Unified School District | Measure MM | "Navigating a Turbulent Political Landscape" | 73.25% | 73.3% |

[The six districts as a table](tables/six_districts.tsv) · [The results of all local measures](https://www.californiacityfinance.com/Votes2611final.pdf)

How often a word stands on that page, from its first sentence to its end. Word beginnings count, capital letters don't matter. "Community" is the control.

| Word | Times |
| --- | ---: |
| conservative | 2 |
| tax-sensitive | 2 |
| tax-conscious | 1 |
| liberal | 0 |
| progressive | 0 |
| democrat | 0 |
| republican | 0 |
| community | 9 |

[The counts, with the rule](tables/words_counted.tsv)

## What speaks against a big reading

1. **The bonds don't raise the rate.** The dissenting judge wrote: "Measure I does not raise tax rates." In Fallbrook, too, district leaders say that repayment starts after the old bonds are paid off, "resulting in no tax increase". What changes is how long people pay.
2. **The court spoke only of the ballot.** It ruled on the title and the question. It didn't rule on calls, mail or ads, and it noted that the full text of the measure "may accurately explain the true nature of Measure I".
3. **The price is from another client.** The $135,000 in the post is the most that [Monterey County's transportation agency](https://www.tamcmonterey.org/files/5fbdbf88e/TAMC+Final+May+27+2015+minutes.pdf) approved for CliffordMoss in 2015, for the outreach on a transportation measure. It isn't what Hemet or Fallbrook paid.
4. **In Hemet the longer payment is far away.** The dissenting judge speaks of a decrease "more than 20 years from now" that "might be postponed by a few years". The last of Hemet's old bonds [is set to be paid in full around 2050](https://riversiderecord.org/hemet-unified-225m-bond-measure/).
5. **The message is the firm's own account.** The page is advertising for the firm, and it doesn't say who paid for which part of the work.
6. **The longer time was public.** Hemet's ballot had to say "rate-extension", and KPBS printed the year 2063 a month before the vote in Fallbrook.
7. **The results differ by a little.** For Hemet the firm says 61.21 percent and California City Finance says 60.4 percent. For Fallbrook it's 56.02 and 55.9 percent. Both measures needed 55 percent.

## Check it

Open the pages. If the firm's page has changed, the words above are what it said on December 30, 2026.

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved pages, `--papers FOLDER` finds every quotation in its source and counts the words again. That needs `pdftotext`. [Addresses, days and file hashes](sources.tsv). The sentences on the card are drawn in a browser from the text of the saved pages, in a plain typeface. The marks, the bold type and the three dots are ours.
