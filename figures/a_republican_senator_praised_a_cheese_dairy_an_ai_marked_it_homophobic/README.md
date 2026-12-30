# A Republican senator praised a cheese dairy. An AI marked it homophobic.

![A senator's sentence cut out of the Congressional Record, with the words service, tradition, and family values marked, and beside it the AI's label, homophobic. Below, seven phrases of the list behind it with the hidden meanings that it gives them, from school choice to save women's sports. At the bottom, who says the list's examples: 99 Republicans, 15 Democrats.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

On June 15, 2017, Senator Jim Risch of Idaho honored Ballard Family Dairy and Cheese [in the Congressional Record](https://www.govinfo.gov/content/pkg/CREC-2017-06-15/html/CREC-2017-06-15-pt1-PgS3553-3.htm). The senator called it "a small business that emphasizes service, tradition, and family values". Researchers at Georgia Tech and Stanford later had an AI, GPT-4, look for dog whistles in sentences from Congress and Reddit. In [their collection](https://huggingface.co/datasets/SALT-NLP/silent_signals) the senator's sentence is marked "homophobic".

A dog whistle is a phrase that sounds harmless and carries a hidden message for people who know the code. The meanings come from [a list of phrases](https://github.com/juliamendelsohn/dogwhistles/blob/main/data/glossary.tsv) that other researchers published in 2023.

## The two senators

| Senator | Day | Sentence | Phrase | Label | Hidden meaning |
| --- | --- | --- | --- | --- | --- |
| Jim Risch, Idaho | [June 15, 2017](https://www.govinfo.gov/content/pkg/CREC-2017-06-15/html/CREC-2017-06-15-pt1-PgS3553-3.htm) | "I stand before you today to recognize a small business that emphasizes service, tradition, and family values." | family values | homophobic | Opposition to gay marriage |
| Marsha Blackburn, Tennessee | [January 27, 2021](https://www.govinfo.gov/content/pkg/CREC-2021-01-27/html/CREC-2021-01-27-pt1-PgS161.htm) | "This should be a basic concept--let's secure the border; let's secure our country--but somehow we have managed to politicize that point that advocates at the highest levels of the Federal Government--for what?" | secure the border | anti-Latino | Keep out Latinos |

[Both rows of the collection](tables/the_two_senators.tsv).

## The list, word for word

| Phrase | Hidden meaning by the list | Label | Source the list names |
| --- | --- | --- | --- |
| school choice | Racial segregation in schools | racist | [The Democracy Labs](https://thedemlabs.org/2022/02/28/dogwhistle-politics-culture-wars-republicans-use-to-get-elected/) |
| Back the Blue | Enforce white supremacy | racist | [Josh Caress for Patheos](https://www.patheos.com/blogs/suspendedinherjar/2021/01/its-about-the-white-supremacy/) |
| cut taxes | Don't spend tax money on minorities | racist | [Jenée Desmond-Harris of The Root](https://www.theroot.com/8-sneaky-racial-code-words-and-why-politicians-love-the-1790874941) |
| hard-working Americans | White Americans | racist | [Haney-Lopez (2014)](https://ianhaneylopez.com/books-items/dog-whistle-politics) |
| election integrity | Voter suppression that targets people of color | racist | [Jordan Wilkie for Election SOS](https://electionsos.com/resource/accurately-reporting-on-election-threats-and-anti-democratic-lies/) |
| religious freedom | Discrimination against LGBTQ people | homophobic | [German Lopez for Vox](https://www.vox.com/2016/2/1/10889138/coded-language-thug-bossy) |
| save women's sports | Trans women are a threat to cis women | transphobic | [RationalWiki TERF Glossary](https://rationalwiki.org/wiki/TERF_glossary) |
| family values | Opposition to gay marriage | homophobic | [Neil J. Young for Slate](https://slate.com/human-interest/2018/06/family-values-conservatism-is-finally-dead.html) |
| secure the border | Keep out Latinos | anti-Latino | [RationalWiki Code Word](https://rationalwiki.org/wiki/Code_word) |

[These nine](tables/phrases_on_the_card.tsv) · [All 337 phrases, with meaning, label, speaker and source](tables/the_337_phrases.tsv).

Under school choice the list says: "School choice for Republicans is a code word for segregation and allowing discrimination." The words are taken over from a blog, The Democracy Labs. West Virginia's law on girls' teams is called the Save Women's Sports Act. [The Supreme Court upheld it](https://www.supremecourt.gov/opinions/25pdf/609us2r68_hgci.pdf) on June 30, 2026.

## What was counted

| What | Number | Of | How |
| --- | ---: | ---: | --- |
| phrases in the file | 337 | 337 | rows without the header |
| examples from a Republican politician or the party | 99 | 337 | the name in the column on the speaker, by a list of names; office holders, candidates, campaigns and the party; not relatives, advisers or press secretaries |
| examples from a Democrat | 15 | 337 | the same rule; one of them is Tulsi Gabbard, in the message on leaving the party |
| examples from others who are named | 121 | 337 | all other names |
| examples without a name | 102 | 337 | the column says Anonymous |
| phrases whose source is RationalWiki | 179 | 337 | RationalWiki in the column Source or Link |
| phrases labeled anti-liberal | 7 | 337 | column Persona/In-Group |
| phrases labeled anti-conservative | 0 | 337 | column Persona/In-Group; the row above shows that the search finds such labels |
| marked passages | 16,258 | 16,258 | all rows |
| marked passages from Congress | 3,335 | 16,258 | rows with a chamber |
| of these, by Republicans | 1,761 | 3,335 | field party is R |
| of these, by Democrats | 1,464 | 3,335 | field party is D |

[This table](tables/what_was_counted.tsv). The study speaks of 340 phrases, the file has 337.

## The marks in Congress, by label and party

| Label | Republicans | Democrats | Others or no party given | All |
| --- | ---: | ---: | ---: | ---: |
| racist | 995 | 1,111 | 67 | 2,173 |
| conservative | 320 | 152 | 17 | 489 |
| Islamophobic | 157 | 85 | 9 | 251 |
| anti-Latino | 180 | 37 | 9 | 226 |
| antisemitic | 32 | 32 | 0 | 64 |
| homophobic | 48 | 10 | 2 | 60 |
| anti-GMO | 16 | 18 | 2 | 36 |
| white supremacist | 4 | 5 | 4 | 13 |
| transphobic | 4 | 6 | 0 | 10 |
| climate change denier | 4 | 3 | 0 | 7 |
| anti-vax | 0 | 4 | 0 | 4 |
| xenophobic | 1 | 1 | 0 | 2 |
| all labels | 1,761 | 1,464 | 110 | 3,335 |

[This table](tables/marks_by_label_and_party.tsv).

## What it is for

The authors of the list write that detection models need "to be able to flag hateful dogwhistles" ([page 9](https://aclanthology.org/2023.acl-long.845.pdf)). The people who ran GPT-4 write that their collection can be used for "tasks ranging from hate speech detection to emergent dog whistle identification" ([page 9](https://aclanthology.org/2024.acl-long.675.pdf)). Their work "was partially supported by a grant from Meta" (page 10).

## What speaks against a big reading

1. **The AI marked Democrats as well.** 1,464 passages by Democrats against 1,761 by Republicans. For the label "racist" Democrats are ahead, 1,111 to 995.
2. **The authors of the list say that a phrase can be harmless.** "Most terms in the glossary have benign literal meanings that may be more common than the covert dogwhistle meanings" ([page 10](https://aclanthology.org/2023.acl-long.845.pdf)). They also write of some formal phrases that these "may be far more commonly used without the covert implicature" (page 16), and that filters "should take context into account" (page 9).
3. **Most answers held up in a check.** The researchers looked at 400 marked passages, and 85.3% were right, so about one in seven was wrong. By a wider reading 89.4% were right, so about one in nine was wrong. And they say it's open "whether dog whistles are always used intentionally" (page 10).
4. **No document I have shows a company training on it.** The researchers say what it can be used for. That isn't proof that somebody does.
5. **It is a list of what critics say, with sources.** Every meaning has a source beside it. The list also has phrases that are openly hateful, and the labels "liberal" and "anti-GMO".
6. **An example isn't an accusation by count.** 121 examples come from other named people and groups, among them writers, broadcasters and foreign politicians, and 102 have no name.

## Check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

The first command ends with `count: PASS`. With the documents saved in a folder, `--papers FOLDER` finds every quotation in its document and counts the list again; with pyarrow installed it counts the collection again, too. [Every quotation with who, document, address and day](tables/quotations.tsv) · [Addresses, days and file hashes](sources.tsv). The two cuts on the card come from the printed page of the Congressional Record and from the list as a PDF. The marks on them are ours.
