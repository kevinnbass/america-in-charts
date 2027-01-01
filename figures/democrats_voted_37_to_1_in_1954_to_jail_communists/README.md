# Democrats voted 37 to 1 in 1954 to jail Communists

**On August 17, 1954, the Senate voted 41 to 39 to make it a crime, with up to five years in prison, to belong knowingly to the Communist Party. Democrats voted 37 to 1 for it, Republicans 38 to 3 against it. In the House the same day, Democrats voted 151 to 1 to accept that clause. Two days later the crime of membership was dropped; the final law points to the penalties of an older one instead.**

![The Senate roll call of August 17, 1954: 37 Democrats for prison and 1 against, 3 Republicans for and 38 against, Morse, an independent, for](CARD.png)

| Vote of August 17, 1954 | Party | Yes | No | Didn't vote |
|---|---|---|---|---|
| Senate, Humphrey's amendment | Democrats | **37** | **1** | 9 |
| | Republicans | 3 | 38 | 7 |
| | Independent (Morse) | 1 | 0 | 0 |
| | **All** | **41** | **39** | **16** |
| House, motion to accept the Senate's text | Democrats | **151** | **1** | 61 |
| | Republicans | 56 | 99 | 63 |
| | Independent (Reams) | 1 | 0 | 0 |
| | **All** | **208** | **100** | **124** |

Every name with its vote: `tables/senate_aug_17_1954.tsv` and `tables/house_aug_17_1954.tsv`.

- **For prison:** John Kennedy, Lyndon Johnson, Hubert Humphrey, who offered the amendment, and Albert Gore Sr.
- **Against:** Joseph McCarthy and Barry Goldwater, both Republicans. The one Democrat was Pat McCarran of Nevada.
- **The three Republicans for it:** Thomas Kuchel, William Langer and Margaret Chase Smith.

## What it means in plain words
The clause read: "Whoever knowingly and willfully becomes or remains a member of (1) the Communist Party" shall "upon conviction be punished" (page 14725). Humphrey gave the penalty as "not more than 5 years imprisonment and/or a fine of not more than $10,000" (page 14716).

Wayne Morse, an independent, recalled how it began: "a group of three, at first", Kennedy, himself and Humphrey. Humphrey answered: "The Senator is absolutely correct" (page 14717).

Russell Long, a Democrat from Louisiana: "if I have a choice between making Communists register and putting them in jail, I want them to be put in jail" (page 14725).

![The House vote of August 17, 1954: Democrats 151 to 1 for the prison clause, Republicans 56 for and 99 against](CARD_2.png)

The House vote told its negotiators to accept the Senate's text. It was not a vote on a finished law.

## What the other side says
The Republicans had a reason, and it wasn't mercy. John Marshall Butler of Maryland said that the clause would have "destroyed the Internal Security Act, because that act provides that Communists must register. But under the fifth amendment a man cannot be forced to testify against himself" (page 14724). If membership is a crime, nobody can be made to sign up as a member.

## What speaks against a big reading
- **It didn't become law in that form.** On August 19 the clause was replaced. Members became "subject to all the provisions and penalties of the Internal Security Act of 1950" (page 15236). The Senate passed that 79 to 0, the House 265 to 2.
- **Five days earlier both parties had voted for a prison clause.** On August 12 the Senate took Humphrey's first text with the same penalty 84 to 0 and the whole bill 85 to 0. McCarthy and Goldwater voted yes both times (page 14234). That text was narrower: a member also had to commit an act for the party's purposes (pages 14718 and 15111).
- **Minutes after the 41 to 39, the Senate passed the whole bill, prison clause included, 81 to 1.** McCarthy and Goldwater voted yes. The one no came from a Democrat, Estes Kefauver (page 14729).
- **Two more Democrats had first voted no.** Kefauver and Alton Lennon withdrew their votes because of pairs with absent senators (page 14726).
- More in `LIMITS.md`.

## The two seats
Elizabeth Warren holds the seat that was Kennedy's (Massachusetts, class I). Chuck Schumer holds the seat that was Herbert Lehman's (New York, class III). Kennedy and Lehman both voted yes. That is by the Senate's list of December 15, 2026: `tables/seats_now.tsv`.

## Sources
- Congressional Record, Senate, August 17, 1954, pages 14716 to 14729: https://www.govinfo.gov/content/pkg/GPO-CRECB-1954-pt11/pdf/GPO-CRECB-1954-pt11-7-1.pdf
- Congressional Record, House, August 17, 1954, pages 14849 to 14851: https://www.govinfo.gov/content/pkg/GPO-CRECB-1954-pt11/pdf/GPO-CRECB-1954-pt11-7-2.pdf
- Congressional Record, Senate, August 12, 1954, page 14234: https://www.govinfo.gov/content/pkg/GPO-CRECB-1954-pt11/pdf/GPO-CRECB-1954-pt11-3-1.pdf
- Congressional Record, August 19, 1954, Senate pages 15102, 15111 and 15121, House pages 15236 and 15237: https://www.govinfo.gov/content/pkg/GPO-CRECB-1954-pt12/pdf/GPO-CRECB-1954-pt12-1.pdf
- Parties in the Senate: Senate Historical Office, "Senators of the United States, 1789 to present": https://www.senate.gov/artandhistory/history/resources/pdf/chronlist.pdf
- Parties in both chambers: congress-legislators: https://unitedstates.github.io/congress-legislators/legislators-historical.json ; for the House also Voteview: https://voteview.com/data
- The seats: https://www.senate.gov/general/contact_information/senators_cfm.xml
- The law: 50 U.S.C. 841 to 844: https://www.law.cornell.edu/uscode/text/50/841

The roll call page is in `sources/congressional_record_1954_page_14726.jpg`, the other quoted pages in `sources/congressional_record_1954_quoted_pages.pdf`. Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts both roll calls again and stops on any changed vote, party or number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: take the 41 names under "YEAS" on page 14726 and strike Kuchel, Langer and Smith of Maine (Republicans) and Morse (independent). 37 are left.
