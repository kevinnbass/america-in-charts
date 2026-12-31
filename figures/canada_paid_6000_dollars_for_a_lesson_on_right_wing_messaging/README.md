# Canada paid $6,000 for a lesson on right-wing messaging

![The plan of the lesson, cut out of the contract. During the session: Explanation of right wing messaging/Maslow's hierarchy of needs, 20 minutes. Right-wing message analysis of the Ambassador's recent TV interviews, 20 minutes. Interview prep with conservative slant, 20 minutes. Beside it: $6,000, paid on April 16, 2025. Below, what the firm said about its later chief executive in 2019, and the eight clients it trained: only Canada's filing names the right, and only Canada paid.](CARD.png)

**A second card, one point only:**

![Canada paid a former Pelosi aide's firm $6,000 to explain right-wing messaging](CARD__v2.png)

[That card in words](ALT__v2.txt). Draw it again: `python build/bigcard.py build/card_v2.json CARD__v2.png`.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

In March 2025 Canada's embassy in Washington ordered "a 2-hour session on right-wing media and messaging" and one hour of media training from a firm called Signal Group. The fee was $6,000. [The contract](https://efile.fara.gov/docs/7433-Exhibit-AB-20250505-4.pdf) is on file at the Justice Department: the fee on page 16 of the PDF, the signatures on page 19, the plan on page 20. Three items of the plan have a time next to them:

> Explanation of right wing messaging/Maslow's hierarchy of needs (20mins)

> Right-wing message analysis of the Ambassador's recent TV interviews (20mins)

> Interview prep with conservative slant (20mins)

[The firm's report](https://efile.fara.gov/docs/7433-Supplemental-Statement-20250829-2.pdf) for the six months to July 31, 2025 lists the payment in item 14: April 16, 2025, "Media Training", $6,000.

The firm's chief executive signed the contract. When he joined in 2019, [the firm announced](https://www.prnewswire.com/news-releases/house-leadership-aide-blake-androff-joins-signal-group-as-executive-vice-president-300924510.html) that he came "most recently from the Office of Speaker of the House of Representatives Nancy Pelosi", and that he was "responsible for crafting the successful messaging and legislative strategy that resulted in Democrats taking back control of the U.S. House of Representatives in 2018".

[Every quotation, with its document, address, day and page](tables/quotations.tsv).

## Eight clients of one firm

The report lists media training for eight foreign clients in that half year (item 11). It says of seven of them that no compensation was received (appendix, page 13 of the PDF). [The table with every address](tables/eight_clients.tsv).

| Client | Day of the agreement | Words of its filing on the job | Paid |
| --- | --- | --- | ---: |
| [Embassy of Canada](https://efile.fara.gov/docs/7433-Exhibit-AB-20250505-4.pdf) | 2025-03-03 | "a 2-hour session on right-wing media and messaging" | $6,000 |
| [Embassy of Italy](https://efile.fara.gov/docs/7433-Exhibit-AB-20250505-12.pdf) | 2025-02-11 | "Media relations and messaging strategy advice with multiple embassies in attendance" | $0 |
| [An Italian politician](https://efile.fara.gov/docs/7433-Exhibit-AB-20250505-5.pdf) | 2025-02-20 | "media relations and strategy advice for one day" | $0 |
| [Embassy of Moldova](https://efile.fara.gov/docs/7433-Exhibit-AB-20250505-6.pdf) | 2025-02-21 | "Media relations and strategy advice on one day" | $0 |
| [Embassy of Romania](https://efile.fara.gov/docs/7433-Exhibit-AB-20250505-7.pdf) | 2025-03-13 | "Media relations strategy and advice in one meeting" | $0 |
| [Embassy of Poland](https://efile.fara.gov/docs/7433-Exhibit-AB-20250505-8.pdf) | 2025-03-18 | "Media relations strategy and advice in one meeting" | $0 |
| [Embassy of Britain](https://efile.fara.gov/docs/7433-Exhibit-AB-20250505-11.pdf) | 2025-03-20 | "media relations strategy and advice" | $0 |
| [Delegation of the European Union](https://efile.fara.gov/docs/7433-Exhibit-AB-20250505-10.pdf) | 2025-03-28 | "Media relations strategy and advice to the European Delegation Mission to the US in one meeting" | $0 |

## The firm's filings, searched

The rule: every contract filing (Exhibit AB and C), amendment and half-year report of Signal Group in our copy of the Justice Department's list, 29 documents from July 2024 to August 2025, searched for six words: right-wing (also "right wing"), conservative, slant, left-wing, Republican and Democrat. The filing on Canada has right-wing 5 times, conservative 3 times and slant once. The other 28 have none of the six. The control word "media" is in 12 of the 29. [All 29 with their counts](tables/the_firms_filings_searched.tsv). The registration of the firm and the forms of single employees were not searched.

## What speaks against a big reading

1. **The firm trained five other embassies in the same half year:** Britain, Italy, Poland, Romania and Moldova. Media training is nothing unusual for an embassy. The report lists the delegation of the European Union and one Italian politician, too.
2. **The contract orders the lesson. No document I have shows what was said in the room.** The payment is reported as "Media Training".
3. **The press told of the lesson in Canada.** [The Deep Dive](https://thedeepdive.ca/canadian-embassy-hired-democratic-operative-to-explain-gop-messaging/) wrote about it on August 21, 2025, and names the Pelosi connection as well.
4. **The $6,000 covers more than the lesson.** One of the three hours is media training for the embassy. The contract gives no price for each part.
5. **Canada later ordered a course that names both sides.** In [a contract filed in September 2025](https://efile.fara.gov/docs/7651-Exhibit-AB-20250924-1.pdf) another firm, KNP Communications, was to teach the embassy, among other things, "red/blue" audiences, for $5,750.
6. **The other filings are short.** Seven clients had no written contract, so their filings hold one or two lines on the job. What they were taught can have been about the right, too. Canada's embassy was itself at a free meeting with several embassies, by the filing on Italy.
7. **The head of the firm left Pelosi's office in 2019.** That was more than five years before the contract. Who taught the lesson isn't in the contract.
8. **An embassy in Washington has a plain reason to learn how the governing party talks.** The contract itself gives no reason.

## Check it

Open [the contract](https://efile.fara.gov/docs/7433-Exhibit-AB-20250505-4.pdf) and go to page 20. To check the tables and the card you need Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the documents of [the list of sources](sources.tsv) in one folder, `--papers FOLDER` finds every quotation in its document and searches the 29 filings again; it needs `pdftotext`. The lines on the card are cut out of the scan at the Justice Department. The red marks are ours, and the third line stands in a box of its own.
