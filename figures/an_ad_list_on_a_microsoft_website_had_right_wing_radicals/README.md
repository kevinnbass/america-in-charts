# An ad list on a Microsoft website had "Right Wing Radicals"

![Title: An ad list on a Microsoft website had "Right Wing Radicals". Panel 1, two lines cut out of the list, both by the ad company Dstillery: "Right Wing Radicals" and "Occupy Movement Supporters". 651,463 audiences on the list, 43 on Dstillery's shelf for politics. Panel 2, seven pairs, from Democrats and Republicans to Occupy Movement Supporters and Tea Party Policy Supporters; "Conservatives & Conspiracies" and "Right Wing Radicals" have no twin on the left. Below, the other 27 names. Panel 3, what people read: two names with "Liberal Media" on the left; on the right Conservative Media Cluster, Fox News Content Consumers and three kinds of "Right Wing Blogs", one of them "Conspiracy Theories". The foot: two keyword lists of other companies have "RadicalLeft" in the name, and Dstillery had fake news readers on both sides.](CARD.png)

"Right Wing Radicals" was one of the audiences that advertisers could pick on Xandr, an ad marketplace. [The list](https://github.com/the-markup/xandr-audience-segments) has 651,463 names and is from May 2021. The name comes from an ad company called Dstillery. On its shelf for politics there are no left wing radicals. [The Markup](https://themarkup.org/privacy/2023/06/08/from-heavy-purchasers-of-pregnancy-tests-to-the-depression-prone-we-found-650000-ways-advertisers-label-you) reported on the list on June 8, 2023: "Microsoft removed the file from its website after we emailed the company".

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

## Dstillery's shelf for politics

Its names begin with "Lifestyle > Political". There are 89 of them, and 43 once two add-ons, "Extreme Confidence" and "Extended Scale", are taken off. The pairs are ours; the names are the list's.

| Left | Right |
| --- | --- |
| Democrats | Republicans |
| Liberal News Readers | Conservative News Readers |
| Liberal Think Tank Readers | Conservative Think Tank Readers |
| Social Liberals | Social Conservatives |
| Gun Control Advocates | Gun Rights Advocates |
| Immigration Rights Advocates | Immigration Control Advocates |
| Occupy Movement Supporters | Tea Party Policy Supporters |
| no such name | **Conservatives & Conspiracies** |
| no such name | **Right Wing Radicals** |

The other 27 names: Agriculture and Climate Advocates, Aid Groups, Christian Voters, Doves, Environmental Conservation, Evangelical Christians, Family Values Advocates, Feminism, Flags & Trump, Green Party Policy Supporters, International Development & Health, LGBT Activists, LGBTQ Advocacy, Liberal Views on Government, Finance, and Economy, Liberal Views on LGBTQ Rights and Pro-Choice, Marijuana Legalization Advocates, Marijuana Prohibition Advocates, Mid-Atlantic Voters, Midwestern Voters, Northeastern Voters, South Atlantic Voters, Southeastern Voters, Southern Central Voters, United Nations Donors, Voters, Womens Equality Advocates, Work Visa Researchers.

[All 43 names, with their numbers in the list](tables/politics_shelf_43_names.tsv)

## What people read

These are Dstillery's names for readers of political media, under "Consumer > Media". The sides are our reading.

| Side | Name | Number in the list |
| --- | --- | ---: |
| left | Liberal Media | 12374363 |
| left | Liberal Media - Political Activism | 12374362 |
| right | Conservative Media Cluster | 12374319 |
| right | Fox News Content Consumers | 12374327 |
| right | Right Wing Blogs - Political Activism | 12374395 |
| right | Right Wing Blogs - Conspiracy Theories | 12374396 |
| right | Right Wing Blogs - Pro-gun & Pro-life | 12374398 |

[The same as a table](tables/political_media_names.tsv)

## The whole list, searched

The rule: a name counts when the words stand anywhere in it, in capitals or not, with a space, a hyphen, an underscore or nothing between them. For "liberal" the French "professions liberales" are left out.

| Words | Names in the whole list | By Dstillery | On its politics shelf, add-ons included |
| --- | ---: | ---: | ---: |
| conservative | 357 | 11 | 7 |
| liberal | 307 | 12 | 10 |
| republican | 1,081 | 2 | 2 |
| democrat | 1,118 | 2 | 2 |
| right wing | 7 | 6 | 2 |
| left wing | 2 | 1 | 0 |
| right wing radical | 2 | 2 | 2 |
| left wing radical | 0 | 0 | 0 |
| radical right | 0 | 0 | 0 |
| radical left | 2 | 0 | 0 |
| conservatives & conspiracies | 1 | 1 | 1 |
| liberals & conspiracies | 0 | 0 | 0 |
| all names in the file | 651,463 | 12,630 | 89 |

[The count, with the names where there are few](tables/words_counted_in_the_whole_list.tsv) · [Every quotation, with who says it, the document, its address and the day](tables/quotations.tsv)

## What speaks against a big reading

1. **Two keyword lists of other companies have "RadicalLeft" in the name.** They are "BFP_KWAudience_All_RadicalLeft_522992", from Oracle Customs, and "mediaiq_bfp_kwudience_all_radicalleft_grapeshot", from Grapeshot.
2. **Dstillery named fake news readers on both sides.** "LeftWingFakeNewsConsumers" and "RightWingFakeNewsConsumers" both stand under "DSPolitical - Custom Crafted". [DSPolitical](https://dspolitical.com/) sells "Political Advertising for Democrats".
3. **The list is of May 2021, and Microsoft took it down.** Xandr "was a subsidiary of AT&T in 2021 and was acquired by Microsoft in 2022", says [Wolfie Christl](https://wolfie.crackedlabs.org/en/xandrfile), who found the file. Microsoft didn't write the names.
4. **The right has even names, too.** "Tea Party Policy Supporters" is as plain as "Occupy Movement Supporters", and "Conservative Media Cluster" stands beside "Liberal Media".
5. **Names on the left can lack a twin, too.** "Feminism" and "Doves" have none on the shelf.
6. **In the whole list both sides are named about alike.** "Conservative" is in 357 names and "liberal" in 307, "Republican" in 1,081 and "Democrat" in 1,118.
7. **Not every name is a list of people.** The Markup says that some are "negative keyword" or "brand protection" segments, used to control when an ad should not appear.

## Check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved documents, `--papers FOLDER` counts the whole list again and finds every quotation. The list is the .csv file on [The Markup's page](https://github.com/the-markup/xandr-audience-segments). [Addresses, days and file hashes](sources.tsv).

The two lines on the card are lines of that file, drawn in a browser with wider line spacing. The marks are ours.
