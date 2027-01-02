# Hoover was ordered to drop the FBI's list in 1943. In 1954 it had 26,174 names

**In July 1943 the Attorney General ordered the FBI to drop its list of citizens to lock up in an emergency. FBI Director J. Edgar Hoover kept it and "changed its name" to Security Index. By the end of 1954 it had 26,174 names. The report describes no arrest from it.**

![The Attorney General's order of 1943, the sentence on the new name, and the number 26,174](CARD.png)

The source is the Senate's own investigation: the Church Committee's Final Report, Book III, April 23, 1976. It works from the memos of the FBI and the Justice Department. Page numbers below are the printed ones.

| When | What | Page |
|---|---|---|
| 1940-1941 | The FBI and the Justice Department set up the Custodial Detention Program, for the case of war | 417 |
| July 16, 1943 | Attorney General Francis Biddle orders an end to the list: "no statutory authorization", "inherently unreliable" | 420, 421 |
| August 14, 1943 | Hoover writes to his field offices. The Security Index is "strictly confidential" | 421 |
| March 1946 | Hoover tells a new Attorney General that the index exists, "although he did not say that it had existed since Attorney General Biddle's 1943 directive" | 436 |
| 1950 | Congress passes the Emergency Detention Act, with hearings and appeals. By an FBI memo, Attorney General J. Howard McGrath tells Hoover to disregard it | 442 |
| November 1952 | Attorney General James McGranery writes that he agrees with the FBI's standards | 445 |
| April 1953 | Attorney General Herbert Brownell repeats the instruction to arrest everybody on the index if the program is set off before the cases are reviewed | 445 |
| End of 1954 | **26,174 names**, 11,033 of them marked for "priority apprehension" | 446 |

## How large the list was

![The size of the Security Index from 1946 to 1963, highest at the end of 1954](CARD_2.png)

| When | Names | Page |
|---|---|---|
| early 1946 | 10,763 (Communists and Puerto Rican nationalists only) | 422 |
| July 1950 | 11,930 | 441 |
| early 1951 | 13,901 | 441 |
| May 1951 | 15,390 | 443 |
| November 1952 | 19,577 | 445 |
| end of 1954 | **26,174** | 446 |
| mid-1958 | 12,870 | 446 |
| mid-1959 | 11,982 | 447 |
| 1962 | 11,165 | 468 |
| late 1963 | 10,519 | 468 |

These are the exact counts. In July 1961 the White House was given a round number, "Approximately 12,000" (p. 465), which fits the line.

## Who was on it

The only full breakdown in these pages is of July 1950 (p. 441). Of 11,930 people, 11,491 were listed under the Communist Party, USA, which is 96.3 percent. 9,258 were "native born citizens", which is 77.6 percent. Another 2,281 were naturalized citizens, 296 were aliens, and the nationality of 95 was unknown.

A person could be on it for "membership, affiliation or activity indicating sympathy" with the Communist Party or similar groups, together with one more sign, such as a job in an industry "vital to the national defense, health and welfare" (p. 440).

## What it means in plain words

The Attorney General was Hoover's boss. He wrote that the Justice Department's job was "investigating the activities of persons who may have violated the law", and that sorting people by how dangerous they might be was no part of it. The sorting went on under another name.

The list was made for one emergency, the Second World War. It was kept, and grew, for the next one.

## What the other side says

- **Hoover read the order narrowly.** He took it as "applying only to the list maintained by the Justice Department's special unit" (note 172). The order itself was addressed to him and to an Assistant Attorney General (note 171). The report's verdict is that he "did not comply" (p. 417).
- **Soviet spying was real.** The report calls foreign espionage "a tangible and obvious danger" (p. 376).
- **The Justice Department backed the list later.** From 1946 it knew of the index, from 1948 it got the names, and in the 1950s Attorneys General approved it (pp. 436, 439, 442-445).
- **Hoover asked for a law.** In 1946 and after he urged the Justice Department to go to Congress for "statutory backing for detention" (pp. 436, 438, 439).

## What speaks against a big reading

- **No arrest from the list is described.** The wartime plans against citizens "were never carried out" (p. 417). For the years after, the report describes plans and priorities.
- **The list of 1954 is not the list of 1943.** Names came and went, and the rules were widened in the Korean War (p. 441).
- **It shrank again.** In 1955 the FBI narrowed its rules, and by mid-1958 the index was at 12,870. The cards of those taken off were kept in the field offices (p. 446).
- **This is not the internment of Japanese Americans.** The FBI opposed that (p. 417).

More in `LIMITS.md`.

## What came after

In 1971 Congress repealed the Emergency Detention Act. The Attorney General wrote that an FBI "administrative index" was "not prohibited" by the repeal. The FBI then "reconstituted the Security Index as an Administrative Index (ADEX) with revised standards" (p. 545).

## Sources

- U.S. Senate, Select Committee to Study Governmental Operations with Respect to Intelligence Activities, Final Report, Book III, "Supplementary Detailed Staff Reports on Intelligence Activities and the Rights of Americans", Report No. 94-755, April 23, 1976: https://www.intelligence.senate.gov/sites/default/files/94755_III.pdf

## How to check

Printed page N is page N + 8 of the file. `sources/` has pictures of ten of the pages, `sources/numbers.tsv` and `sources/passages.tsv` say what stands where. `python3 build/count.py --check` adds the sums again and stops on a changed digit. `python3 build/draw.py` draws the cards (needs Pillow). By hand: 11,491 + 308 + 45 + 77 + 2 + 1 + 6 = 11,930.
