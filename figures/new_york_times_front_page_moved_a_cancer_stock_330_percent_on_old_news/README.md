# A New York Times front page moved a cancer company's stock 330% on old news

**On November 27, 1997 a discovery about cancer in mice was published, and the stock of EntreMed, the company with the rights to it, rose 28% by the next evening. On Sunday, May 3, 1998 The New York Times put virtually the same information on its front page, and on Monday the stock rose 330%.**

![Closing prices of EntreMed's stock: $11.88 and $15.25 around the discovery in November 1997, $12.06 and $51.81 around the front page in May 1998](CARD.png)

The comparison, the prices and the words "virtually the same information" are those of Gur Huberman and Tomer Regev of Columbia University's business school, in The Journal of Finance, February 2001.

| Day | Closing price | What |
|---|---|---|
| November 26, 1997 | $11.88 | the day before the report in Nature |
| November 28, 1997 | $15.25 | the first trading day after it |
| May 1, 1998 | $12.06 | the Friday before the front page |
| May 4, 1998 | $51.81 | the Monday after the front page |
| May 8, 1998 | $33.25 | the end of that week |
| November 11, 1998 | $32.62 | the day before the report on failed repeats |
| November 12, 1998 | $24.88 | the day of that report |

On Monday, May 4, 1998 the stock opened at $85, far above its close.

| Worked out here from the printed prices | |
|---|---|
| discovery, dollars a share | 3.38 |
| front page, dollars a share | 39.75 |
| front page against discovery, times | 11.8 |
| discovery, percent | 28.4 |
| front page, percent | 329.5 |
| bought at the Monday opening, by Friday, percent | -60.9 |
| fall on November 12, 1998, percent | -23.8 |
| November 12, 1998 against May 1, 1998, times | 2.06 |
| $1.80 of 2004 in dollars of 1998 | 1.55 |

## What it means
Nature, a science journal, published the discovery. The Times reported it the same day on page A28. By May 1, 1998 the stock was back near its old price. Then the Times told the story in the upper left corner of page one, with the label "A special report" and a quotation from the Nobel laureate James Watson. The rise of that Monday was bigger than all but two of the more than 28 million daily returns from 1963 to 1997 that the study compared, for stocks priced at $3 or more.

## It spread to other companies
![Rise on May 4, 1998: EntreMed 330%, seven other biotech stocks 75%, the 134 other stocks in the biotech index 7.5%, the whole Nasdaq 0.29%](CARD_2.png)

| Monday, May 4, 1998 | Rise |
|---|---|
| EntreMed | 330% |
| Seven other biotech stocks, those up more than 25% | 75% |
| The 134 other stocks in the biotech index, average | 7.5% |
| Bristol-Myers Squibb | 3.12% |
| The whole Nasdaq | 0.29% |

The study's search of the ABI Inform database turned up no mention of the seven companies from May 1 to May 4. Bristol-Myers Squibb, which was working with EntreMed, gained $3.3 billion in market value; the study attributes at least part of that to the article.

## Patients, Watson and the Times
- **Patients.** TIME wrote that patients "jammed their doctors' phone lines". ScienceWriters, the magazine of the National Association of Science Writers, quotes the question of a rich and very sick patient to a New York cancer doctor, and the National Cancer Institute's statement that tests in people would most likely not begin until 1999.
- **Watson.** The Times quoted him: "Judah is going to cure cancer in two years." In a letter that the Times printed, he wrote that his recollection was "quite different": he had spoken of when trials should begin and of when their result would be known. The Times stood by the quotation.
- **The correction.** The Times wrote that it had paraphrased the head of the National Cancer Institute imprecisely: "He did not say the drugs were his highest priority." He had said that he was "putting nothing on a higher priority" than testing them in patients.
- **The editor.** Joseph Lelyveld, then executive editor, told The New York Observer that he thought the story would go on the front page again, with the warnings "more forceful and marshaled higher".

## What became of the drugs
- **Endostatin.** In a trial published in 2006, 42 patients with advanced neuroendocrine tumors were treated. Of the 40 who could be judged, none had a partial response by the rules of the World Health Organization. The side effects were minimal.
- **Angiostatin.** A trial published in 2006 gave it with chemotherapy to 24 patients with advanced lung cancer, and 39.1% had a response. There was no group with chemotherapy alone, so the summary can't show what angiostatin added.
- **EntreMed.** It gave up its rights to endostatin in 2004, and its stock traded for about $1.80 that October. In 2014 it changed its name to CASI Pharmaceuticals.

## What the other side says
- The article quoted doubters. The study calls some of its experts "quite restrained", and TIME, which was critical, found "nothing factually inaccurate" in it "apart from certain omissions".
- A spokeswoman of the Times said that the 1997 stories were narrower and that the new one was a broader piece about optimism among researchers.
- The idea was sound. By October 2004 the FDA had approved Avastin, another drug that attacks a tumor's blood supply.

## What speaks against a big reading
- It is one company and one Sunday. The authors write that such clean circumstances are rare.
- The November rise includes the newspapers and television of that day, the Times among them. It isn't the effect of the science journal alone.
- Readers and investors bought the stock, not the newspaper. Other media carried the story on Sunday night and Monday.
- The price fell back quickly: $33.25 by Friday. Much of the rise lasted for months all the same.

More in `LIMITS.md`.

## Sources
- **The study:** https://business.columbia.edu/sites/default/files-efs/pubfiles/1555/contagious.pdf
- **ScienceWriters, Spring/Summer 1998:** https://www.nasw.org/sites/default/files/sciencewriters/html/sprsu98tex/kolata.htm
- **TIME, May 18, 1998:** https://time.com/archive/6732776/the-hope-the-hype/
- **The first trial:** https://www.pbs.org/wgbh/nova/cancer/trials.html
- **The trial of endostatin, 2006:** https://pubmed.ncbi.nlm.nih.gov/16877721/
- **The trial of angiostatin, 2006:** https://pubmed.ncbi.nlm.nih.gov/16282244/
- **Salon, October 12, 2004:** https://www.salon.com/2004/10/12/cancer_two/
- **The new name:** https://biohealthinnovation.org/entremed-drops-the-name-entremed-washington-business-journal/

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` works everything out again from `sources/printed_numbers.tsv` and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: the prices stand on pages 388, 390 and 391 of the study, the other stocks on pages 392 to 395.
