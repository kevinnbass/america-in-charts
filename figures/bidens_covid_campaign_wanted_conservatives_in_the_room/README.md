# Biden's COVID campaign wanted conservatives in the room. Liberal? "TERMINATE"

![Question 12 cut out of a recruiting form of the health department, April 22, 2021. Behind very liberal, somewhat liberal, neutral and prefer not to answer it says TERMINATE. Behind somewhat conservative and very conservative it says CONTINUE. Beside it, $75 for 90 minutes and $911 million obligated for the whole campaign. Below, the same question on all eight forms of that day, and the request of November 2021 for four groups of conservative White adults.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

In April 2021 the US Department of Health and Human Services (HHS) had a form for picking two focus groups on the COVID shot. Everybody in them had to be a conservative white man. [Question 12](https://www.reginfo.gov/public/do/DownloadDocument?objectID=132636401) asks about politics. If you say that you're liberal or neutral, or if you'd rather not answer, the form tells the caller: "TERMINATE".

A [second form](https://www.reginfo.gov/public/do/DownloadDocument?objectID=132637001), for three groups of persons of color, turns it around. There the call ends for conservatives.

From page 1 of the first form, the notes to recruiters:

> All participants must be male, White non-Hispanic, with very or somewhat conservative ideology

## The same question on eight forms

All eight forms carry the stamp of April 22, 2021. All eight ask the question on politics. On two of them the answer decides. On the other six, for 13 of the 18 groups, every answer goes on.

| The form is for | Groups | Who is sent off |
| --- | ---: | --- |
| White men, conservative | 2 | very liberal, somewhat liberal, neutral, prefer not to answer |
| Persons of color, neutral or liberal | 3 | somewhat conservative, very conservative, prefer not to answer |
| Black or African American | 3 | nobody |
| Hispanic or Latino | 3 | nobody |
| American Indian or Alaska Native | 2 | nobody |
| Asian American | 2 | nobody |
| Native Hawaiian or Pacific Islander | 1 | nobody |
| People who had the shot | 2 | nobody |

[Every form with its question, page, six answers and address](tables/the_question_on_eight_forms.tsv).

## Three rounds, 54 groups

The department planned 18 groups in May 2021, 18 with parents in July and 18 in November. Eight of the 54 were to be conservative, three neutral or liberal, and 43 a mix. [All 54, by round](tables/groups_planned_in_three_rounds.tsv).

[July 2021](https://www.reginfo.gov/public/do/DownloadDocument?objectID=132639601), on parents of children 6 to 11 years old:

> what ideas resonate best with this audience in regard to persuading them to get their child vaccinated

Two of the 18 groups were rural, from places

> such as Mississippi, Louisiana, Alabama, Idaho, and Wyoming with skew towards Conservative ideology

[November 2021](https://www.reginfo.gov/public/do/DownloadDocument?objectID=132644301), on four groups of White adults:

> All groups with those whose political ideology is conservative

The [moderator's guide](https://www.reginfo.gov/public/do/DownloadDocument?objectID=132644001) of that month asks:

> What, if anything, would motivate you to get vaccinated?

> Who would you trust as a source for a COVID-19 advertisement?

The White House budget office got that filing on December 2, 2021, and [approved it on December 3](https://www.reginfo.gov/public/do/PRAViewICR?ref_nbr=202112-0990-001).

[Every quotation, with its document, address, day and page](tables/quotations.tsv). For the Word files it is the page of our print.

## The campaign and its ads

The government obligated $911,174,285 in [three orders to one firm, Fors Marsh Group](tables/three_orders_to_fors_marsh.tsv), for the whole campaign.

The Republican majority of the House Committee on Energy and Commerce read files of the firm. Its [report of October 2024](https://republicans-energycommerce.house.gov/uploadedfiles/We_Can_Do_This_NIH_PR_Campaign_Report_PUBLIC_82616d81eb.pdf) says on page 85, about survey data:

> This data was then curated to develop ads for different groups based on political leanings and religious affiliations.

## What was counted

The budget office's file 0990-0476 lists 266 documents on this research. [All 266, with the count for each](tables/all_266_documents.tsv), and [the rule](tables/what_was_counted.tsv): capital or small letters, also inside a longer word.

| Words | Documents | Times |
| --- | ---: | ---: |
| conservative | 25 | 76 |
| liberal | 23 | 69 |
| movable middle | 8 | 17 |
| COVID | 260 | 8,270 |

## What speaks against a big reading

1. **Liberals were wanted, too.** The form for persons of color takes neutral and liberal people, and there the conservatives are the ones whose call ends.
2. **The form says "[RECRUIT A MIX]" behind the question.** The same words stand behind it on seven of the eight forms, on the form for persons of color, too. The eighth, for people who had the shot, doesn't have them there. On this form the notes on page 1 let in only a "very or somewhat conservative ideology", and every other answer ends the call. So the mix could only be of these two.
3. **Most groups were open to all politics.** In April 2021, 13 of the 18 groups took every answer. Of all 54 groups in three rounds, 43 were to be a mix.
4. **A plan isn't a meeting.** No document I have shows that the groups of conservatives met.
5. **The department's name was on the consent form.** So was the campaign's logo. The caller's script and the moderator's opening speak of "a market research firm" and "a private research company".
6. **Every ad agency and every health campaign does such research.** You ask the people whom you haven't reached yet.
7. **The $911 million is obligated, not a payment figure, and it covers the whole campaign.** It is not the price of these groups. The first order is of August 2020, in President Trump's first term.
8. **The House report is by one party.** It is the work of the Republican majority, and it gives no example of an ad for a religious group on that page.
9. **The request for parents came shortly before the shot for that age was expected.** It says: "as the authorization for this age group will be in the near future".

## Check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved documents, `--papers FOLDER` finds every quotation in its document, reads the question again on all eight forms and counts the words again. It needs `pdftotext`. [Addresses, days and file hashes](sources.tsv).

The passages on the card are cut out of the documents. The red and blue marks are ours, and the yellow on "[RECRUIT A MIX]" is the form's own. The request of November 2021 is a Word file, so its cut is from our print of it.
