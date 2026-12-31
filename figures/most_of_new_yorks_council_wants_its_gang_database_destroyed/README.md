# Most of New York's City Council wants its gang database destroyed

27 of the 51 members of New York's City Council have signed on to a bill that orders the police to destroy the city's gang database (read December 31, 2026). It is in committee, and nobody has voted on it.

![Paragraphs b and c of the bill, marked yellow: "no agency shall establish a successor database" and "shall destroy all information contained therein"](CARD.png)

![Boston, 231 nonfatal shootings, 2010 to 2014: the odds of solving a shooting over gangs or drugs were 23 where those of the other shootings are set at 100. Under it: about 60% of New York's shootings have to do with gangs or crews, the police say](CARD_B.png)

## What speaks against a big reading

- **No paper here shows that the database solves murders.** The Inspector General for the police didn't count it. A deputy police commissioner told the Council on February 24, 2025: "No, we just haven't done that analysis either way." The question was if independent studies show that the database reduces violent crime.
- **Prosecutors told the Inspector General that the database is "of limited use to them in their work".** Being on the list isn't evidence in court. Several offices gather their own information on gangs.
- **The police hold gang information in other places, too.** The Inspector General says so. The bill doesn't mention ordinary case files.
- **Los Angeles quit California's gang database in 2020 and cleared 80 murders for every 100 new ones in 2025,** one more than New York.
- **99% of the names were Black or Hispanic people in December 2022.** The Inspector General reports the public's worry about that.
- **The list had many faults.** In a sample of 494 entries, 179 (36.2%) were overdue for a review. The sample was mostly random; 26 files of children were picked on purpose.

More: [LIMITS.md](LIMITS.md).

## What the bill orders

Int. 460 of 2026, introduced January 29, 2026. The same words stood in two earlier bills, of 2022 and 2024, that ended without a vote in committee.

| Paragraph | What it orders |
|---|---|
| b | "The criminal group database shall be abolished pursuant to this section and no agency shall establish a successor database that has the same or substantially similar features." |
| c | "No later than 2 years after the effective date of the local law that added this section, the commissioner shall abolish the criminal group database and shall destroy all information contained therein." |
| d | Within 10 days the commissioner asks federal and state agencies with a sharing agreement to destroy what they got. |
| e | Until then no employee may use the database, except to carry out the law or to answer a request for records. |
| f | Within 10 days all records go to the Inspector General. After that no police employee may see them. |
| g, h | Within 180 days everybody who is or was on the list gets a letter, and the public is told how to ask for records. |

All paragraphs: `tables/4_the_bill_by_paragraphs.tsv`. The 27 members and the Public Advocate: `tables/5_who_signed_on.tsv`.

## Murders cleared in 2025 for every 100 new ones

![Murders cleared in 2025 for every 100 new ones: Los Angeles 80, New York 79, Philadelphia 76, Houston 75, United States 69](CARD_C.png)

| Place | Murders | Cleared | Per 100 |
|---|---:|---:|---:|
| Los Angeles | 225 | 181 | 80.4 |
| New York | 280 | 221 | 78.9 |
| Philadelphia | 224 | 170 | 75.9 |
| Houston | 272 | 203 | 74.6 |
| United States | 13,471 | 9,268 | 68.8 |
| Chicago (not on the card) | 416 | 115 | 27.6 |

All rows come from the Murder Accountability Project. Clearances of older murders count in. Cleared mostly means that somebody was arrested and charged, not convicted.

Chicago isn't on the card. Its row comes from the Project's own request and not from the FBI. The Trace puts Chicago's rate for 2025 between 65 and 79, so the two can't be measured the same way.

New York's own report has 255 clearances for 287 murders in 2025, or 88.9 for every 100. Of them 147 were cleared in the quarter in which they were filed, or 51.2 for every 100.

## The size of the list

| Day | Active entries |
|---|---:|
| December 2022 | 16,141 |
| June 26, 2024 | 13,989 |
| October 6, 2025 | 8,563 |

In 2025 the police went through 3,846 entries that nobody had put up for review. They took 3,478 off the list and renewed 368. The newest number on record here is of October 6, 2025. A name taken off no longer shows in a search, but it isn't deleted.

The Inspector General made 17 recommendations in 2023. None of them asks for the end of the database.

## What the police say it's for

- "In particular, when an individual is shot or killed, the database allows us to immediately identify whether that person is part of a gang. [...] This intelligence assists the investigators working to solve the crime, and even more important, helps us prevent retaliatory violence." A deputy commissioner to the Council, February 24, 2025.
- On the indictment of 27 people in April 2025: "Every single person indicted was listed in the database." The police commissioner to the Council, May 29, 2025.
- "If you want to work with us to improve the database we are eager to sit down and discuss this together, but don't eliminate it. Doing so will make our city and its people less safe." The same day.
- "Usually every year it's about 60 percent, but we feel also that it is higher, probably about 70 percent of our shootings citywide have a gang or crew nexus." The chief of department, April 2, 2026.

## What the mayor said

- As a candidate, asked if he would support and sign a law to abolish the database: "I have supported that proposal, it's one that I've supported because of, the vast dragnet has meant the inclusion of New Yorkers on the basis of whether they go out late, photos they put on social media". Vital City, September 12, 2025.
- As mayor: "our approach to public safety is working." April 2, 2026, on the first quarter: 54 murders, the fewest of any first quarter on record.

## What the studies show, and what they don't

| Study | Result | What it doesn't say |
|---|---|---|
| Boston, 231 nonfatal shootings, 2010 to 2014 | The odds of clearing a shooting over gangs or drugs were 77.2% lower. | It doesn't mean 77% fewer solved. Killings aren't in it. |
| Chicago Inmate Survey, 2021 | "Very few cooperated with police investigations of these shootings, although at least half of them could have provided useful information." | Nothing on New York. |
| New York, 73 public housing developments, 2011 to 2019 | Shootings in and around them fell by about a third in the first year after a gang raid (four models, 30% to 36%). | It counts coordinated arrests, not the database. |

## Los Angeles

| Years | Los Angeles, cleared per 100 | Rest of California |
|---|---:|---:|
| 2017 to 2019 | 75.5 | 61.6 |
| 2021 to 2024 | 71.3 | 56.8 |

These are California's own numbers. The police of Los Angeles stopped using the State's gang database in June 2020. After that the city's rate fell about as much as that of the rest of the State. In 2024 alone it was 65.4 against 64.0.

## How to check
```
python3 build/count.py --check
python3 build/count.py --papers FOLDER --check
sha256sum -c MANIFEST.sha256
```
The first line tests the tables and the numbers on this page against each other. The second also finds the quotations and numbers in the saved sources (needs pdftotext). The cards: `python3 build/bigcard.py build/card.json CARD.png` (needs Pillow).

Addresses: `sources.tsv`.
