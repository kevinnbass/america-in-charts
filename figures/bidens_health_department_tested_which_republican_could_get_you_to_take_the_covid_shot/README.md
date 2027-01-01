# Biden's health department tested which Republican could get you vaccinated

![The line of the form, cut out: Political arguments for getting vaccinated. Under it the question, and the five arguments: 96% of Republican senators, Mitch McConnell, Donald Trump, Trump's Operation Warp Speed, and ten Republican doctors in Congress. None of the five quotes a Democrat. Below, the second test: one third read one sentence on side effects, one third another, one third nothing.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

In July 2021 the US Department of Health and Human Services (HHS) had a [form for its weekly poll on COVID](https://www.reginfo.gov/public/do/DownloadDocument?objectID=132639001). One question was only for people who hadn't had the shot, or wouldn't say. It showed them five arguments, and all five rest on Republicans. The form's name for them:

> Political arguments for getting vaccinated

The note on the form's first page says it more plainly:

> Republican arguments for getting vaccinated

## The five arguments

> Do the following statements make you more likely, less likely, or not affect whether you will get a COVID-19 vaccine?

| | Who carries it | Words of the form |
| ---: | --- | --- |
| 1 | Republican senators | 96% of Republican senators have gotten a COVID-19 vaccine. |
| 2 | Mitch McConnell | There's no good reason not to get vaccinated. We need to finish the job. |
| 3 | Donald Trump | I would recommend it and I would recommend it to a lot of people that don't want to get it and a lot of those people voted for me, frankly. But again, we have our freedoms and we have to live by that and I agree with that also, but it is a great vaccine |
| 4 | Trump's Operation Warp Speed | OWS has been called a rare private-public partnership that has met its performance benchmarks and been deemed a major success. |
| 5 | Ten Republican doctors in Congress | Three Republican senators and seven Republican congressman, all doctors, recently released a video recommending that people get a COVID-19 vaccine. |

[The five arguments, with page and address](tables/the_five_arguments.tsv). None of them quotes a Democrat. The poll put them in a random order.

## The second test

This one was for everybody in the poll. The people were split into three groups by lot, and each group was a third.

The first group read:

> Years of vaccine monitoring have shown us that side effects almost always appear within six weeks of vaccination, and that is also true for COVID vaccines.

The second group read:

> Years of vaccine monitoring have shown us that vaccines don’t cause health problems months or years later, and there is no reason to believe COVID vaccines will do so, either.

The third group read nothing. Then all three were asked how much they agree that vaccines can cause long-term side effects. [The three groups](tables/the_second_test.tsv).

## What the budget office was told

HHS explained the new questions to the White House budget office in a [one-page justification](https://www.reginfo.gov/public/do/DownloadDocument?objectID=132638601):

> new questions on persuasive message testing about political and long-term COVID-19 side effects

The budget office got the [filing](https://www.reginfo.gov/public/do/PRAViewICR?ref_nbr=202107-0990-001) on July 12, 2021, and approved it without change on July 20. The filing gives the purpose of the poll:

> It will also inform changes in messaging strategies necessary to effectively reach the entire U.S. population or specific subgroups.

It puts the cost of all the research in it, polls, ad tests and focus groups, at $4,075,165 in all. That is an estimate, and not the price of this poll. The budget office prints the sum as a cost for one year, but [the department's own statement](https://www.reginfo.gov/public/do/DownloadDocument?objectID=113029801) gets to it by adding 92 weekly polls over two years, eight rounds of focus groups and eight waves of ad tests.

[Every quotation, with who wrote it, day, page, address and exact words](tables/quotations.tsv).

## What was counted

The budget office's file 0990-0476 lists 266 documents on this research. [All 266, with the count for each](tables/all_266_documents.tsv), and [the rule](tables/what_was_counted.tsv): capital or small letters, also inside a longer word.

| Words | Documents | Times |
| --- | ---: | ---: |
| Republican | 1 | 5 |
| Democrat | 0 | 0 |
| Trump | 1 | 5 |
| McConnell | 1 | 2 |
| Biden | 21 | 36 |
| COVID | 260 | 8,270 |

The one document with "Republican" is this form.

## What speaks against a big reading

1. **The Republicans had said it in public.** The form quotes them from the news. Nobody put words into their mouths. The words here are the form's.
2. **The question went to everybody without the shot, whatever their party.** It wasn't a question for Republicans only.
3. **Every campaign tests its messages.** Companies do it, parties do it, and health campaigns do it.
4. **The same poll had asked about Democrats before.** Three forms of February, March and April 2021 ask: "How likely would you be to get the COVID-19 vaccine if each of the following recommended it?" President Biden and Vice President Harris are on that list, beside doctors' groups and agencies. No Republican is on it by name. [The three forms](tables/three_earlier_forms_with_democrats.tsv).
5. **Donald Trump's answer goes on.** After "we have to live by that" the form has "and I agree with that also, but it is a great vaccine". The card shows his whole passage.
6. **Argument 4 speaks of a program, not of a person's advice.** It names the Biden administration, too, as the one that took office afterward.
7. **The approval came with a limit.** The budget office wrote: "Data collected will not be used to inform policymaking."

## Check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved documents, `--papers FOLDER` finds every quotation in its document and counts the words again. It needs `pdftotext`. [Addresses, days and file hashes](sources.tsv).

The passages on the card are cut out of the documents. Both are Word files, so the cuts and the page numbers are from our print of them. The red marks are ours, and the green is the form's. The first argument runs over a page break, and the card joins its two lines.
