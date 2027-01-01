# An American party wants police and army replaced by "the armed people"

**The program of the Party for Socialism and Liberation says: "The standing army and police must be disbanded and replaced by the armed people, organized in workers’ defense councils." It also says: "Capitalism cannot be voted out of power—it will take a revolution." The party runs candidates for President: 6,818 votes in 2008, 85,685 in 2020 and at least 148,175 in 2024.**

![Two sentences of the program with the key words in yellow, and five bars with the votes for the party's candidates for President from 2008 to 2024](CARD.png)

## The votes

| Year | Votes for the party's candidates for President | Paper |
|---|---|---|
| 2008 | 6,818 | Federal Election Commission, Federal Elections 2008, p. 5 |
| 2012 | 9,399 (two candidates: 7,791 and 1,608) | Federal Elections 2012, p. 5 |
| 2016 | 74,401 | Federal Elections 2016, p. 5 |
| 2020 | 85,685 | Federal Elections 2020, p. 5 |
| 2024 | at least 148,175 (21 states) | Clerk of the House: 43,402 in 14 states; state certificates: 104,773 in seven states |

State by state: `sources/votes_2024_by_state.tsv`.

## The program, with the sentences around

On police and army, section "Socialism and communism":

> The foundation of any state power is repressive force—the military, police, prisons, courts and so on. **The standing army and police must be disbanded and replaced by the armed people, organized in workers’ defense councils.** A critical task of the new socialist order will be defending itself from the displaced capitalist class that would like to return to the days of exploitation.

On voting, section "The right of revolution":

> The only force capable of putting an end to this criminal system is the organized working class. **Capitalism cannot be voted out of power—it will take a revolution.** The capitalist class will stop at nothing to prevent or overturn reforms by repressing, misdirecting or quelling any form of popular rebellion.

On other ways, the page "About the PSL":

> The idea that the capitalists’ grip on society and their increasingly repressive state can be abolished through any means other than a revolutionary overturn is an illusion.

On the government, Part 2: "The present capitalist government [...] will be abolished." On the Constitution: "A national assembly will craft a new Constitution". On the goal: fully developed socialism "will open the way to communism and the end of class society".

![Two passages of the program. Free speech will only be abridged to eliminate racism, xenophobia and bigotry, or to prevent the re-establishment of the capitalist system. Banks, industry, agribusiness and mines are taken without compensation to the capitalist owners.](CARD_2.png)

Every passage word for word, with its section: `sources/passages.tsv`.

## What it means in plain words
The party describes a change of the whole state, not of a law: a revolution, then the end of the present government, a new Constitution, and armed workers in the place of police and army. The program was adopted in February 2010 and amended in 2013, 2016, 2019, 2022 and 2025.

## The law beside it
The Communist Control Act of 1954 names the Communist Party of the United States and its successors. Its section on members (50 U.S.C. 843) also reaches "any other organization" that has among its purposes the overthrow of the government "by the use of force or violence". Those are the law's words. The program speaks of revolution and doesn't use the words "force or violence" for it. On December 31, 2026 the President told the attorney general to prioritize the enforcement of the act against persons and organizations involved with Cuba's government. The memorandum names no American party.

## What the other side says
- The program describes a state after a revolution. It names no plan and no date.
- "Socialism can only be achieved by a mass movement of millions of people organized to fight for what is rightfully theirs."
- It promises elected officials who can be recalled at any time, and representation "through democratically organized workplace, neighborhood and school committees".
- It calls for reforms, too: they "must be fought for, and can be won".
- A home counts as personal property in the program, not as private property to be taken.
- Publishing a political program is speech, and the First Amendment protects it.

## What speaks against a big reading
- The party is small. Its 85,685 votes of 2020 were 0.05 percent of all votes for President.
- Votes for its candidates aren't votes for every sentence of its program.
- In 2016 and 2020 most of the votes came from California, where its candidate stood on the line of the Peace and Freedom Party: 66,101 of 74,401 and 51,038 of 85,685. In 2024 it was 72,539 of at least 148,175.
- More in `LIMITS.md`.

## Sources
- Program of the Party for Socialism and Liberation: https://pslweb.org/program/
- About the PSL: https://pslweb.org/about/
- Federal Election Commission, Federal Elections 2008, 2012, 2016, 2020: https://www.fec.gov/resources/cms-content/documents/federalelections2020.pdf (the other years under the same address with their year)
- Clerk of the House, Statistics of the Presidential and Congressional Election of November 5, 2024: https://clerk.house.gov/member_info/electionInfo/2024/statistics2024.pdf
- National Archives, 2024 Electoral College Results, certificates of ascertainment: https://www.archives.gov/electoral-college/2024
- The memorandum: https://www.whitehouse.gov/presidential-actions/2026/12/investigation-and-enforcement-of-the-communist-control-act-against-persons-and-organizations-involved-with-the-communist-cuban-regime/
- The law: https://www.law.cornell.edu/uscode/text/50/843

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` adds up the votes again and stops on any changed digit. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open the program and search for "armed people".
