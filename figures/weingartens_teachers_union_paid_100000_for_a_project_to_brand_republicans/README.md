# Weingarten's teachers' union paid $100,000 for a project to brand Republicans

![The union's form for the IRS with the purpose GOP Branding Project marked, page 24 of the group's slides with Potential Dog-Whistle for OUR base marked, and a chart of how the group's messages turned voters against a MAGA Republican.](CARD.png)

**A second card, one point only:**

![Weingarten's teachers' union paid $100,000 for a project to brand Republicans](CARD__v2.png)

[That card in words](ALT__v2.txt). Draw it again: `python build/bigcard.py build/card_v2.json CARD__v2.png`.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

On October 5, 2022, a month before the midterm election, the political fund of the American Federation of Teachers paid $100,000 to the Center for American Progress Action Fund, a progressive group in Washington. Randi Weingarten is the union's president. The fund wrote the purpose on its form for the IRS:

> GOP Branding Project

In April the group had put 26 slides with the same title on its website. [Page 24](https://www.americanprogressaction.org/wp-content/uploads/sites/3/2022/04/GOP-Branding-Project-04.25.22.pdf) lists three "Promising Aspects of MAGA Brand". Number three:

> Potential Dog-Whistle for OUR base

The form doesn't say which part of the project the $100,000 was for.

## The words

[Every quotation, with who said it, the document, the page, the day and the address](tables/quotations.tsv). The main ones:

| Who | Where | Exact words | Day |
| --- | --- | --- | --- |
| AFT Solidarity 527, the union's political fund | IRS Form 8872, page 2 | "GOP Branding Project" | October 5, 2022 |
| Center for American Progress Action Fund | slides, page 7 | "Democrats have no Consistent Branding of GOP" | April 25, 2022 |
| the same | [its page on the project](https://www.americanprogressaction.org/article/communicating-a-consistent-republican-brand/) | "An extensive research project reveals how Democrats can sharpen the brand of the Republican Party." | April 26, 2022 |
| the same | slides, page 8 | "Democrats have much better leaders" and "Republicans have much better followers" | April 25, 2022 |
| the same | page 19 | "After messaging, voters tell us that MAGA Republicans are extreme radical, power hungry, and racist" | April 25, 2022 |
| the same | page 24 | "Potential Dog-Whistle for OUR base" | April 25, 2022 |
| Joe Biden | White House | "It’s extreme, as most MAGA things are." | May 4, 2022 |
| Joe Biden | Philadelphia | "MAGA Republicans do not respect the Constitution." | September 1, 2022 |
| AFSCME Working Families Fund | IRS Form 8872 | "CONTRIBUTION" | October 5, 2022 |

AFSCME is the union of public employees. Its fund sent the same group $100,000 on the same day.

## The test on voters

The slides asked: "If the Republican running for Congress in your district described themselves as a MAGA Republican, would you be" more or less likely to vote for them? Then the voters read the group's messages, and were asked again. Less likely:

| Voters | Before | After |
| --- | ---: | ---: |
| House battlegrounds | 45% | 57% |
| Senate and governor battlegrounds | 43% | 55% |
| Democrats | 78% | 89% |
| Independents | 44% | 56% |
| Republicans | 8% | 21% |

[All the answers of pages 17 and 18](tables/would_you_vote_for_a_maga_republican.tsv).

## Where the money came from

All $18,189,231 that the fund took in during 2022 came from the union. [The six forms](tables/who_paid_into_the_fund_2022.tsv).

## What was counted

Political funds of this kind report their payments to the IRS on Form 8872. The [IRS file of all such forms](https://forms.irs.gov/app/pod/dataDownload/dataDownload) has 7,889,199 entries for payments from January 2001 to May 2026. A payment reported on several forms stands in it several times; counted once each, there are 7,506,278. Most of the entries, 6,437,521, are from ActBlue Non-Federal, which passes on small donations.

| Purposes | Entries |
| --- | ---: |
| with a word that begins with "brand" | 103 |
| of these, part of a person's name, such as Brandon | 48 |
| of these, branding or a brand, with no side named | 54 |
| of these, a side named beside it: "GOP Branding Project" | 1 |

[The count and its rule](tables/what_was_counted.tsv) · [All 103 lines](tables/all_103_brand_lines.tsv)

## What speaks against a big reading

1. **The slides are from April and the payment is from October, and the form names no part of the project.** So nobody can say from it that the $100,000 paid for these slides.
2. **Biden said that not even the majority of Republicans are MAGA Republicans.** It was in the same speech of September 1. And on May 4 he used "Ultra-MAGA Agenda" for a plan of Senator Rick Scott. No document here shows that he had the words from the slides.
3. **The research and Biden's label were told in May 2022.** The [Washington Examiner](https://www.washingtonexaminer.com/?p=1094876) wrote about them on May 13, citing a new report. The slides were public. Whether the union's payment was told then isn't on record here.
4. **Parties do this to each other.** Page 6 of the slides says of the other side: "Republicans Communicate on Brand".
5. **The payment is legal and was reported.** We know of it because the fund wrote it down.
6. **The 7.9 million is mostly one fund.** Four of five entries are from ActBlue Non-Federal, which passes on small donations.
7. **Few purposes say much.** Another fund may have paid for the same kind of work and written only "Consulting". The Justice Party paid three times for "Marketing & Branding services", without saying for what.

## Check it

Open the [IRS search](https://forms.irs.gov/app/pod/basicSearch/search), number 27-3202261, Form 8872, the report before the general election of 2022. The payment is on page 2.

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved documents, `--papers FOLDER` also finds every quotation in its document and counts the 103 lines again; it needs `pdftotext`. [Addresses, days and file hashes](sources.tsv). The pictures on the card are cut out of the original pages; the yellow marks are ours.
