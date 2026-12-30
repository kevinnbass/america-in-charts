# A federal climate grant for Texas blames "conservative politics"

![Two sentences cut out of a public grant record. The first says that climate change isn't considered in Texas and other conservative states primarily because of conservative politics; the words conservative states and conservative politics are marked. The second says that the project will provide education needed by state leadership, the legislature and citizens. Beside them the sum, $2,000,000. Below, three quotations of Representative Lloyd Doggett, a count of the words in all federal grant descriptions, and a second grant of $2 million in 2023.](CARD.png)

NOAA, the federal weather and ocean agency, awarded $2,000,000 for a climate and water project at Texas State University in September 2022. The plan in the public record says that Texas "and other conservative states" leave climate change out because of "conservative politics", and that the project will provide "education needed by state leadership, the legislature" and citizens. Representative Lloyd Doggett, a Democrat of Austin, had asked for the money.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

## The grant's own words

> THE ABSENCE OF CONSIDERING CLIMATE CHANGE IN TEXAS (AND OTHER CONSERVATIVE STATES) IS PRIMARILY DUE TO THE POLITICAL NATURE OF CLIMATE CHANGE IN CONSERVATIVE POLITICS, AND THIS IS NOT EXPECTED TO CHANGE ANY TIME SOON.

The next sentence:

> WE PROPOSE TO PROVIDE THE SCIENCE, POLICY ANALYSIS, AND EDUCATION NEEDED BY STATE LEADERSHIP, THE LEGISLATURE, STATE AGENCIES, LOCAL AND REGIONAL PLANNING AND MANAGEMENT AGENCIES, WATER PROVIDERS, COMMUNITIES, AND CITIZENS TO ASSESS HOW CLIMATE CHANGE MAY IMPACT THEIR WATER RESOURCES.

[The grant's page at USAspending](https://www.usaspending.gov/award/ASST_NON_NA22OAR4690649_013). The capitals are in the original. The words are the applicant's: the plan says "we propose". NOAA's record carries them.

## What Doggett said

His [written request](https://doggett.house.gov/fy22-community-project-funding-requests) for fiscal 2022 asked for $2,475,000. One of its aims:

> developing climate-informed educational materials for K-12, the public, and policy and decision makers

To reporters, in [The Austin Chronicle](https://www.austinchronicle.com/news/2022-06-24/doggett-unveils-funding-for-water-resource-research):

> We're in a state where there's still a lot of climate denial. But when people are talking about water rationing already, when we see the effect of heat already this year on our water supply, there are practical people out there at the city and county level who want to do something about it.

To the radio station KUT, [on his website](https://doggett.house.gov/media/in-the-news/kut-worried-how-climate-change-will-affect-water-texas-these-researchers-want), of the project:

> It's one response we can give as an alternative to denialism and defeatism — with education that occurs here

[Texas State University](https://news.txst.edu/inside-txst/2022/congressional-appropriations-bill.html) writes: "U.S. Rep. Lloyd Doggett facilitated the grant."

[Every quotation with its address and day](tables/quotations.tsv).

## Two grants for the same project

| Grant | Signed | Awarded | Paid out in the record | Has the word "conservative" |
| --- | --- | ---: | ---: | --- |
| [NA22OAR4690649](https://www.usaspending.gov/award/ASST_NON_NA22OAR4690649_013) | 2022-09-01 | $2,000,000 | $1,573,097 | yes |
| [NA23OAR4690623](https://www.usaspending.gov/award/ASST_NON_NA23OAR4690623_013) | 2023-07-28 | $2,000,000 | $849,335 | no |

The second record begins: "TEXAS DOES NOT CONSIDER CLIMATE CHANGE WHEN PLANNING FOR ITS WATER SUPPLIES." [Both grants as a table](tables/the_two_grants.tsv).

## The words in all federal grants

We searched the descriptions of federal grants and other assistance, of all agencies, in the public files for fiscal years 2008 to 2026, and used the keyword search at USAspending, too. A grant counts when the exact words stand in its description.

| Exact words | Grants |
| --- | ---: |
| "conservative politics" | 1 |
| "liberal politics" | 0 |
| "progressive politics" | 0 |
| "conservative states" | 1 |
| "liberal states" | 0 |
| "progressive states" | 1 |

The one with "progressive states" is about cells in biology. [What was counted, with the grants](tables/what_was_counted.tsv).

## What speaks against a big reading

1. **The applicant wrote the sentence.** Neither NOAA nor Doggett did.
2. **Doggett's request doesn't have the word.** "Conservative" doesn't stand in it.
3. **The climate models are of use to towns.** The project makes local climate projections that towns can plan their water with.
4. **Another plan says something close.** A [drug prevention grant in Escondido, California](https://www.usaspending.gov/award/ASST_NON_NH28CE003065_075) says: "ESCONDIDO IS HISTORICALLY POLITICALLY CONSERVATIVE, PRO-BUSINESS (“NO-NEW-REGULATIONS”) AND OPENLY ANTI-IMMIGRANT. FOR THIS REASON AND THE DOCUMENTED INCREASE IN YOUTH ACCESS TO ALCOHOL AND DRUGS LEAD US TO FORM A COALITION". So "conservative politics" is one of a kind as wording, and not as a thought. USAspending's page shows only a short title for that grant today; the words are in its bulk files.
5. **Liberal laws are blamed, too.** A [drug prevention grant in West Linn, Oregon](https://www.usaspending.gov/award/ASST_NON_NH28CE003475_075) names "LIBERAL STATE DRUG LAWS CREATING A LOW PERCEPTION OF HARM".
6. **Texas water planning does leave climate change out,** by both grant records, which the first limits to places outside Austin. The dispute is about why.
7. **Education is one part of the project.** Science and policy analysis stand beside it.

## Check it

Open the grant's page and click "read more" under "Description". Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved documents, `--papers FOLDER` finds every quotation and counts the words again. [Addresses, days and file hashes](sources.tsv). The two sentences on the card are cut out of the grant's page, opened on December 30, 2026 in a narrow window, each set alone. The marks are ours.
