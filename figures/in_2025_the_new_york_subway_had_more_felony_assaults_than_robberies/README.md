# In 2025 the New York subway had more felony assaults than robberies

In 2025 the NYPD counted 593 felony assaults and 401 robberies on its transit beat (transit jurisdiction). In the year ending June 30, 1999 the city had counted 398 felony assaults and 1,757 robberies in its transit system. On the NYPD's transit beat it was 194 and 944 in 2006.

There were more felony assaults than robberies in the subway in 2025 by all three counts:

| Count | Felony assaults | Robberies |
|---|---:|---:|
| NYPD, transit beat (transit jurisdiction) | 593 | 401 |
| NYPD, subway premises alone | 584 | 397 |
| MTA, subway table, numbers sent in by the police | 539 | 380 |

The yearly series is the first of these counts. A few of its cases have a bus or a street as their place, 69 of 18,759 from 2006 to 2025.

Felony assaults passed robberies in 2023, 570 to 540. In every earlier year of the table robberies were ahead.

![Robberies and felony assaults counted each year on the NYPD's transit beat, 1999 to 2025: robberies fall from 1,757 to 401, felony assaults go from 398 to 593](CARD.png)

| Year | Robberies | Felony assaults | Felony assaults without the police/peace officer code | Paid rides for one felony assault |
|---|---:|---:|---:|---:|
| 1999 (July 1998 to June 1999) | 1,757 | 398 | | |
| 2006 | 944 | 194 | 137 | |
| 2009 | 713 | 155 | 92 | |
| 2019 | 551 | 380 | 308 | 4.5 million |
| 2023 | 540 | 570 | 472 | 2.0 million |
| 2024 | 455 | 581 | 402 | 2.1 million |
| 2025 | 401 | 593 | 432 | 2.2 million |

Every year: `tables/1_robberies_and_felony_assaults.tsv`. The three counts: `tables/three_counts_2025.tsv`. Rides are paid subway rides.

## Both sides of the fight have a point

- **The seven major felonies fell from 2006 to 2025.** Together they went from 2,681 to 2,166 on the NYPD's transit beat. Robberies fell by 58%, grand larcenies by 25%.
- **"It got more violent."** Felony assaults tripled in the same years. Third-degree assaults, a misdemeanor, went from 647 to 1,460.
- **How rare it is.** The NYPD recorded one felony assault in its transit jurisdiction per 4.5 million paid subway rides in 2019. In 2025 it recorded one per 2.2 million.
- **2026 so far.** The MTA's subway table lists 613 felony assaults in January to November 2026, more than the 539 it lists for all of 2025. The police file has 499 from January to September, against 449 in the same months of 2025.

## Sources
- 2006 to 2025: New York City Police Department, NYPD Complaint Data Historic, transit jurisdiction, and for 2025 subway premises, too: https://data.cityofnewyork.us/Public-Safety/NYPD-Complaint-Data-Historic/qgea-i56i
- 1999 and 2000: City of New York, Mayor's Management Report, Fiscal 2000, volume II, page 6 of the file: https://www.nyc.gov/assets/operations/downloads/pdf/mmr/0900_vol2.pdf
- 2001: the same report, Fiscal 2001, volume II, page 6 of the file: https://www.nyc.gov/assets/operations/downloads/pdf/mmr/0901_vol2.pdf
- The MTA's subway table since 2019, numbers sent in by the police, and the definitions: MTA Major Felonies: https://data.ny.gov/Transportation/MTA-Major-Felonies/yeek-jhmu
- Rides: MTA Monthly Ridership / Traffic Data: https://data.ny.gov/Transportation/MTA-Monthly-Ridership-Traffic-Data-Beginning-January/xfre-bxip
- Riders who didn't pay: MTA NYCT Subway Fare Evasion: https://data.ny.gov/resource/6kj3-ijvb.csv
- 2026: NYPD Complaint Data Current (Year To Date): https://data.cityofnewyork.us/Public-Safety/NYPD-Complaint-Data-Current-Year-To-Date-/5uac-w243
- The rise before 2020: Aaron Chalfin, Vital City, December 16, 2025: https://www.vitalcitynyc.org/what-the-data-show-about-subway-safety/

All addresses with days and checksums: `sources.tsv`.

## How to check
```
python3 build/count.py --check
sha256sum -c MANIFEST.sha256
```

The first command makes the eight tables again from the saved files and compares them. It tests the numbers on this page from the title down to the picture, the three counts of 2025 among them, the numbers in the table under the picture, and the numbers in ALT.txt. It doesn't read the other sentences. `python3 build/count.py --papers FOLDER` counts robberies and felony assaults of 2006 to 2025 again from the single complaints and reads the two reports again. `python3 build/draw.py` draws the card (needs Pillow).

By hand: open the police file, filter jurisdiction code 1 and offense code 106, and count each complaint number once by year of the report date.

## What speaks against a big reading
- **Who was attacked.** In 2025 161 of the 593 felony assaults were coded as assaults on police or peace officers and 37 as assaults on other public employees. Without the officer code it's 432 felony assaults to 401 robberies. Take out the other code, too, and that leaves 395 felony assaults against 401 robberies.
- **Officers and the year of the turn.** Without the cases coded as attacks on officers robberies were still ahead in 2023 and 2024.
- **2023 was close.** The gap was 30, with a standard error of 33. In 2024 it was 126 and in 2025 192, with a standard error of 32.
- **1999 was worse than 2006.** Felony assaults fell from 398 to 194 and then rose. From 1999 to 2025 the rise is 49%, from 2006 it's threefold.
- **The city, too.** Outside the NYPD transit jurisdiction felony assaults rose by 74% from 2006 to 2025. In that jurisdiction they rose by 206%.
- **Two sources.** 1999 to 2001 come from a printed report, 2006 to 2025 from the police file.

More: [LIMITS.md](LIMITS.md).
