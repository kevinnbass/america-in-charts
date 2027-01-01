# A FEMA crew skipped 11 Florida homes over Trump signs

**After Hurricane Milton in 2024, one crew of the Federal Emergency Management Agency (FEMA) skipped 11 homes in Florida, and the crew's notes on all 11 named Donald Trump to explain it. One note, of October 22, 2024, reads: "did not visit due to Trump flag." The inspector general of the Department of Homeland Security published this on August 18, 2026, and concluded that it violated FEMA policy and the Hatch Act, which generally bars federal employees from partisan political activity on duty.**

![The passage of page 9 with the note "did not visit due to Trump flag" marked in yellow, and the number 11](CARD.png)

The order to avoid such homes has been public since November 2024. New in the report of August 2026 are the crew's notes, what the form said about the same homes, and how FEMA learned of it.

## What the 11 homes were filed as

The form had five reasons for no contact. A note was optional.

| Reason picked on the form | The 11 homes | All records without contact, Helene and Milton |
|---|---:|---:|
| Not Able to Access Property | 8 | 16,589 |
| Private Property | 2 | 71,463 |
| No Answer/Left Flyer | 1 | 419,782 |
| Gated | 0 | 39,956 |
| Loose Animals | 0 | 7,584 |

![What the form said about the 11 homes: 8 Not Able to Access Property, 2 Private Property, 1 No Answer/Left Flyer](CARD_2.png)

## The days

| Day | What happened | Source |
|---|---|---|
| October 19, 2024 | The first note that a home was skipped over political signage | Inspector general, p. 9 |
| October 22, 2024 | "did not visit due to Trump flag." Nine more such notes followed | Inspector general, p. 9 |
| October 28, 2024 | FEMA's Office of Professional Responsibility learns of it, from a complaint by the Transportation Security Administration on behalf of its workers in the crews | Inspector general, p. 9 |
| November 7, 2024 | FEMA Administrator Deanne Criswell learns of it | House transcript, p. 14 |
| November 9, 2024 | She directs that the crew's leader be fired | House transcript, p. 14 |
| March 2025 | FEMA fires three more people in the leader's supervisory chain | Privacy Office, p. 5, note 3 |
| August 18, 2026 | Date of the inspector general's report | Inspector general, cover |

## Every number

| What | Number | Where |
|---|---:|---|
| homes skipped, by the notes | 11 | Inspector general, pp. 5-6 |
| of them, notes that named Donald Trump | 11 | Inspector general, p. 6 |
| of them, filed as Not Able to Access Property | 8 | Inspector general, p. 5 |
| homes skipped, by the testimony of 2024 | 20 | House transcript, p. 17 |
| homes revisited, by the testimony of 2024 | 20 | House transcript, p. 46 |
| days from the first note to the complaint | 9 | Inspector general, p. 9 |
| all door records, Helene and Milton | 744,288 | Inspector general, p. 4 |
| records without contact | 555,374 | Inspector general, p. 4 |
| records without contact, with a note | 24,136 | Inspector general, p. 5 |
| records without contact, without a note | 531,238 | Inspector general, p. 5 |
| share without a note, percent | 96 | Inspector general, p. 5 |
| records searched by keyword | 53,247 | Inspector general, p. 5 |
| entries counted by the Privacy Office, 2021 to 2024 | 107 | Privacy Office, p. 15 |
| of them, gun signage | 72 | Privacy Office, p. 15 |
| of them, Trump | 15 | Privacy Office, p. 15 |

## What it means

FEMA's crews went door to door after the storm to sign people up for disaster help and to give them information. FEMA's training for 2024 listed what lets a crew pass a house: a No Trespassing, No Soliciting or Private Property sign, purple paint (which means no trespassing), or debris in the way. A crew could also leave when it met a hostile person or felt unsafe. The rules gave no other reason. A Trump flag isn't on the list.

The crew's leader had put the order in writing. By Criswell's testimony, the message told about 11 staff members to "avoid homes advertising Trump."

Nobody had to check the notes for violations, and the daily reports for the days in question said nothing about homes skipped over political signs.

## What the other side says

- **FEMA went back.** Criswell testified that all 20 homes were revisited. FEMA's internal investigation has a branch director saying that a different crew covered the same neighborhoods again.
- **FEMA acted.** It fired the crew's leader, later three more people, referred the case, and gave all of these crews mandatory training.
- **Criswell called it one employee's conduct**: "I do not believe that this employee's actions are indicative of any widespread cultural problems at FEMA."
- **The crew's leader** said that the message was "shorthand for avoiding hostile homes", and that other crew leaders gave the same instruction.
- **FEMA's answer of July 7, 2026**: it no longer runs door-to-door visits of its own and serves people at fixed locations.

## Was it only this crew?

Two offices of the same department looked at different things.

The **inspector general** studied two hurricanes. All 11 homes were one crew's. A possible case from a separate crew came up after the fieldwork and was referred to FEMA.

The **Privacy Office**, in August 2025, studied records of several disasters from 2021 to 2024. It wrote that "in different disasters, states, and timeframes, canvassers' records show that canvassers skipped homes and left no disaster assistance flyers, citing First Amendment-protected activity as the reason for not making contact." It counted 107 entries with political or potentially political information. Most are about gun signs (72), and 15 fall under the keyword Trump. An entry isn't the same as a skipped home.

It was also "unable to find evidence of a broader directive from FEMA leadership to bypass homes based on political affiliation." One of its examples, from Florida in October 2024, reads "Trump sign, no contact per leadership". The entry doesn't say whose leadership.

## What speaks against a big reading

- **It is 11 homes** among 744,288 door records of two hurricanes.
- **11 and 20 aren't reconciled.** The inspector general counts notes, Criswell spoke of homes found by FEMA. Neither paper connects the two numbers. They can't be added.
- **A skipped visit isn't a denied payment.** Criswell testified that people who registered would get what they were eligible for. She didn't know how many of the 20 applied.
- **No order from FEMA's leadership** is shown in any of the three papers.
- **Most records have no note,** so the 11 are neither the full number nor proof of more.

More in `LIMITS.md`.

## Files and how to check

- `tables/`: the four tables. `sources/`: 29 short passages with page numbers, and the numbers of two figures.
- `python3 build/count.py --check` counts again and stops on one changed digit. With `oig=FILE house=FILE privacy=FILE` it also compares each passage with a text that you make from the PDF yourself (`pdftotext`).
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. Department of Homeland Security, Office of Inspector General, "FEMA Disaster Response Crew Violated Law and Policy by Skipping Homes with Political Signage", OIG-26-21, August 18, 2026: https://www.oig.dhs.gov/sites/default/files/assets/2026-08/OIG-26-21-Aug26.pdf
2. U.S. House, Committee on Oversight and Accountability, "Oversight of the Federal Emergency Management Agency", hearing of November 19, 2024, transcript: https://docs.house.gov/meetings/GO/GO00/20241119/117731/HHRG-118-GO00-Transcript-20241119.pdf
3. Department of Homeland Security, Privacy Office, Investigation 2025-01, "Potential Violations of the Privacy Act of 1974 and Other Policy Requirements by the Federal Emergency Management Agency", August 2025: https://www.dhs.gov/sites/default/files/2025-11/25_0801_fema_privacy-investigation-report-2025-01.pdf
