# New Jersey fixed the error in June 2024. 887 of 1,005 ballots came later

**About 6,600 people told New Jersey's Motor Vehicle Commission that they weren't U.S. citizens, and the state registered them to vote. In June 2024 the system was fixed. The registrations stayed on the rolls for two more years. The state's own files list 1,005 ballots from that group in 41 elections, and 887 of them came after the fix.**

![Ballots by election: 118 until June 2024, 887 after the fix, 366 of them in November 2024](CARD.png)

[The card in words](ALT.txt) · [Limits](LIMITS.md)

## The ballots

| Election | Ballots |
|---|---:|
| November 2023 | 52 |
| Primary, June 2024 | 51 |
| Smaller ones until then | 15 |
| **Until the fix** | **118** |
| November 2024 | 366 |
| Primary, June 2025 | 95 |
| November 2025 | 281 |
| Primary, June 2026 | 73 |
| Smaller ones since | 72 |
| **After the fix** | **887** |

Every election: [tables/1_by_election.tsv](tables/1_by_election.tsv). By party registration as of November 2026: 452 Democratic, 391 unaffiliated, 159 Republican, 3 others. The files don't say how anybody voted.

## What happened

| When | What | Where |
|---|---|---|
| June 2023 to June 2024 | People who answer no to the question on citizenship are registered all the same | Governor, July 21, 2026 |
| June 2024 | The elections office notices about 6,600 records without a political party, by the company's account. The motor vehicle office has the system changed: who answers no now counts as declining | Riemer, p. 4 |
| June 2024 to July 2026 | "The State did not remove the existing registrations, notify the affected individuals, or disclose the matter publicly for approximately two years" | Riemer, p. 4 |
| July 21, 2026 | Governor Mikie Sherrill, in office since January, makes it public | Governor |
| December 4, 2026 | The state puts out the ballots, one file for each election | the state's documents page |

## The safeguard that was struck

![Page 12 of the law's print: the sentence that nobody whose document proves that the person isn't a citizen shall be offered registration, in the brackets that mean it was taken out](CARD_2.png)

Senate Bill 1636 changed the rules for registering voters at the motor vehicle office. It said from its first version on that any person who "provides a document that conclusively demonstrates that the person is not a United States citizen shall not be offered the opportunity to register to vote". The Senate Budget and Appropriations Committee took that sentence out on February 3, 2025, eight months after the error was fixed and 17 months before the public heard of it. The committee's own list of its changes names the end of the passage, the joint decision on which documents count, and not the ban itself. The bill became law on January 12, 2026; its new rules start two years later.

What the law has: for a REAL ID nobody's data may be sent on if a document proves that the person isn't a citizen. For an ordinary license the applicant has to choose yes or no, and only an eligible applicant may be registered.

## What it means

They gave the right answer, and the state's system didn't act on it. When officials fixed the system, they left the people it had already signed up where they were. A noncitizen who votes in violation of the law can be deported (8 U.S.C. 1227(a)(6), with an exception for some who believed that they were citizens). The state's own page has the question "Will this mistake affect my ability to become a U.S. citizen?" Its answer gives no yes or no. It says that people "may choose to seek legal services".

## What the other side says

- **The state:** a software error by its vendor, IDEMIA, under the administration before. "There is no evidence at this time that those votes impacted the outcome of an election."
- **The company:** its system recorded every answer correctly and followed a process that the state had approved. All 6,600 had also answered yes to registering. The elections office has to check who may vote.
- **The governor on charging the voters:** "It would be really the utmost in hypocrisy for the state to charge them when it's our fault."
- **Governor Murphy**, in office until January 2026: through a spokesman, that he knew nothing of it.

## What speaks against a big reading

- **These aren't 1,005 votes by noncitizens.** They are ballots of people who had answered no. By press count 533 came from people whose registrations are active now. Some had another registration, some may have become citizens, some may have pressed the wrong key.
- **Fewer than 400 people** voted who had been registered for the first time by the error, says the state. The 1,005 ballots come from about 560 people, by press count.
- **The day of the fix.** Riemer's statement says June 2024 and gives no day. The primary of June 4, 2024 is counted as before it.

More in [LIMITS.md](LIMITS.md).

## Sources

1. Governor of New Jersey, July 21, 2026: https://www.nj.gov/governor/news/2026/20260721a.shtml
2. J. Justin Riemer, written statement, House Judiciary Subcommittee on Oversight, September 15, 2026: https://judiciary.house.gov/sites/evo-subsites/republicans-judiciary.house.gov/files/evo-media-document/riemer-testimony.pdf
3. State of New Jersey, the ballots: https://www.nj.gov/MVCsystemerror2023/documents/index.shtml
4. State of New Jersey, questions and answers: https://www.nj.gov/MVCsystemerror2023/q&a/index.shtml
5. New Jersey 101.5, December 8, 2026: https://www.newsbreak.com/new-jersey-101-5-520855/5055524111992-one-vote-can-decide-an-nj-election-so-where-s-the-state-s-full-accounting
6. Jersey Vindicator, July 26, 2026: https://jerseyvindicator.org/2026/07/26/the-vindicator-explains-how-6600-noncitizens-were-registered-to-vote-in-new-jersey/
7. New Jersey, P.L. 2025, chapter 204, print with the changes: https://pub.njleg.gov/Bills/2024/AL25/204_.PDF ; the committee's statement of February 3, 2025: https://pub.njleg.gov/Bills/2024/S2000/1636_S2.PDF
8. U.S. Code, title 8, section 1227, 2024 edition: https://www.govinfo.gov/content/pkg/USCODE-2024-title8/html/USCODE-2024-title8-chap12-subchapII-partIV-sec1227.htm

## How to check

`python3 build/count.py --check` counts the ballots again from `sources/ballots_as_listed_by_the_state.tsv`, one row for each ballot in the state's 41 files. `python3 build/bigcard.py build/card.json CARD.png` draws the card, `build/card_2.json` the second one (needs Pillow).
