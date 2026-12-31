# A federal grant helped pay Fox News viewers to watch CNN

![Title: A federal grant helped pay Fox News viewers to watch CNN. Panel 1, cut out of the study, words marked: Incentivizing Frequent Fox News Viewers to Watch CNN; individuals to a treatment group paid $15 per hour to watch CNN. In large figures: $15 an hour, 304 Fox News viewers, 7 hours a week at most, 4 weeks. Panel 2: the grant of $666,276 to Yale promised viewers "from across the ideological spectrum"; 304 Fox News viewers and 0 CNN viewers were offered pay; the report on the grant says "viewers of a cable news network". Panel 3: the TV data came from Bully Pulpit Interactive; 223,572 voters picked out, 304 offered the money; Joe Biden's campaign paid the company $3.8 million in the same weeks, four payments as bars. The foot: they didn't switch to Biden, most of the change was gone two months later, and nothing here shows that the campaign knew of the study.](CARD.png)

**A second card, one point only:**

![A federal grant helped pay Fox News viewers to watch CNN](CARD__v2.png)

[That card in words](ALT__v2.txt). Draw it again: `python build/bigcard.py build/card_v2.json CARD__v2.png`.

**A third card: only Fox News viewers were offered the pay, and the study called their move left "moderation".**

![Bar chart. Fox News viewers offered $15 an hour to watch CNN: 304. CNN viewers offered pay to watch Fox: 0. A study by researchers at Yale and Berkeley, helped by a federal grant, 2020. Below it the study's words: 'we also found evidence of moderation (i.e., among these conservative participants, leftwards shifts) along a number of dimensions'. The study says that the budget was too small for a second network. Yale says that Fox was picked because the president was a Republican. The changes had largely faded two months later.](CARD__v3.png)

[That card in words](ALT__v3.txt) · [its two bars as a table](tables/who_was_offered_pay.tsv) · [390 px](preview390__v3.png) · [1000 px](preview1000__v3.png). The sentence stands on page 6 of the PDF of the [study](https://osf.io/preprints/osf/jrw26):

> we also found evidence of moderation (i.e., among these conservative participants, leftwards shifts) along a number of dimensions

The 0 rests on page 31: "we only considered the effect of shifting Fox News viewers to CNN". Not everything moved: on subjects that the networks didn't directly focus on, the study "generally" saw "null effects" (page 24). Draw it again: `python3 -IB build/card_v3/draw.py OUT.png`.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

In September 2020, a study offered 304 Fox News viewers $15 an hour to watch CNN, for up to seven hours a week, over four weeks. A [National Science Foundation grant](https://www.nsf.gov/awardsearch/showAward?AWD_ID=1917993) of $666,276 to Yale University helped pay for it. The [study](https://osf.io/preprints/osf/jrw26) says so on page 1 of the PDF, and describes the pay on page 13:

> individuals to a treatment group paid $15 per hour to watch CNN

The grant had promised viewers of partisan media "from across the ideological spectrum". No CNN viewer was paid to watch Fox.

The company whose TV data found the Fox News viewers is Bully Pulpit Interactive. In the same four weeks, Joe Biden's campaign paid it $3,776,500.84 for digital advertising.

## From 223,572 voters to 304

[The table](tables/how_304_were_found.tsv). All numbers are from the study.

| Step | People | Page of the PDF |
| --- | ---: | ---: |
| voters picked out and sent a letter | 223,572 | 11 |
| answered the first survey | 15,048 | 12 |
| invited to a second survey | 5,536 | 12 |
| agreed to take part | 763 | 13 |
| offered $15 an hour to watch CNN | 304 | 13 |

The other 459 of the 763 got no pay for watching CNN. They were the comparison.

## What Joe Biden's campaign paid the company

[All 33 payments](tables/payments_to_the_company.tsv), from the reports of Biden for President to the Federal Election Commission. [The report with September](https://docquery.fec.gov/cgi-bin/forms/C00703975/1458940/). The four payments between August 31 and September 25, 2020:

| Day | Dollars | Purpose |
| --- | ---: | --- |
| 2020-09-04 | 829,518.00 | digital advertising |
| 2020-09-11 | 777,523.00 | digital advertising |
| 2020-09-18 | 1,303,754.84 | digital advertising |
| 2020-09-25 | 865,705.00 | digital advertising |
| together | 3,776,500.84 | |

All 33, from August 24 to December 30, 2020, make $41,373,627.28. Of that, $35,000 was for polling and the rest for digital advertising. AdExchanger, a trade publication, [calls the company](https://www.adexchanger.com/politics/how-bidens-rebels-blew-up-trumps-death-star/) "Biden's ad agency".

## The words of the documents

[Every quotation](tables/quotations.tsv) with planner, document, place, address and day.

| What | Exact words | Document |
| --- | --- | --- |
| the promise | "the PIs will incentivize current viewers of partisan media from across the ideological spectrum to consume substitute news for several weeks" | [grant](https://www.nsf.gov/awardsearch/showAward?AWD_ID=1917993) |
| the money | "supported in part by the National Science Foundation under Grant #1917993 as well as a grant from the Field Experiments Initiative at the Yale Institution for Social and Policy Studies" | [study, page 1 of the PDF](https://osf.io/preprints/osf/jrw26) |
| the company, first time | "we partnered with a media analytics company (Bully Pulpit Interactive) to identify individuals who regularly watch Fox News and do not watch CNN or MSNBC" | [study, page 5 of the PDF](https://osf.io/preprints/osf/jrw26) |
| the result | "leftward shifts in attitudes and preferences about COVID-19, and decreases in evaluations of Donald Trump and Republican candidates and elected officials" | [study, page 6 of the PDF](https://osf.io/preprints/osf/jrw26) |
| two months later | "found these impacts largely receded as treated participants primarily returned to their prior viewing habits" | [study, page 6 of the PDF](https://osf.io/preprints/osf/jrw26) |
| the heading | "Treatment: Incentivizing Frequent Fox News Viewers to Watch CNN" | [study, page 10 of the PDF](https://osf.io/preprints/osf/jrw26) |
| why one network | "Budget constraints prevented us from studying multiple networks." | [study, page 10 of the PDF](https://osf.io/preprints/osf/jrw26) |
| what they say of CNN | "We do not assume that CNN is more “objective” than Fox News" | [study, page 10 of the PDF](https://osf.io/preprints/osf/jrw26) |
| the company, second time | "using TV viewership data from a media analytics company, Bully Pulpit Interactive" | [study, page 11 of the PDF](https://osf.io/preprints/osf/jrw26) |
| the smart TVs | "for users who opt-in, use automatic content recognition to measure what a particular TV is watching" | [study, page 11 of the PDF](https://osf.io/preprints/osf/jrw26) |
| the voters | "we identified 223,572 registered voters who BPI expected regularly watched Fox News and minimal amounts of CNN or MSNBC" | [study, page 11 of the PDF](https://osf.io/preprints/osf/jrw26) |
| the letter | "We then mailed all 223,572 voters in these households a letter" | [study, page 11 of the PDF](https://osf.io/preprints/osf/jrw26) |
| who answered | "N = 15, 048 participants responded to this baseline survey." | [study, page 12 of the PDF](https://osf.io/preprints/osf/jrw26) |
| who was asked again | "N = 5, 536 participants who we invited to a second survey." | [study, page 12 of the PDF](https://osf.io/preprints/osf/jrw26) |
| the hours | "we only gave participants the option of watching CNN during the Monday-Friday prime time hours" | [study, page 12 of the PDF](https://osf.io/preprints/osf/jrw26) |
| up to seven hours | "up to 7 per week in total" | [study, page 12 of the PDF](https://osf.io/preprints/osf/jrw26) |
| on Fox at that time | "The Story with Martha MacCallum, Tucker Carlson Tonight, Hannity, and The Ingraham Angle" | [study, page 12 of the PDF](https://osf.io/preprints/osf/jrw26) |
| who agreed | "This left 763 individuals living in 695 households in the final sample for the experiment." | [study, page 13 of the PDF](https://osf.io/preprints/osf/jrw26) |
| the pay | "individuals to a treatment group paid $15 per hour to watch CNN" | [study, page 13 of the PDF](https://osf.io/preprints/osf/jrw26) |
| the four weeks | "began on August 31, 2020 and ended on September 25, 2020" | [study, page 14 of the PDF](https://osf.io/preprints/osf/jrw26) |
| the quiz | "if they answered at least two out of three quiz questions on that quiz correctly" | [study, page 14 of the PDF](https://osf.io/preprints/osf/jrw26) |
| the reminders | "daily email and text message reminders to watch CNN" | [study, page 15 of the PDF](https://osf.io/preprints/osf/jrw26) |
| its data during the test | "we estimate with the viewership data that the treatment group watched an additional 180 minutes of CNN during the incentivized period than the control group" | [study, page 66 of the PDF](https://osf.io/preprints/osf/jrw26) |
| not to Biden | "did not induce the highly conservative participants in our experiment to prefer Joe Biden" | [study, page 32 of the PDF](https://osf.io/preprints/osf/jrw26) |
| Yale's reason | "The researchers selected Fox News for the study, they said, because the incumbent president happened to be Republican." | [Yale News](https://news.yale.edu/2022/04/13/partisan-media-cable-viewers-shift-attitudes-after-changing-channel) |
| the other side, later | "Future studies conducted with a Democratic incumbent in office should focus on regular viewers of more left-leaning cable news networks, such as CNN or MSNBC, he added." | [Yale News](https://news.yale.edu/2022/04/13/partisan-media-cable-viewers-shift-attitudes-after-changing-channel) |
| who they were | "committed Republicans and active voters who liked Donald Trump and disliked CNN" | [Yale News](https://news.yale.edu/2022/04/13/partisan-media-cable-viewers-shift-attitudes-after-changing-channel) |
| how many were paid | "a 304-person treatment group, in which individuals were paid $15 per hour to watch CNN" | [Yale News](https://news.yale.edu/2022/04/13/partisan-media-cable-viewers-shift-attitudes-after-changing-channel) |
| Biden's ad agency | "Biden's ad agency, Bully Pulpit Interactive" | [AdExchanger](https://www.adexchanger.com/politics/how-bidens-rebels-blew-up-trumps-death-star/) |
| who was offered the pay | "n = 304 individuals to a treatment group paid $15 per hour to watch CNN and n = 459 individuals to a control group that received no payment to watch CNN" | [study, page 13 of the PDF](https://osf.io/preprints/osf/jrw26) |
| one direction only | "we only considered the effect of shifting Fox News viewers to CNN" | [study, page 31 of the PDF](https://osf.io/preprints/osf/jrw26) |
| the move left | "we also found evidence of moderation (i.e., among these conservative participants, leftwards shifts) along a number of dimensions" | [study, page 6 of the PDF](https://osf.io/preprints/osf/jrw26) |
| what did not move | "We generally see null effects in these cases." | [study, page 24 of the PDF](https://osf.io/preprints/osf/jrw26) |
| the report on the grant | "viewers of a cable news network were randomly assigned to either keep watching their standard network or to watch a different network instead for four weeks" | [report on the grant](https://www.nsf.gov/awardsearch/showAward?AWD_ID=1917993) |

"BPI" is the study's short form of the company's name.

## Counted in the whole documents

[The table](tables/what_was_counted.tsv). Rule: how often these letters stand in the text, capitals as written ("client" with or without a capital). The study was searched on all 80 pages, with its appendix.

| Where | Word | Times | Pages of the PDF |
| --- | --- | ---: | --- |
| the study, 80 pages | Bully Pulpit | 2 | 5, 11 |
| the study, 80 pages | BPI | 3 | 11, 27 |
| the study, 80 pages | client | 0 | - |
| the study, 80 pages | Biden campaign | 0 | - |
| the study, 80 pages | Fox | 194 | 55 pages |
| the report on the grant | Fox | 0 | - |
| the report on the grant | CNN | 0 | - |
| the report on the grant | network | 4 | - |
| the abstract of the grant | Fox | 0 | - |
| the abstract of the grant | CNN | 0 | - |
| the abstract of the grant | network | 0 | - |

"Fox" in the study and "network" in the report are the controls: they show that the search finds words. We read every place where the company is named. None says who else it worked for.

The report on the grant is the project outcomes report, the one that is written for the public and shown with the grant. The foundation [asks for other reports, too](https://nsf.gov/awards/report-your-outcomes).

## What speaks against a big reading

1. **The researchers gave a reason for picking Fox.** The study says: "Budget constraints prevented us from studying multiple networks." Yale's website gives another: Fox News was chosen "because the incumbent president happened to be Republican". With a Democrat in office, it says, viewers of networks such as CNN or MSNBC should be studied.
2. **It didn't turn them into Biden voters.** The study says that watching CNN "did not induce the highly conservative participants in our experiment to prefer Joe Biden". Two months later the effects had "largely receded".
3. **Nothing shows that the campaign knew of the study.** No document here says that Biden's campaign knew of it or paid for it, or that the company used the list of Fox News viewers for the campaign.
4. **The voters were picked out before the four weeks began.** The TV data are from January to June 2020. The first payment by Biden's campaign in these records is of August 24, a week before the start.
5. **The $3.8 million is what the campaign paid for digital advertising.** It isn't the company's profit, and the records don't show how much of it went on to websites.
6. **The grant paid for more than this test.** It also covered a collection of data on who watches TV news, and that part looked at viewers on both sides. The study was "supported in part" by it, and a fund at Yale helped, too. No document here splits the money.
7. **It was voluntary and public.** The TV data come from users "who opt-in". The 763 people agreed to take part, a Yale committee approved the research, and the study was published.
8. **The report on the grant links to the study,** and the study has Fox News in its title.
9. **The researchers don't call CNN neutral.** They write: "We do not assume that CNN is more “objective” than Fox News".

## Check it

Open the [study](https://osf.io/preprints/osf/jrw26) and go to page 13 of the PDF. To draw the card again and compare it with the tables, you need Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved documents in a folder, and `pdftotext` (Poppler) installed, `--papers FOLDER` finds every quotation in its document and counts the words and the payments again:

```sh
python3 -IB build/count.py --check --papers FOLDER
```

[Addresses, days and file hashes](sources.tsv). The passages in the frames on the card are cut out of the study's pages 10, 11 and 13. Where a cut ends inside a line, the start of the next sentence is left out. The yellow marks are ours.
