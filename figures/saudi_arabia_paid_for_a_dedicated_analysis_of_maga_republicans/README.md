# Saudi Arabia paid for "a dedicated analysis of MAGA Republicans"

![Large, cut out of page 6 of the contract: Reports will include a dedicated analysis of MAGA Republicans, including within the DC Beltway Elite audience. Below it $68,450, paid by the Saudi embassy on February 25, 2026, and who is named in the contract: MAGA Republicans once, Democrats 0 times, independents 0 times. At the bottom the interviews as bars. 2025: 1,000 US voters, 300 informed voters, 300 DC Beltway Elites. 2023: the same three groups and voters in five states, no party named.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

The Saudi embassy paid $68,450 for a survey of Americans. The contract orders 1,600 interviews and one extra: "a dedicated analysis of MAGA Republicans". It names no other political group. The embassy and the polling firm, Certus Insights, signed it on November 25, 2025. The Justice Department publishes it, because firms that work for foreign governments have to file such contracts there.

## The sentence

[The contract](https://efile.fara.gov/docs/6801-Exhibit-AB-20260127-6.pdf), page 6:

> Reports will include a dedicated analysis of MAGA Republicans, including within the DC Beltway Elite audience.

The survey is "on American attitudes and perceptions of Saudi Arabia and related current events". On the results, page 7 says that "all data, analysis, reports, and other deliverables produced under this Statement of Work are confidential and proprietary to the Embassy of the Kingdom of Saudi Arabia".

[Every quotation with its document, page, day and address](tables/quotations.tsv).

## Who is named

[The words searched, with the rule](tables/what_was_counted.tsv):

| Where | Pages | Letters searched | Times | Note |
| --- | --- | --- | ---: | --- |
| contract of 2025 | 6 to 8 | MAGA | 1 | in "MAGA Republicans" |
| contract of 2025 | 6 to 8 | Republican | 1 | in "MAGA Republicans" |
| contract of 2025 | 6 to 8 | Democrat | 0 |  |
| contract of 2025 | 6 to 8 | independent | 0 |  |
| contract of 2025 | 6 to 8 | Saudi Arabia | 7 | control, must be found |
| whole filing of 2026 | 1 to 8 | MAGA | 1 | in "MAGA Republicans" |
| whole filing of 2026 | 1 to 8 | Republican | 1 | in "MAGA Republicans" |
| whole filing of 2026 | 1 to 8 | Democrat | 0 |  |
| whole filing of 2026 | 1 to 8 | independent | 0 |  |
| whole filing of 2026 | 1 to 8 | Saudi Arabia | 11 | control, must be found |
| contract of 2023 | 6 to 14 | MAGA | 0 |  |
| contract of 2023 | 6 to 14 | Republican | 0 |  |
| contract of 2023 | 6 to 14 | Democrat | 0 |  |
| contract of 2023 | 6 to 14 | independent | 2 | both times "independent contractor", no voters |
| contract of 2023 | 6 to 14 | Iowa | 1 | control, must be found |

## Who was asked

[The interviews of one survey](tables/interviews.tsv), by the contracts of 2025 and [2023](https://efile.fara.gov/docs/6801-Exhibit-AB-20231102-4.pdf):

| Contract | Group | Interviews |
| --- | --- | ---: |
| 2025 | US voters | 1,000 |
| 2025 | “informed” US voters | 300 |
| 2025 | “DC Beltway Elites” | 300 |
| 2023 | US voters | 1,000 |
| 2023 | “informed” US voters | 300 |
| 2023 | “DC Beltway Elites” | 300 |
| 2023 | Iowa voters | 300 |
| 2023 | Maine voters | 300 |
| 2023 | South Dakota voters | 250 |
| 2023 | Colorado voters | 400 |
| 2023 | Indiana voters | 400 |

That makes 1,600 in 2025 and 3,250 in 2023. The contract of 2023 had five surveys a year, at $83,700 each. It was made with the agency Qorvis and not with the embassy. The filing names the client as "The Kingdom of Saudi Arabia (through Qorvis Holding Inc.)".

## What was paid

[The payments](tables/payments.tsv) that the firm reported for [the six months to March 31, 2026](https://efile.fara.gov/docs/6801-Supplemental-Statement-20260812-14.pdf), item 14:

| Day | Sum | For what |
| --- | ---: | --- |
| Feb. 10, 2026 | $50,000 | an earlier survey, May and June 2025; not part of this contract |
| Feb. 25, 2026 | $68,450 | the survey of December 2025, the one in this contract |

For another $35,000 the embassy could order a report on news and social media. It would look at "how key political influencers responded to the visit" and at "viral posts, and influential accounts shaping the conversation", with "recommendations for how the Embassy may wish to engage, clarify, or expand messaging based on the public conversation".

## What speaks against a big reading

1. **The surveys have run by the same method since 2017.** The contract says so: "The survey will continue tracking core attitudes using the consistent methodology employed since 2017." Saudi Arabia didn't begin to poll Americans because of MAGA Republicans.
2. **They asked all voters, not only Republicans.** 1,000 of the 1,600 interviews are a national survey of US voters.
3. **The contract gives no reason.** It doesn't say why MAGA Republicans get an analysis of their own, and we don't know.
4. **Other groups can be looked at, too.** Page 7 says: "Full cross-tabulations and/or the data file will be provided upon request." With such tables the embassy could compare any groups that the survey asked about. Only one group is ordered by name.
5. **The report on news and social media is an option.** Both boxes on page 8, yes and no, are empty, and no payment for it is in the firm's report. That report would also look at "differences in tone, emphasis, and criticism across ideological segments", so not at one side only.
6. **We compare two contracts.** They are the ones of November 2023 and November 2025. The sentence may have stood in one between them.
7. **It was filed in the open.** The firm gave the contract to the Justice Department, and anybody can read it. On page 2 it is asked whether the work includes "political activities", and "No" is ticked.

## Check it

Python 3.11 or later, [Pillow](build/requirements.txt), and for the documents `pdftotext` (poppler). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the three PDFs in a folder, `--papers FOLDER` finds every quotation on its page and counts the words again. [Addresses, days and file hashes](sources.tsv).

The sentence on the card is cut out of the scan of page 6. It fills one line and one word there, and we straightened it and set it in three lines. The yellow marks are ours. The day of the signatures is written by hand on page 8, so we read it by eye. In the scan's text layer two figures 1 are misread as the letter l ("N=l,600", "N=l,000"); the page itself has 1,600 and 1,000, and the check corrects that.
