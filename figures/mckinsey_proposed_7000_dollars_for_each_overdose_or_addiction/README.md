# McKinsey proposed a price for each overdose or addiction tied to OxyContin: $7,000, to be paid to the insurer

**In December 2017 the consulting firm McKinsey showed Purdue Pharma, the maker of OxyContin, a proposed payment of $7,000 for each overdose or opioid use disorder tied to the pill. The money was to go to the insurance company that covered the patient. Purdue did not implement it. McKinsey agreed in court documents that this is true.**

![Two passages from the Agreed Statement of Facts with the key words marked: "pay insurance company payors" and "$7,000 rebate per OD/OUD"](CARD.png)

McKinsey also worked for the FDA, which paid it to assess the system that watches the safety of all prescription drugs. In 2014 it had told the FDA: "It is McKinsey's long-standing policy to serve competing clients and clients with potentially conflicting interests". The sentence goes on and says that it does so "without compromising McKinsey's professional responsibility to maintain the confidentiality of client information." The next one promises that consultants who served the FDA would typically stay away from a competitively sensitive project for two years.

## The short post, sentence by sentence

> In American health care, even your overdose has a price.
>
> McKinsey's 2017 plan, never carried out, to keep insurers covering OxyContin: its maker pays them $7,000 per overdose.
>
> Not you.

Everything in the table is from one paper, the [Agreed Statement of Facts in United States v. McKinsey](https://www.justice.gov/usao-ma/media/1380236/dl) of December 13, 2024. The PDF has 71 pages, and each page has its number at the foot.

| Words of the post | Fact or opinion | What the paper says | Where |
|---|---|---|---|
| In American health care, even your overdose has a price. | **Opinion**, a verdict on a whole industry | The fact under it is one proposal by one firm for one drug maker: "a proposed $7,000 rebate per OD/OUD". OD is overdose, OUD is opioid use disorder | page 59, paragraph 181 |
| McKinsey's 2017 plan | Fact. "Plan" is our word | "In 2017, MCKINSEY proposed several options for innovative contracts". The $7,000 was on a slide of December 2017 | page 57, paragraph 178; pages 58 and 59, paragraph 181 |
| never carried out | Fact | "Purdue Pharma did not implement MCKINSEY's proposals." | page 59, paragraph 183 |
| to keep insurers covering OxyContin | Fact | "to show payors that their interests were aligned with Purdue Pharma and that they should therefore keep covering OxyContin." The paper names a second purpose, too: to "align incentives with payors to address the opioid crisis." | page 57, paragraph 177; page 58, paragraph 179 |
| its maker pays them | Fact about the plan; no such payment was made | "The event-based rebates would have Purdue Pharma pay insurance company payors a penalty (through a specified rebate) in the event of an OxyContin-related overdose." Purdue "manufactured, distributed, and sold" the pill | page 58, paragraph 179; page 2, paragraph 4 |
| $7,000 per overdose | Fact, and not the whole: the same sum was proposed for each opioid use disorder | "included a proposed $7,000 rebate per OD/OUD" | page 59, paragraph 181 |
| Not you. | Our reading of who gets the money | The payee that the paper names is "insurance company payors" | page 58, paragraph 179 |

Both sides agreed to the facts: "The parties stipulate and agree the facts set forth in this Statement of Facts are true and correct." (page 68, paragraph 225)

To check it by hand, open the PDF, go to pages 57 to 59 and read paragraphs 177 to 183.

## The record in order

| When | What | Paragraph |
|---|---|---|
| 2007 | A Purdue company pleads guilty to falsely marketing OxyContin as less addictive. McKinsey knew, and kept working to improve its sales | 22, 24 |
| March 2014 | McKinsey tells the FDA its conflict policy and the typical pause of two years | 213 |
| May 2016 | McKinsey consultants talk about a pitch to Purdue. One suggests offering the expertise of a colleague on the FDA project, because it "would be v[ery] useful for them in opioids" | 218 |
| no date given | Insurers threaten to stop paying for OxyContin | 174 |
| September 2017 | McKinsey gives the FDA a written final assessment of its drug safety system | 219 |
| fall of 2017 | McKinsey is hired to work on keeping OxyContin on the insurers' lists | 175, 177 |
| November 16, 2017 | A consultant emails slides with the rebate: "want to see how 'bold' we should go" | 180 |
| December 2017 | A slide for Purdue has the $7,000. The possible cost for the seven biggest payer accounts: $52.8 million to $123 million | 181, 182 |
| no date given | Purdue did not implement the proposals | 183 |
| January 3, 2018 | A consultant who had co-led the FDA project spends the day at Purdue's headquarters, advising on how to cut costs | 220 |
| July 4, 2018 | One senior partner writes to another about "eliminating all our documents and emails" | 192 |
| August 22, 2018 | The same partner's to-do list: "delete old pur documents from laptop" | 197 |
| February 3, 2021 | McKinsey dismisses both senior partners | 209 |
| December 13, 2024 | McKinsey agrees to pay $650 million | release |
| May 22, 2025 | One former senior partner is sentenced to six months in federal prison | notice of the inspector general |

Paragraphs are those of the Agreed Statement of Facts. The exact words and pages are in `tables/1_what_the_papers_say.tsv`.

## The money

| What | Dollars |
|---|---:|
| Purdue to McKinsey, 75 jobs from 2004 to 2019, approximately | $93,546,499 |
| FDA to McKinsey for the safety system project, three invoices | $5,092,242.46 |

The settlement of $650 million has four parts:

| Part | Dollars |
|---|---:|
| Civil settlement | $323,020,647.75 |
| Criminal penalty | $231,432,853.25 |
| Forfeiture, all that Purdue had paid McKinsey | $93,546,499.00 |
| Virginia Medicaid Fraud Control Unit | $2,000,000.00 |
| **Together** | **$650,000,000.00** |

It is due with interest in five installments, the last one on December 16, 2028 (`tables/3_the_installments.tsv`).

## How to check

`python3 build/count.py --check` adds up the money and tests every number of the tables, the card and this page. Save the documents under the names in `sources.tsv` and run `python3 build/count.py --check --papers FOLDER`: it looks up every quotation on its page. The first command also tests that every quotation under "The short post, sentence by sentence" stands in `tables/1_what_the_papers_say.tsv`. `python3 build/draw.py card.json CARD.png` draws the card (needs Pillow).

What speaks against a big reading: `LIMITS.md`. All addresses, days and checksums: `sources.tsv`.
