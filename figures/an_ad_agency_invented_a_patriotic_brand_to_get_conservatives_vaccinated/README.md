# An ad agency invented a patriotic brand to get conservatives vaccinated

![Title: An ad agency invented a patriotic brand to get conservatives vaccinated. Four panels, the first three cut out of the agency's entry for the Shorty Awards. 1: "To encourage vaccinations in conservative regions, we needed a message that resonated with a conservative audience." 2: a brand asking Americans to fight for their country and "bare arms", modeled on popular military brands, with support sought from conservative influencers and right-wing media outlets, "even a few Russian bots". 3: "Sadly, we didn’t move the needle on vaccinations", but it made "some people really, really mad". 4: the work was "pro-bono", for free, and the entry was one of nine finalists in Non-Profit, all nine listed. The foot: the brand raised money for the CDC Foundation, and the line on the bots may be a joke.](CARD.png)

The brand was called Delta Variant Force. The ad agency Fitzco describes it in [its entry for the Shorty Awards](https://shortyawards.com/14th/delta-variant-force), a prize for social media. The entry says that Republicans were less likely to be vaccinated, and that the agency "needed a message that resonated with a conservative audience". The look was modeled on popular military brands. The agency asked conservative influencers and right-wing media outlets for support. The result, in its words: "we didn’t move the needle on vaccinations".

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

## The words, one by one

All of them are from [the entry](https://shortyawards.com/14th/delta-variant-force). [Every quotation with its address and day](tables/quotations.tsv).

| Whose words | Where in the entry | Exact words |
| --- | --- | --- |
| the prize | top of the page | "From the 14th Annual Shorty Awards" |
| the prize | top of the page | "Finalist in Non-Profit" |
| the agency | Objectives | "data revealed that Republicans were significantly less likely to be vaccinated and therefore MORE likely to die from the virus" |
| the agency | Objectives | "To encourage vaccinations in conservative regions, we needed a message that resonated with a conservative audience." |
| the agency | Strategy and Execution | "what if politicians and public health officials had talked about the virus the same way we talk about other foreign enemies, say, terrorists?" |
| the agency | Strategy and Execution | "We created a pro-bono lifestyle brand asking Americans to fight for their country and “bare arms” against COVID-19." |
| the agency | Strategy and Execution | "We modeled our aesthetic after popular military brands with patriotic slogans." |
| the agency | Strategy and Execution | "We designed custom t-shirts and hats and bumper stickers." |
| the agency | Strategy and Execution | "We lobbied for support from conservative influencers and right-wing media outlets—even a few Russian bots." |
| the agency | Results | "Sadly, we didn’t move the needle on vaccinations (we couldn’t even pay influencers to do the right thing)." |
| the agency | Results | "But we did shine a light on the hypocrisy of anti-vaccine rhetoric, making some people really, really mad." |
| the agency | Results | "And we did it while raising money for CRUSH COVID – SOS, a crowdfunding initiative by the CDC Foundation helping combat COVID-19 by deploying resources for staffing, oxygen and shots." |
| the entry form | Entrant Company / Organization Name | "Fitzco, Delta Variant Force" |

"Bare arms" is the entry's spelling. That it plays on the right to bear arms and on a rolled-up sleeve is our reading.

## The nine finalists in Non-Profit

[The table](tables/nonprofit_finalists.tsv), out of [the list of finalists](https://shortyawards.com/14th/finalists/) of the 14th prize.

| Entry | Entered by |
| --- | --- |
| ["In an instant" - Refugee Phone Takeover](https://shortyawards.com/14th/in-an-instant-refugee-phone-takeover) | World Vision International |
| [Delta Variant Force](https://shortyawards.com/14th/delta-variant-force) | Fitzco, Delta Variant Force |
| [How to build an inclusive economy](https://shortyawards.com/14th/how-to-build-an-inclusive-economy) | Freethink, Skoll Foundation |
| [Let's Change Energy for Good](https://shortyawards.com/14th/lets-change-energy-for-good) | The Global Energy Alliance for People and Planet |
| [TeamSeas - MrBeast & Mark Rober](https://shortyawards.com/14th/teamseas-mrbeast-mark-rober) | TeamSeas |
| [The Other Side](https://shortyawards.com/14th/the-other-side) | Digitas, Ascend |
| [Together, We Can Help #StopSuicide](https://shortyawards.com/14th/together-we-can-help-stopsuicide-2) | American Foundation for Suicide Prevention |
| [Urban Outraged](https://shortyawards.com/14th/urban-outraged-2) | PETA |
| [VFW #StillServing](https://shortyawards.com/14th/stillserving) | M&C, The Veterans of Foreign Wars (VFW) |

## What was counted

The rule for the finalists: every entry under every category on the finalists' page. One entry can stand in several categories, so there are more listings than entries. The rule for the words: the three parts Objectives, Strategy and Execution, and Results, upper and lower case alike, and the beginning of a word counts ("vaccin" counts vaccines, vaccinated and vaccinations). [The table with every rule](tables/what_was_counted.tsv).

| What | Number |
| --- | ---: |
| listings of finalists | 658 |
| different entries among them | 485 |
| categories | 135 |
| finalists in Non-Profit | 9 |
| "Republicans" in the entry | 1 |
| "conservative" in the entry | 3 |
| "right-wing" in the entry | 1 |
| "patriotic" in the entry | 1 |
| "military" in the entry | 1 |
| "Russian bots" in the entry | 1 |
| "vaccin" in the entry | 5 |
| "CDC Foundation" in the entry | 1 |
| "government" in the entry | 0 |

## What speaks against a big reading

1. **It was free work for a charity.** The entry calls the brand "pro-bono", and it was done "while raising money" for a fund of the CDC Foundation that paid for "staffing, oxygen and shots".
2. **The bots may be a joke of the entry.** The words "even a few Russian bots" stand at the end of a sentence on influencers and media, with nothing more on them.
3. **The entry says itself that it failed.** "Sadly, we didn’t move the needle on vaccinations (we couldn’t even pay influencers to do the right thing)."
4. **The reason was to save lives.** The entry says that Republicans were "significantly less likely to be vaccinated and therefore MORE likely to die from the virus".
5. **The brand said what it was fighting.** By the entry, it asked people to "bare arms" against COVID-19. "Invented" and "patriotic" are our short words for "We created a pro-bono lifestyle brand" and "patriotic slogans".
6. **It was an agency's idea.** The entry speaks of no order from the government, and the word "government" doesn't stand in its three parts.

[What this page does not show](LIMITS.md)

## Check it

Open the entry and read the three parts Objectives, Strategy and Execution, and Results. Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. The program draws the card again and compares every pixel. With the two saved pages in a folder, `--papers FOLDER` finds every quotation in its part of the entry and counts the finalists and the words again. [Addresses, days and file hashes](sources.tsv). The passages on the card are drawn from the saved page of the entry with the site's style sheet; the typeface is a stand-in for the site's, and the marks are ours.
