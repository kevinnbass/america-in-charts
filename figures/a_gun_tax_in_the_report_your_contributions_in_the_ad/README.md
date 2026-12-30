# A gun tax in the report. "Your contributions" in the ad.

![Two passages cut out of the report on a federal ad campaign. The goal: support for the use of taxes collected on the sales of firearms and ammunition. The Texas ad: Did you know? Your contributions play a vital role in conserving Texas's natural landscapes. Below, a survey of 2,919 people: 34% knew of the tax, 17% said that the money is wasted or gave an anti-government response, 76% feel better about themselves, 86% support the program.](CARD.png)

A federal grant of $274,985 paid for a survey of gun owners, and for ads to make them back the federal tax on guns and ammunition. The report on the ads calls it "taxes". An ad in Texas calls it "Your contributions". On the six ads that the report prints, the word tax can't be read.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

## What the documents say

The U.S. Fish and Wildlife Service, part of the Interior Department, awarded [the grant](https://www.usaspending.gov/award/ASST_NON_F23AP00486_014) on February 24, 2023, to the Southeastern Association of Fish and Wildlife Agencies. [The grant page](https://www.fishwildlife.org/mscgp/grant_detail/F23AP00486) says that people who shoot but don't hunt will become:

> stronger proponents of the current Pittman-Robertson excise tax funding mechanism

[The report on the ads](https://mscgp.fishwildlife.org/application/files/4217/8110/5459/F23AP00486_Awareness_Campaign_Results.pdf), page 3, says what the ads should build:

> support for the use of taxes collected on the sales of firearms and ammunition to fund wildlife conservation efforts

The ad from Texas, page 13 of the same report, lower left:

> Did you know? Your contributions play a vital role in conserving Texas's natural landscapes

[The survey](https://mscgp.fishwildlife.org/application/files/6617/8033/7227/F23AP00486_SEAFWA_Non_Hunting_Shooters_Survey.pdf), PDF page 51, on those who said that the money is wasted or gave an "anti-government response":

> Unfortunately, a substantial percentage (17%) think that the tax funds are wasted and/or they gave an anti-government response to the question.

PDF page 11, on the good feeling that people have when they hear that their purchases help wildlife:

> This benefit to self-esteem would seemingly present a blueprint for messaging.

PDF page 4, on why the tax needed support:

> may be more vulnerable than ever to raids by legislators seeking to reallocate this dedicated conservation funding or end it entirely

The survey names [the bill of Andrew Clyde](https://www.govinfo.gov/content/pkg/BILLS-117hr8167ih/html/BILLS-117hr8167ih.htm), a Republican from Georgia, from June 2022, "which would eliminate current Pittman-Robertson excise taxes on firearms and ammunition and replace them with general fund appropriations".

[All 20 quotations, with who wrote them, address, page and day](tables/quotations.tsv).

## What the survey found

It asked adults who shoot or own a gun and who hadn't hunted for five years, in August and September 2023.

| What they said | Percent | People asked | PDF page |
| --- | ---: | ---: | ---: |
| They knew that there is such a tax | 34% | 2,919 | 51 |
| Asked where the money goes: wasted, or an “anti-government response” | 17% | 1,343 | 56 |
| Knowing that their purchases help wildlife is good for how they see themselves | 76% | 2,919 | 52 |
| Once the program was explained, they supported it | 86% | 2,919 | 52 |
| Once the program was explained, they opposed it | 3% | 2,919 | 52 |

[The table](tables/survey_numbers.tsv). The 17% also got a graph of their own, on PDF page 81, with the label "Has anti-government stance".

## The six ads that the report prints

The rule: we read every word that can be seen on each of the six ads on page 13.

| Place | Sender | Words on the money | "tax" can be read | "contributions" can be read | Names a firearm |
| --- | --- | --- | --- | --- | --- |
| upper left | Tennessee Wildlife Resources Agency | Purchasing a firearm, box of ammunition, or a Tennessee hunting license | no | no | yes |
| upper middle | Tennessee Wildlife Resources Agency | the purchase of a firearm, box of | no | no | yes |
| upper right | Tennessee Wildlife Resources Agency | Purchasing a firearm, box of ammunition, or a Tennessee hunting license | no | no | yes |
| lower left | Texas Parks and Wildlife | Your contributions; our purchases | no | yes | no |
| lower middle | Texas Parks and Wildlife | the sale of firearms and ammunition | no | no | yes |
| lower right | Texas Parks and Wildlife | the sale of firearms and ammunition | no | no | yes |

[The table](tables/the_six_ads.tsv). The ad at the upper middle is cut off by "See more".

## What the ads cost

| | Google | Facebook | Together |
| --- | ---: | ---: | ---: |
| spent on the ads | $32,428.03 | $27,430.56 | $59,858.59 |
| times the ads were shown | 20,824,668 | 17,089,318 | 37,913,986 |
| clicks | 318,678 | 865,084 | 1,183,762 |

[The table](tables/campaign_numbers.tsv), from page 6 of the report. The ads ran from April 8 to September 2, 2024. Page 22 says April 1.

## What speaks against a big reading

1. **Most of them back it once they know it.** 86% support the program and 3% oppose it, after it was explained to them.
2. **The report prints only six of the ads.** One of the six is cut off, so the word could stand in the part that is missing.
3. **The tax pays for wildlife.** The money goes to the state wildlife agencies, and the ads say what it does.
4. **Five of the six ads name firearms.** They say that buying or selling a gun helps wildlife. Only the Texas ad on the card says "Your contributions", and its next sentence says "our purchases directly support the protection of our wildlife habitats".
5. **The Texas ads led to a page on the tax law.** Its address ends in "pittman-robertson-act", the name of the law behind the tax.
6. **The 17% are two answers counted together:** that the money is wasted, and answers against the government. 1,343 people got that question, not all 2,919.
7. **Pride was the strongest of four feelings, not of everything tested.** In another test, of 16 phrases, "Conserving wildlife" came first. The survey calls pride "likely to be a winning communications strategy".
8. **Some of the 2,919 shoot but own no gun.** The survey took people who shoot or own a gun. The report on the ads calls it "a survey of gun owners".
9. **Telling people about a tax is also information.** The goal in the report is "awareness of and support for" the use of the tax.

[What this page does not show](LIMITS.md)

## Check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved documents, `--papers FOLDER` finds every quotation and number again and cuts the Texas ad out of the report a second time. [Addresses, days and file hashes](sources.tsv). The passages on the card are cut out of the documents; the marks are ours.
