# $750,000 for "disinformation" workshops in churches. Plan names Evangelicals.

![Lines cut out of the plan. Marked: there is active interest within Christian, specifically Evangelical, communities throughout the Portland area. Then the numbers: $750,000 awarded, $542,171 of it paid so far, 10 churches, 200 to 2,000 people in each, 50% of each congregation as the goal. Then two more passages: Moonshot will monitor audience posts and engagement, with a withheld box behind it, and workshops built into regular events of the churches, with quizzes before and after. Last, a plan for Texas that calls religious leaders trusted influencers.](CARD.png)

Homeland Security awarded $750,000 on September 18, 2022 for "disinformation" workshops in 10 churches in and around Portland, Oregon. The money comes from its program for the prevention of terrorism. The plan names one kind of Christian: Evangelicals. A contractor would monitor posts, and churchgoers would take a quiz before and after.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

## The money

| Grant | To | Plan for | Awarded on | Awarded | Now | Paid out |
| --- | --- | --- | --- | ---: | ---: | ---: |
| [EMW-2022-GR-00054](https://www.usaspending.gov/award/ASST_NON_EMW-2022-GR-00054_070) | International Center for Religion & Diplomacy | Portland, Oregon | 2022-09-18 | $750,000.00 | $750,000.00 | $542,171.44 |
| [EMW-2021-GR-00047](https://www.usaspending.gov/award/ASST_NON_EMW-2021-GR-00047_070) | Search for Common Ground | Tarrant County, Texas | 2021-09-14 | $949,338.00 | $936,383.49 | $172,445.30 |

[The two grants as a table](tables/two_grants.tsv), from USAspending, read on December 30, 2026. The Texas grant was cut by $12,954.51 on August 8, 2024.

## The plan for Portland

The International Center for Religion & Diplomacy, a group in Washington, sent [its application](https://www.brennancenter.org/sites/default/files/2024-02/EMW-GR-APP-00054%20International%20Center%20for%20Religion%20and%20Diplomacy.pdf) to Homeland Security in May 2022. The Brennan Center has it online, released with parts withheld. The pages here are the PDF's.

The plan reports what a local pastor said, whose name is withheld (page 11):

> there is active interest within Christian—specifically, Evangelical—communities throughout the Portland area

The sentence goes on about what the interest was in: how "faith actors" can build "social cohesion", counteract "mis/disinformation", and

> prevent others from falling into pathways towards radical violence, and reclaim their position as a moral voice that does not condone extremism and violence

Pastors had named the subjects (page 11):

> around the topics of race, politics, and COVID-19 pandemic were three key narratives driving social discord

A partner named Moonshot would (page 13)

> monitor audience posts and engagement, such as responses and conversations

on "identified platforms". The words behind that are withheld. A report would then say which stories go around (page 13):

> how these manifest across specific religious spaces online, and any links to threats of violence or harm

People from the 10 churches would take the workshops and then hold their own (page 14):

> Participants will secure attendees and deliver workshops either online or offline, building them into regular events and functions of their churches.

> pre- and post-surveys in the form of quizzes to determine whether congregational participants' levels of discernment increase as a result

The goal (page 14):

> 50% of the Workshop Participants' respective congregations participate in the community-engagement activities

What comes after Portland (page 8):

> future programming that can be scaled out to include other faith communities in Portland and across the country

## The plan for Texas, a year earlier

Search for Common Ground, another group in Washington, sent [its application](https://www.brennancenter.org/sites/default/files/2024-02/EMW-2021-GR-APP-00047%20-%20Search%20for%20Common%20Ground.pdf) in May 2021, for Tarrant County. Page 9:

> STAR engages local religious leaders as trusted influencers and then uses the credibility of these leaders to enlist other influencers as TVTP champions.

TVTP stands for Targeted Violence and Terrorism Prevention.

[Every quotation, with planner, document, page, address and day](tables/quotations.tsv)

## The whole application of 2022, counted

| Words | Times |
| --- | ---: |
| Evangelical | 1 |
| Catholic, Baptist, Lutheran, Methodist, Presbyterian, Pentecostal, Episcopal, Orthodox | 0 |
| non-Christian | 5 |
| white supremacy, white supremacist | 7 |
| far-right | 3 |
| far-left | 0 |
| quizzes | 1 |
| voluntary | 1 |
| pages withheld whole | 8 |

[The counts, each with its rule](tables/whole_set.tsv)

## What speaks against a big reading

1. **The plan names extremists at both ends.** It speaks of "several extremist groups, affiliated with both ends of the political spectrum" in the Pacific Northwest (page 10). Whom it fears by name are white supremacists: disinformation can create "a fertile ground for white supremacists and violent extremists to mobilize and recruit" (page 12). It doesn't call Evangelicals extremists.
2. **A pastor had told the group of the interest.** The word "Evangelical" stands in the plan once, in the sentence on what that pastor said. The pastor had agreed to help make the workshops, and a pastor's letter in support is attached.
3. **The workshops were voluntary.** "All capacity building workshops are voluntary and require consent from participants." (page 15)
4. **No final report shows that they took place.** This is a plan from May 2022. $542,171.44 of the $750,000 is paid out, and no document here says for what.
5. **It is the application, not the signed grant agreement.** The sum and the number fit the grant. Whether Homeland Security changed the plan before it paid isn't in the documents here.
6. **The plan doesn't say whose posts.** It says "audience posts", and the platforms are withheld. It promises to follow European and American privacy law, and says: "Survey data collected does not contain personally identifiable information." (page 15)
7. **Other faiths were to come later.** The plan wants to talk with "members of non-Christian communities" in Portland, too (page 15). Going beyond Portland is "beyond the scope of this proposal" (page 12).
8. **The workshops for the 10 churches were small.** "50 participants max" (page 13). The goal of half of each congregation is for the events afterwards. A table on page 26 says 40 to 50 percent.
9. **"Contractor" is our word for Moonshot.** The plan calls it a "subrecipient" (page 23), and wanted to "conclude a mutually acceptable contract" with it (page 42).
10. **The Texas plan isn't about Evangelicals.** It is for "10 interfaith and other key leaders" (page 8), and for veterans, college students, teachers, law enforcement and others (page 7). $172,445.30 of it is paid out.

## Check it

Open the application at page 11. Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved documents, `--papers FOLDER` finds every quotation on its page and counts the words and the money again. That needs `pdftotext`. [Addresses, days and file hashes](sources.tsv). The passages on the card are cut out of prints of the applications' pages, with the gray of the scan made white. The marks are ours.
