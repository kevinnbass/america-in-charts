# An immigration group recruited conservatives for more than 65 town halls

![Lines cut out of a memo of the National Immigration Forum Action Fund, September 12, 2013. The goal: to provide conservative support for Republican members of Congress by attending Town Halls. The count: Recruited conservative leaders to attend over 65 Town Halls. Below, what Roll Call and The New York Times wrote about it, the income of the action fund, $155,714 in 2012 and $2,237,043 in 2013, and $300,000 from the Ford Foundation from 2019 to 2021.](CARD.png)

In the summer of 2013 the National Immigration Forum wanted House Republicans to pass immigration reform. Its action fund wrote down what its network, Bibles, Badges and Business, did while members of Congress were home. The goal was "to provide conservative support for Republican members of Congress by attending Town Halls". The count: "Recruited conservative leaders to attend over 65 Town Halls."

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

## The words

[The memo](https://forumtogether.org/wp-content/uploads/2015/04/092313-BBBwinsAugust-EIT-Radio-Ads-Clips-PLUS-MEMO.pdf) is dated September 12, 2013. The news stories of that summer are reprinted behind it. [All 17 quotations, each with its document, page, day and address](tables/quotations.tsv). The most important ones:

| Who | Day | Exact words | Where |
| --- | --- | --- | --- |
| The memo, the goal | Sept. 12, 2013 | "our goal was to provide conservative support for Republican members of Congress by attending Town Halls, convening Roundtables for Reform and engaging local media." | page 2 |
| The memo, the count | Sept. 12, 2013 | "Recruited conservative leaders to attend over 65 Town Halls." | page 2 |
| The memo, the network | Sept. 12, 2013 | "a network of thousands of local conservative faith, law enforcement and business leaders" | page 2 |
| [CQ Roll Call](https://aderholt.house.gov/media-center/in-the-news/cq-roll-call-recess-agenda-no-time-play) | Aug. 5, 2013 | "The forum is making sure its supporters show up to members' town halls." | copy on the website of Rep. Robert Aderholt |
| The New York Times | Sept. 8, 2013 | "Bibles, Badges and Business, a conservative coalition favoring the overhaul, dispatched representatives to more than 60 town hall-style meetings, to respond if opponents turned out in force." | page 48 of the memo's file |

The Times printed "more than 60" four days before the memo said "over 65". The higher number is the group's own count.

The town halls are one of eight lines in the memo's list. [All eight](tables/the_memos_own_count.tsv).

## The money

[Every sum with its tax return](tables/money.tsv).

| Year | What | Dollars |
| --- | --- | ---: |
| 2012 | Income of the action fund, for all its work | $155,714 |
| 2013 | Income of the action fund, for all its work | $2,237,043 |
| 2019 | Ford Foundation, grant paid to the National Immigration Forum | $100,000 |
| 2020 | Ford Foundation, grant paid to the National Immigration Forum | $100,000 |
| 2021 | Ford Foundation, grant paid to the National Immigration Forum | $100,000 |

Ford's three payments make $300,000. The purpose on the tax return for 2019: "Core support for Bibles Badges and Business initiative to broaden base of immigration supporters standing up for sensible immigration reforms". The same return lists another $300,000 approved for later years. That is a promise, and it isn't added here.

## What was counted

[The counts, each with its rule](tables/what_was_counted.tsv).

| Set | What | Count |
| --- | --- | ---: |
| The memo with its cover, pages 1 to 3 | "conservative", "Republican" or "evangelical" | 8 |
| The memo with its cover, pages 1 to 3 | "liberal", "Democrat" or "progressive" | 0 |
| The memo with its cover, pages 1 to 3 | "reform", as a control | 15 |
| Ford's lists of grants paid, 2019 to 2021, 9,980 entries | grants for Bibles, Badges and Business | 3 |

## What speaks against a big reading

1. **They were real conservatives with their own opinion.** The memo calls them "conservative leaders", and it speaks of no pay and no script. In August 2013 Roll Call cited a Republican pollster who had found that most of the conservative primary voters in his focus groups supported a path to legal status, with conditions.
2. **Opponents of the bill called their people as well.** Roll Call wrote that they were "planning to motivate activists to call lawmakers and show up at their events and town hall meetings". One of their groups said it would "educate, activate and dispatch the troops". Roll Call prints this as a plan for the recess.
3. **The Times saw little effect.** "But that activity does not appear to have significantly altered the debate in Washington, in part because Syria is overshadowing other issues."
4. **It was no secret.** Roll Call wrote about it on August 5, 2013, and The New York Times on September 8. The memo is on the Forum's website.
5. **Others did it for the bill, too.** The Times wrote: "Throughout August, immigration groups organized hundreds of visits to Congressional offices, town hall-style meetings, vigils, marches and rallies". Unions had their own events that month.
6. **The memo is a group's report on its own success.** "Over 65" is its number, and it gives no list of the town halls.
7. **The 65 town halls and the Republican members stand in two separate lines.** The goal names Republicans. The count says only "Town Halls".
8. **The money is not the cost of the town halls.** The action fund's income paid for all its work in 2013. Ford's money came six years later and went to the Forum, not to the action fund.

"Pastors, sheriffs and employers" is our plain wording for the memo's "faith, law enforcement and business leaders".

## Check it

Open the memo and go to page 2. For the card, the tables and this page: Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved documents, `--papers FOLDER` finds every quotation in its document and counts again. [Addresses, days and file hashes](sources.tsv). The framed lines on the card are cut out of the memo's file. The lines of the goal are broken anew so that they can be read on a phone, and the yellow is ours.
