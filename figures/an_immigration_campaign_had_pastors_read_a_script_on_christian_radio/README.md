# An immigration campaign had pastors read a script on Christian radio

![Lines cut out of the plan of the National Immigration Forum Action Fund. Marked: featured an evangelical pastor reading a script, and: the right message, from trusted messengers. Then the numbers: more than $1 million for the coalition's ads, 65 target districts, 20 states, $182,380 from the Forum to four groups in the coalition. Then the test: a 21-point increase in support for immigration reform, and no effect without the religious language. Then bars: opposition among white evangelical Republicans fell from 60% to 49%, among other Republicans it rose from 51% to 57%. Last, the passage on affirm and redirect.](CARD.png)

In 2013, a pro-immigration campaign ran ads on Christian radio in 65 target districts across 20 states. The ads "featured an evangelical pastor reading a script". That is how the National Immigration Forum's action fund describes them in [a plan of January 2017](https://immigrationforum.org/wp-content/uploads/2017/03/Digital-Strategy-Memo-011917-Ext.pdf). The plan reports that one ad raised support for immigration reform by 21 points among white evangelicals, and that the same kind of ad without the religious words had no effect.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

## The ads

The Forum is a pro-immigration group in Washington. Its action fund ran the campaign with the Evangelical Immigration Table, a coalition of evangelical groups. Page 1 of the plan:

> featured an evangelical pastor reading a script outlining the biblical underpinnings behind the need for immigration reform

> The overwhelming number of ads were recorded by pastors who led churches in the target region.

> the right message, from trusted messengers through mediums that matter, have a dramatic effect on the debate around immigration reform for white evangelicals

By December 2013, the coalition's [ads came to more than $1 million](https://www.christianpost.com/news/evangelical-immigration-table-ad-campaign-asks-supporters-to-pray-for-boehner.html), as The Christian Post reports. That sum includes ads in print and on Spanish-language radio.

## The test

A political scientist at the University of Pennsylvania tested one of the ads. Page 2 of the plan:

> In a controlled panel study of over 1,000 participants

> produced a 21-point increase in support for immigration reform among its intended audience of white evangelical Christians

> A similar control ad stripped of its religious language produced no effect on that population.

## The polls

Share opposed to immigration reform, page 4 of [the professor's study](https://www.michelemargolis.com/uploads/2/0/2/0/20207607/margolis-eit-jop.pdf):

| | February 2013 | February 2014 |
| --- | ---: | ---: |
| White evangelical Republicans | 60% | 49% |
| Other Republicans | 51% | 57% |

The plan gives the same numbers on its page 2, but it ends them in September 2013 and calls the second group "Republicans in general". In the study the second group is Republicans who are not white evangelicals.

[The polls as a table](tables/polls_2013.tsv)

## The next plan

Page 4 calls it "affirm and redirect":

> Affirm the values and self-perception that people already hold and then redirect them to policies that will better reflect who they believe themselves to be.

[Every quotation, with planner, document, page, address and day](tables/quotations.tsv)

## The Forum's money for groups in the coalition

[The Forum's tax return for 2013](https://gt990datalake-rawdata.s3.amazonaws.com/EfileData/XmlFiles/201442829349300714_public.xml) lists 12 grants to organizations. Four went to groups that The Christian Post [names as members of the coalition](https://www.christianpost.com/news/evangelical-ads-changed-attitudes-on-immigration-study-finds.html). The purpose given for each is "organizational support".

| To | Dollars in 2013 |
| --- | ---: |
| World Relief | $82,020 |
| Sojourners | $63,860 |
| National Association of Evangelicals | $26,500 |
| World Vision | $10,000 |
| Together | $182,380 |

[All 12 grants](tables/grants_2013.tsv)

## The whole plan and the whole list of grants, counted

| Document | What was counted | Times |
| --- | --- | ---: |
| the plan of 2017 | evangelical | 38 |
| the plan of 2017 | conservative | 26 |
| the plan of 2017 | trump | 20 |
| the plan of 2017 | republican | 10 |
| the plan of 2017 | pastor | 5 |
| the plan of 2017 | trusted | 5 |
| the plan of 2017 | reading a script | 1 |
| the plan of 2017 | democrat | 0 |
| the tax return for 2013 | grants listed | 12 |
| the tax return for 2013 | of them to groups named as members of the coalition | 4 |

[The counts, each with its rule](tables/whole_set.tsv)

## What speaks against a big reading

1. **The evangelical leaders decided.** The Forum's director told The Christian Post in June 2013 that the Forum handles the "logistics functions" of the coalition, but that ["each and every decision"](https://www.christianpost.com/news/national-immigration-forum-answers-questions-about-soros-chamber-of-commerce-funding-for-evangelical-immigration-table.html) is made by its members.
2. **Hardly more people were ready to act.** Those who heard the ad "were not significantly more likely to take action with only a 4-point increase (22% to 26%)", says page 2 of the plan.
3. **The 21 points are the plan's own number.** The Christian Post's [report on the professor's study](https://www.christianpost.com/news/evangelical-ads-changed-attitudes-on-immigration-study-finds.html) speaks of "modest success". For white evangelical Republicans it has 62 percent opposed in February 2013, 55 percent in September and 50 percent in February 2014. The study has 60% and 49%.
4. **The pastors had reasons of their own.** One of them said in [the coalition's press release](https://evangelicalimmigrationtable.com/press-release-the-evangelical-immigration-tables-historic-radio-ad-buy/): "I decided to record the radio ad because I feel that through the ad, I could be the voice for those who are voiceless in my congregation."
5. **The number of states differs.** The plan says 20 states. The Christian Post says that the ads "were bought in 16 states".
6. **The $1 million isn't for Christian radio alone.** It is the total for all of the coalition's paid media.
7. **The gifts weren't marked for the ads.** The tax return says "organizational support".
8. **The plan is a draft.** "DRAFT" stands across its pages. It also says of its next step: "This approach will not work for all Republicans or Trump voters."
9. **The ad without religious words did do something, by another measure.** It had no effect on support. But after hearing it, nearly 50% of the white born-again Christians who were for deportation were willing to sign a petition against reform, and after the coalition's ad 30% ([the study](https://www.michelemargolis.com/uploads/2/0/2/0/20207607/margolis-eit-jop.pdf), page 9). The plan says "50% of respondents" (page 2).

## Check it

Open the plan at page 1. Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved documents, `--papers FOLDER` finds every quotation in its document and counts the words and the grants again. That needs `pdftotext`. [Addresses, days and file hashes](sources.tsv). The passages on the card are cut out of prints of the plan's pages. The marks are ours.
