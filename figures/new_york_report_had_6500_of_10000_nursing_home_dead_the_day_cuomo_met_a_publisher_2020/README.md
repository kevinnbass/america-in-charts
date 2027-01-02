# New York's nursing home report had about 6,500 of about 10,000 dead. The same day, Governor Cuomo met with a publisher about his book

**A draft of New York State's report on COVID-19 in nursing homes had about 10,000 dead residents. The report published on July 6, 2020 had about 6,500. On that same day, Governor Andrew Cuomo was in a meeting with a publisher about his book on leadership in the pandemic. Its contract guaranteed him $5.2 million. Witnesses said that the same senior official who was the key contact for the book decided that only deaths inside the homes would be in the report.**

![Two bars: about 10,000 dead residents in the draft, about 6,500 in the report published on July 6, 2020, about 3,500 left out. Below: $5.2 million guaranteed for the book](CARD.png)

| Two counts of the dead | About | Printed page |
|---|---|---|
| Residents dead, wherever they died (draft) | 10,000 | 39 |
| Residents dead inside the homes (published report) | 6,500 | 39 |
| Left out (our subtraction) | 3,500 | |

| Day | What happened | Printed page |
|---|---|---|
| July 6, 2020 | The nursing home report is published | 39 |
| July 6, 2020 | The governor and a senior official of his office meet with a publisher about the book | 28 |
| July 8, 2020 | The auction for the book begins, with three publishers | 28 |
| July 10, 2020 | That publisher wins the auction | 28 |
| August 19, 2020 | The governor is asked on the radio about the money | 28 and 29 |
| February 10, 2021 | Legislators who had asked for the data in August 2020 get an answer | 41 |

| The money for the book | Amount | Printed page |
|---|---|---|
| Guaranteed to the governor | $5.2 million | 27 |
| Of it paid by the time of publication | $3.12 million | 27 |
| Of it scheduled for October 2021 and October 2022 | $2.08 million | 27 |

The pages are those of the report that the law firm Davis Polk wrote for the Judiciary Committee of the New York State Assembly, dated November 22, 2021.

## What it means in plain words
A nursing home resident who was moved to a hospital and died there was in the draft's number and not in the published one. The published report didn't explain why those deaths weren't disclosed.

![The passage on page 40: witnesses said that the same senior official who was the key point person for the book decided that only deaths inside the homes would be included](CARD_2.png)

The investigators found that the governor and his senior staff "were not fully transparent with the public regarding the number of COVID-19 deaths among nursing home residents" (page 41).

On August 19, 2020, a radio host asked the governor if he got a lot of money for the book. By the station's transcript he answered: "Well, only if you sell a lot of copies." Asked about an advance, he said that it would be in his financial disclosure and that the host would have to wait. The investigators print the first answer with "[I]" in the place of "you".

## What the other side says
- The published number was labeled as deaths inside the homes. The investigators call the description of the data "technically accurate" (page 40).
- Witnesses named reasons for leaving the other deaths out: they were harder to collect and verify, the higher number would have distracted from the report's message, and it wouldn't have matched what had been published until then (page 40).
- The governor's lawyers said that a small number of state employees "voluntarily assisted" with the book, and that it didn't take away from their state duties (page 27). They said that nothing about the reporting of the data was unlawful (page 37).

## What speaks against a big reading
- **The same day is not a reason.** The investigators don't say that the number was cut for the book.
- **It is not a judgment.** It is the report of a law firm to a committee of the Assembly. Who decided is told by witnesses, and the official isn't named in it.
- **The numbers are round.** The report says "approximately" for both.
- **Nothing here says that the state's order of March 25, 2020 killed anybody.** The investigators found no evidence to suggest that it increased the deaths in nursing homes, and they made no medical review (page 37). More in `LIMITS.md`.

## Sources
- Davis Polk & Wardwell, "Impeachment Investigation Report to Judiciary Committee Chair Charles Lavine and the New York State Assembly Judiciary Committee", November 22, 2021: https://nyassembly.gov/write/upload/postings/2021/pdfs/20211122_99809a.pdf
- WAMC Northeast Public Radio, "Gov. Cuomo On WAMC's Northeast Report 8/19/20", August 19, 2020, transcript: https://www.wamc.org/wamc-news/2020-08-19/gov-cuomo-on-wamcs-northeast-report-8-19-20
- Governor of New York, transcript of the WAMC interview of July 10, 2020: https://www.governor.ny.gov/news/audio-rush-transcript-governor-cuomo-guest-wamc-northeast-public-radio-alan-chartock-7

Days and checksums: `sources.tsv`. The passages word for word: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` reads the numbers out of the passages again and stops on any changed one. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open the report at printed pages 27, 28, 39, 40 and 41 (PDF pages 30, 31, 42, 43 and 44).
