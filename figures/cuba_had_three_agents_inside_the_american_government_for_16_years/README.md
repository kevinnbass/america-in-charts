# Cuba had three agents inside the American government for 16 years

**From December 1984 to September 21, 2001, three secret agents of Cuba worked for the American government at the same time: Victor Manuel Rocha and Kendall Myers at the State Department and Ana Montes at the Justice Department and then at the Pentagon's Defense Intelligence Agency. All three were caught and pleaded guilty. Rocha had become an ambassador. Montes had become "the preeminent Cuba analyst in the DoD".**

![Three bars on one calendar. Rocha was a Cuban agent from 1973 to 2023 and in the government from 1981 to 2002. Myers was a Cuban agent from 1979 to 2009 and in the government from 1983 at the latest to 2007. Montes was both from 1984 to 2001. For 16 years all three were inside at once.](CARD.png)

| Name | Secret agent of Cuba | In the government as an agent |
|---|---|---|
| Victor Manuel Rocha | 1973 to 2023 | 1981 to 2002 |
| Kendall Myers | 1979 to June 4, 2009 | 1983 to Oct. 31, 2007 |
| Ana Montes | December 1984 to September 21, 2001 | December 1984 to September 21, 2001 |

| Name | Offices | How caught | Plea and sentence |
|---|---|---|---|
| Victor Manuel Rocha | State Department; National Security Council 1994 to 1995; the American mission in Havana 1995 to 1997; ambassador to Bolivia 2000 to 2002 | An undercover FBI agent posed as a Cuban intelligence man and met him in 2022 and 2023 | Pleaded guilty April 12, 2024; 15 years |
| Kendall Myers | Instructor, later intelligence analyst at the State Department; senior intelligence analyst from July 2001 | An undercover FBI source posed as a Cuban intelligence officer in April 2009 | Pleaded guilty November 20, 2009; life |
| Ana Montes | Justice Department; Defense Intelligence Agency from September 1985; on Cuba from February 1993 | The FBI was looking for an unknown Cuban agent; in the fall of 2000 her own agency's security agents showed that she fit the profile; arrested at work | Pleaded guilty March 19, 2002; 25 years |

From 1981 to 2007 there was always at least one of the three inside.

## Two awards for one spy
![Two passages from the Pentagon's report. Page 16: she was awarded a medal by the Cuban Intelligence Service in 1989. Page 34: the DCI awarded her the National Intelligence Certificate of Distinction, one of the highest awards that the DCI can bestow.](CARD_2.png)

In 1989 the Cuban Intelligence Service gave Montes a medal. Later the Director of Central Intelligence, who then led all American intelligence agencies, gave her the National Intelligence Certificate of Distinction. It is a certificate, not a medal. The report calls it "one of the highest awards that the DCI can bestow". Page 13 of the report says that she was named for it in 1997. Page 34 says that John Deutch signed it as director, and he was director from May 10, 1995 to December 15, 1996. The report doesn't clear that up.

## February 1996
On February 24, 1996 Cuban fighter jets shot down two planes of Brothers to the Rescue, a Miami group that looked for rafters fleeing Cuba. Four men died. The next morning the Joint Chiefs of Staff formed a task force and asked for Montes. She spent about two weeks at the Pentagon and gave "Cuban subject-matter expertise". In April a coworker reported his concerns about her. In November an agent of the Defense Intelligence Agency questioned her and couldn't substantiate them. She kept her clearance. The FBI arrested her five years later. "the only reason we caught her is because we got lucky", a Defense Department counterintelligence official said.

## The ring in Florida
A federal appeals court wrote in 2006 what the government's evidence at the trial of five Cuban agents in Miami had revealed. Their ring was also directed "to penetrate United States Congressional election activity". The court names no campaign. All five were convicted.

## What it means
None of the three had to break in. Each was hired into the office that mattered after he or she had become Cuba's agent: Rocha by the State Department in 1981, Myers by the State Department again after 1979, Montes by the Defense Intelligence Agency in 1985. Cuba told Myers to look for a job "at the State Department or the CIA". On December 31, 2026 a memorandum of the President spoke of "the attempted and actual infiltration of the United States Government". These three cases are the part that guilty pleas have settled.

## What the other side says
- Montes said that she wasn't a Communist and that she would have refused money. The report found no credible evidence of payments like those that Moscow made to its spies.
- She insisted that Cuba had no role in steering her to the Defense Intelligence Agency. Her own lawyer's statement in the plea talks said that Cuba had picked the agency and helped her to apply.
- Rocha was convicted as an unregistered agent of a foreign government and of conspiracy, not of espionage.
- None of the three was convicted under the Communist Control Act of 1954. Other laws were used.

## What speaks against a big reading
- Three agents are three agents, not the whole government. The papers don't show that any one decision of Washington was made by Cuba.
- All of them were caught, and the last of the three left the government in 2007.
- The papers say nothing about whether the three knew of each other.
- The official's word about luck is one person's. The same report calls the work after she was identified "a model of efficiency and effectiveness".
- More in `LIMITS.md`.

## Sources
- **Montes:** Department of Defense, Office of the Inspector General, Report 05-INTEL-18, June 16, 2005: https://nsarchive.gwu.edu/sites/default/files/documents/4172332/Document-37-Office-of-the-Inspector-General.pdf
- **Myers:** Justice Department, November 20, 2009: https://www.justice.gov/archives/opa/pr/former-state-department-official-and-wife-plead-guilty-30-year-espionage-conspiracy
- **Rocha:** Justice Department, April 12, 2024: https://www.justice.gov/archives/opa/pr/former-us-ambassador-and-national-security-council-official-admits-secretly-acting-agent
- **The ring and the planes:** United States v. Campa, August 9, 2006 and June 4, 2008: https://www.courtlistener.com/opinion/795401/ and https://www.courtlistener.com/opinion/78058/united-states-v-campa/
- **Deutch's term:** Wikipedia, "John M. Deutch": https://en.wikipedia.org/wiki/John_M._Deutch
- **The memorandum:** https://www.whitehouse.gov/presidential-actions/2026/12/investigation-and-enforcement-of-the-communist-control-act-against-persons-and-organizations-involved-with-the-communist-cuban-regime/

Every passage word for word with its place: `sources/passages.tsv`. Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` takes the dates out of the passages again, works out the years and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow).
