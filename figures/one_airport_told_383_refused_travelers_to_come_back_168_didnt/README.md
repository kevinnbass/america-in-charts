# Removal by honor system: 168 of 383 didn't come back

**At one international airport in the United States, Customs released at least 383 travelers it had found inadmissible in fiscal years 2021 to 2023, and told them by word of mouth to return for their removal flights. At least 168 of them, 44 percent, did not return.**

![The passage of the report: at least 383 released from custody, verbally instructed to return, at least 168 did not](CARD.png)

The numbers are those of the inspector general of the Department of Homeland Security, its internal watchdog, in report OIG-24-30 of June 12, 2024. The published version blacks out the airport's name.

| What | Number | Page of the report |
|---|---|---|
| Released from custody and told to return for the removal flight | at least 383 | 3 |
| Did not return | at least 168 (44%) | 3 |
| Of these 168, had no notice to appear in immigration court | 77 (46%) | 5 |
| Notices sent after the inspectors' visit in June 2023, to get down to 77 | at least 32 | 6 |
| Holding one traveler for one night | $2,000 to $3,000 | 4 |
| Overtime budget of Customs at the airport for one day | $1,500 | 4 |
| Beds ICE could use in the local jail | about 80 of 540 | 4 |
| Inadmissible travelers at all U.S. airports, October 1, 2021, to May 31, 2023 | 66,491 | 1 |

Dollars are as printed in the report of 2024.

## What it means
"Inadmissible" means that an officer found that the person may not enter, for example for lack of valid papers or for fraud. Such travelers are sent back on the next flight. At this airport there was not always one the same day. Then Customs could ask Immigration and Customs Enforcement (ICE) for a bed, hold the person at the airport, move the person to another airport, or release the person until the flight.

The report says why the first three often failed:
- **No bed.** Local ICE leaders had instructed their officers "on multiple occasions" to deny requests to hold these travelers overnight. They named too few staff and too few beds. The office's hours were 6 a.m. to 2 p.m., Monday through Friday, with one officer for unscheduled work at night and on weekends.
- **No night shift.** Customs had none at the airport, and a night of guarding one traveler cost more than the day's overtime budget.
- **No other airport.** The airline and the other airport had to agree, and did not always.

## The files
![Stacks of files marked P2D NO SHOW, photographed on June 27, 2023; 77 of the 168 had no notice to appear in immigration court](CARD_2.png)

A notice to appear starts a case in immigration court and hands it to ICE. Of the 168, 77 had none when the report was written. It names two reasons: the no-shows were not tracked well, and the staff who send the notices had been cut from two officers to one. "P2D" on the files means "parole to depart".

## What the other side says
- **The beds had a better use.** ICE kept them for people "who pose public safety or national security threats", the report says.
- **The department agreed with all three recommendations.** It said that Customs had begun to go through the cases from October 1, 2020, to September 30, 2023, and was making sure that no-shows got notices. ICE said that it was working on an agreement with Customs about custody.
- **It checks people first.** The department wrote that Customs searches law enforcement systems, takes biometrics and interviews travelers, so that possible threats are refused entry and referred for detention when necessary.
- **It was dealt with.** On March 11, 2025, two officials of the inspector general's office told a House subcommittee of the three recommendations: they "are all now closed".

## What speaks against a big reading
- It is one airport. The inspectors could not work out the national picture, because airports record such cases differently.
- 383 is small beside the 66,491 inadmissible travelers found at all U.S. airports in 20 months. The two numbers cover different periods, so no share is worked out here.
- A missed flight is not proof that somebody is still in the country. The report does not say where the 168 went.
- The years are 2021 to 2023, under two governments. The report does not split the numbers by year.
- More in `LIMITS.md`.

## Sources
1. Department of Homeland Security, Office of Inspector General, "CBP and ICE Did Not Have an Effective Process for Detaining and Removing Inadmissible Travelers at an International Airport (REDACTED)", OIG-24-30, June 12, 2024: https://www.oig.dhs.gov/sites/default/files/assets/2024-06/OIG-24-30-Jun24-Redacted.pdf
2. House Committee on Homeland Security, hearing of March 11, 2025, Serial No. 119-8, joint prepared statement of two officials of that office: https://www.govinfo.gov/content/pkg/CHRG-119hhrg61192/html/CHRG-119hhrg61192.htm

## How to check
- `sources/passages.tsv` has the 14 passages word for word, with their pages. ■ stands where the report has a black box.
- `python3 build/count.py --check` takes each number out of the passages again and stops on one changed digit. With `report=FILE hearing=FILE` it also looks up each passage in a text of the source that you saved yourself.
- `python3 build/draw.py` draws both cards (needs Pillow).
- `sources.tsv` has the addresses and the checksums of the official files.
