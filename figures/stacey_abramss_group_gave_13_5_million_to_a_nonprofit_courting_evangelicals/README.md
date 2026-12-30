# Stacey Abrams's group gave $13.5 million to a nonprofit courting evangelicals

![Three passages of a press release of August 3, 2022, with the words inform and mobilize 30 million evangelicals, voting for pro-democracy political leaders, in key states where evangelicals are especially vulnerable to radicalization, and up to a third of evangelicals hold anti-democratic political sentiments marked. Below, $13,483,900 in large figures and four bars with Fair Fight Action's gifts from 2020 to 2023 beside everything else that the nonprofit received. The last panel is a passage of the campaign's report, with 1,300 alt-right and Christian websites and Was Judas the First Christian Nationalist marked.](CARD.png)

Fair Fight Action, the group that Stacey Abrams founded, gave Public Democracy America $13,483,900 from 2020 to 2023. In August 2022 that nonprofit helped to launch Evangelicals 4Democracy, a campaign to "inform and mobilize 30 million evangelicals". The gifts are listed as general support for the nonprofit.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

## The money

| Year | From Fair Fight Action | All gifts that the nonprofit received | Fair Fight's part | Purpose in the return |
| --- | ---: | ---: | ---: | --- |
| 2020 | $970,000 | $1,000,000 | 97.0% | GENERAL SUPPORT |
| 2021 | $8,007,000 | $8,070,256 | 99.2% | GENERAL SUPPORT |
| 2022 | $3,782,500 | $6,396,018 | 59.1% | GENERAL SUPPORT EDUCATION |
| 2023 | $724,400 | $2,364,958 | 30.6% | GENERAL SUPPORT EDUCATION |

Over the four years that is 75.6% of all gifts that the nonprofit received. The gifts are in Fair Fight Action's returns for [2020 and 2021](https://apps.irs.gov/pub/epostcard/990/xml/2022/2022_TEOS_XML_02A.zip), [2022](https://apps.irs.gov/pub/epostcard/990/xml/2023/2023_TEOS_XML_11A.zip) and [2023](https://apps.irs.gov/pub/epostcard/990/xml/2024/2024_TEOS_XML_11A.zip). The nonprofit's income is in its own returns for [2021](https://apps.irs.gov/pub/epostcard/990/xml/2022/2022_TEOS_XML_02A.zip), which has 2020 as the prior year, [2022](https://apps.irs.gov/pub/epostcard/990/xml/2023/2023_TEOS_XML_11A.zip) and [2023](https://apps.irs.gov/pub/epostcard/990/xml/2024/2024_TEOS_XML_11A.zip). The links open the IRS archives, and the file numbers are in [the table](tables/gifts_by_year.tsv).

[InfluenceWatch](https://www.influencewatch.org/non-profit/fair-fight-action/) writes: "Stacey Abrams is the founder of Fair Fight Action." And: "In December 2021, Abrams declared her campaign to run for Governor of Georgia in the 2022 midterm elections, and thus resigned from her position as board chair".

## The plan

[The press release of August 3, 2022](https://evangelicalsfordemocracy.org/2024/07/11/evangelicals-called-to-defend-democracy-as-an-act-of-faith/) says:

> the campaign intends to inform and mobilize 30 million evangelicals to protect democracy by supporting democratic principles – truth, a free press, representative government, the right to vote without fear, and the peaceful transfer of power –and by voting for pro-democracy political leaders.

It also planned to

> conduct targeted pro-democracy education efforts in key states where evangelicals are especially vulnerable to radicalization and where Christian nationalism is stoked.

About evangelicals in general it says:

> Influenced by disinformation, unchristian conspiracy theories and self-serving political leaders, up to a third of evangelicals hold anti-democratic political sentiments and some embrace Christian nationalism.

The next sentence begins: "However, the remaining two-thirds of evangelicals believe in America's democratic institutions".

## The ads

[The report of November 9, 2022](https://evangelicalsfordemocracy.org/2024/07/11/many-faith-voters-defend-democracy-in-midterm-elections/) describes the campaign as

> mounting a digital ad campaign with search and display ads reaching evangelicals on 1,300 alt-right and Christian websites.

It counts the ads' showings, "including 50,000 impressions on websites and mobile apps that have "Bible" in their title.", and says:

> the campaign promoted a series of video ads in English and Spanish on TikTok and YouTube asking, "Was Judas the First Christian Nationalist?"

## What the campaign learned from the election

In the same report the minister who led the campaign says:

> What we learned from the 2022 midterm elections is that Americans care about democracy and many spurned election deniers and candidates linked to Christian nationalism

The minister goes on: "But the 2022 election was at best a reprieve" for democracy.

## What speaks against a big reading

1. **The gifts are general support.** The returns say GENERAL SUPPORT for 2020 and 2021 and GENERAL SUPPORT EDUCATION for 2022 and 2023. The nonprofit's returns for 2021 to 2023 don't name the campaign.
2. **An evangelical minister led the campaign.** The press release calls the minister "a prominent evangelical voice". The minister's group, the New Evangelical Partnership for the Common Good, launched the campaign together with the nonprofit.
3. **The campaign called itself nonpartisan.** It was "a nonpartisan initiative channeling the energy of evangelicals to defend the rule of law", and it named no party and no candidate to vote for.
4. **Abrams had resigned as chair before the campaign began.** The largest gift, $8,007,000, is from the year before the campaign.
5. **The nonprofit did other work.** Its return for 2021 says: "IN COVID AND HEALTH EQUITY WE WORKED IN 2021 WITH STATE AND LOCAL GOVERNMENT, CIVIL RIGHTS ORGANIZATIONS, AND OTHER COMMUNITY AND HEALTH RELATED GROUPS".
6. **Others gave, too.** In 2022 they gave $2,613,518, and in 2023 they gave more than Fair Fight Action did.
7. **The words on radicalization are about key states.** They read "in key states where evangelicals are especially vulnerable to radicalization". The words on "anti-democratic political sentiments" are about "up to a third of evangelicals", and the same press release says that the remaining two-thirds "believe in America's democratic institutions".

## The tables

- [Every quotation: who says it, the document, its address, the exact words, the day](tables/quotations.tsv)
- [The gifts by year, beside all that the nonprofit received](tables/gifts_by_year.tsv)
- [What was counted, and by which rule](tables/counted.tsv)
- [The documents with their addresses and hashes](sources.tsv)

## Check it

For the card and the tables you need Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. If you saved the documents under the file names in [sources.tsv](sources.tsv), `--papers FOLDER` finds every quotation in them and counts again. The passages on the card are drawn from the saved web pages in one typeface and cut out. The marks are ours.
