# Biden's health department asked Americans about "vaccinated-only" sections

![A sentence cut out of the poll form of June 2021, on whether it is fair for businesses or events to have special "vaccinated-only" sections. Beside it, $911 million obligated for the whole ad campaign. Below, the nine places where people might be required to be vaccinated, and the sentences of September 2021 on who is to blame, with two sentences from the other side.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

In June 2021 the US Department of Health and Human Services (HHS) had a [form for its weekly COVID poll](https://www.reginfo.gov/public/do/DownloadDocument?objectID=132638101). It gave people this sentence and asked how much they agree or disagree:

> I think it is fair for businesses or events to have special “vaccinated-only” sections whereby certain areas and activities are restricted to fully vaccinated adults only.

The poll was part of the research for the department's ad campaign, We Can Do This. At the foot of the form's first page it says "For internal communications only".

## The nine places

> In which of the following situations do you think people should be required to be fully vaccinated against COVID-19?

| | Words of the June form |
| ---: | --- |
| 1 | For working in a health care setting |
| 2 | For indoor dining at restaurants |
| 3 | For attending concerts, sporting events, or other large gatherings |
| 4 | When traveling internationally on an airplane |
| 5 | When traveling domestically on an airplane, train, or bus |
| 6 | For in-person learning in K-12 schools |
| 7 | For in-person learning in colleges and universities |
| 8 | To use a gym or other workout facility |
| 9 | When using public transportation |
| or | None of the above, I do not think that a COVID-19 vaccine should be required in any situation |

The same places stand on the forms of [July](https://www.reginfo.gov/public/do/DownloadDocument?objectID=132639001) and [August](https://www.reginfo.gov/public/do/DownloadDocument?objectID=132640001) 2021. In August the large gatherings are split into indoor and outdoor, and there is an "Other". [The three forms side by side](tables/the_places_on_three_forms.tsv).

The sentence on "vaccinated-only" sections stands on four forms: June, July, August and [October](https://www.reginfo.gov/public/do/DownloadDocument?objectID=132642401). [All ten sentences of June](tables/the_ten_statements_of_june.tsv).

## Your home

The [form of July 29, 2021](https://www.reginfo.gov/public/do/DownloadDocument?objectID=132639801) lists ten restrictions and asks if you support or oppose them "in your community". One of them:

> Restrictions on the size of private indoor and outdoor gatherings for only unvaccinated adults.

[All ten restrictions](tables/the_ten_restrictions_of_july_29.tsv).

## Who is to blame

The [form of September 21, 2021](https://www.reginfo.gov/public/do/DownloadDocument?objectID=132641501) has 15 sentences to agree or disagree with. Three of them:

> The unvaccinated are to blame for where we are at in the pandemic right now.

> Unvaccinated people are the reason there are now more dangerous COVID-19 variants.

> At this point, I find it hard to empathize with unvaccinated people.

The third was only for people who'd had at least one shot. [All 15 sentences](tables/the_fifteen_statements_of_september.tsv).

## What the answers were for

The department's [statement to the White House budget office](https://www.reginfo.gov/public/do/DownloadDocument?objectID=132633301) says of the weekly poll:

> It will also inform changes in messaging strategies necessary to effectively reach the entire U.S. population or specific subgroups.

The budget office let the poll go on on [September 23, 2021](https://www.reginfo.gov/public/do/PRAViewICR?ref_nbr=202109-0990-010), and among its terms is:

> Data collected will not be used to inform policymaking.

About [1,000 people](https://www.reginfo.gov/public/do/DownloadDocument?objectID=132633101) a week were to fill it in. The government obligated $911,174,285 in [three orders to one firm, Fors Marsh Group](tables/three_orders_to_fors_marsh.tsv), for the whole campaign.

[Every quotation, with who wrote it, day, page, address and exact words](tables/quotations.tsv).

## What was counted

The budget office's file 0990-0476 lists 266 documents on this research. [All 266, with the count for each](tables/all_266_documents.tsv), and [the rule](tables/what_was_counted.tsv): capital or small letters, also inside a longer word.

| Words | Documents | Times |
| --- | ---: | ---: |
| vaccinated-only | 4 | 8 |
| should be required to be fully vaccinated | 3 | 3 |
| private indoor and outdoor gatherings | 2 | 4 |
| to blame for where we are at | 2 | 2 |
| hard to empathize | 2 | 4 |
| personal choice | 6 | 12 |
| unconstitutional | 4 | 8 |
| COVID | 260 | 8,270 |

## What speaks against a big reading

1. **Asking isn't proposing.** The June form says that "Some businesses, states, and cities are requiring" the shot before people can visit certain places. The July 29 form says that "many local governments are reinstating pandemic restrictions". The poll asked about rules that others had made.
2. **The other side was on the forms, too.** People could choose "None of the above". They could agree that "Getting vaccinated is a personal choice", or "I think vaccine requirements are unconstitutional". The ten sentences of June also have one on religious objections, one on health privacy and one that states should be able to ban such requirements.
3. **The White House had ruled out a federal passport.** On April 6, 2021 the [press secretary](https://bidenwhitehouse.archives.gov/briefing-room/press-briefings/2021/04/06/press-briefing-by-press-secretary-jen-psaki-april-6-2021/) said: "The government is not now, nor will we be supporting a system that requires Americans to carry a credential." The poll doesn't break that. It asks about businesses, events, schools and travel, and not about a federal document.
4. **A test sentence isn't the department's opinion.** Polls put sharp sentences to people to see who agrees.
5. **The $911 million is an obligation, not a payment and not the price of the poll.** It covers the whole campaign. The first of the three orders is of August 2020, before Biden took office.
6. **The forms carry no answers.** Nobody can tell from these documents how many people agreed.

## Check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved documents, `--papers FOLDER` finds every quotation in its document, reads the four lists again and counts the words again. It needs `pdftotext`. [Addresses, days and file hashes](sources.tsv).

The passages on the card are cut out of the forms. They are Word files, so the cuts and the page numbers are from our print of them. The yellow and blue marks are ours, and the red type is the form's. The nine places are set in our type, in the form's words.
