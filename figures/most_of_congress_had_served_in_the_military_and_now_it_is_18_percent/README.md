# Most of Congress had served in the military. By 2025: 18%.

In 1973, 74% of the House and 79% of the Senate had served in the military. In 2025 it was 18% of each.

The House fell below half in 1989, the Senate in 1999. The lowest shares since 1945: the House in 2021, the Senate in 2021 and 2023.

![Share who had served in the military: 74% of the House and 79% of the Senate in 1973, 18% and 18% in 2025; 20% of adults in 1970, 6% in 2025](CARD.png)

| Congress that began in | House | Senate |
|---|---:|---:|
| 1945 | 46.4% | 43.7% |
| 1973 | 73.7% | 79.0% |
| 1989 | 49.4% | 71.0% |
| 1999 | 31.6% | 45.0% |
| 2013 | 19.6% | 18.1% |
| 2021 | 17.0% | 16.0% |
| 2025 | 18.2% | 18.0% |

Every Congress: `tables/1_congress_1945_2025.tsv`. A second series, kept by other hands from 1953 on, has the House just under half two years earlier, 49.9% in 1987, and the Senate in the same year: `tables/2_second_series_1953_2023.tsv`.

## The country changed, too

| Year | Veterans among adults |
|---|---:|
| 1950 | 18.2% |
| 1970 | 20.5% |
| 1980 | 17.5% |
| 1990 | 14.9% |
| 2000 | 12.7% |
| 2010 | 9.3% |
| 2025 | 5.9% |

In 2025 the share in Congress was about three times the share among civilian adults. From 1980 on the table counts civilian adults. All years: `tables/3_adults_1950_2025.tsv`.

## Does it change a vote?

- **Iraq.** In October 2002, Congress authorized force against Iraq. In December 2002, 168 of 531 members had served, fewer than one in three. "Only one member" had a child in the enlisted ranks, wrote Representative Charles Rangel, a combat veteran of Korea who voted against the resolution. A few more had children who were officers.
- **Vietnam.** When the 88th Congress opened in 1963, 69% had served. In August 1964, it passed the Tonkin Gulf Resolution with two votes against.
- **1816 to 1992.** The higher the share of veterans in the administration and Congress, the less likely the United States was to start a military dispute with another country (Gelpi and Feaver, 2002). Once a dispute began, the higher the share of veterans in office, the more force the United States used.
- **Their own sons.** Members with a son at or nearing draft age backed the draft less often than members with only daughters in that age range, by 7 to 11 points. On votes unrelated to the draft, the researchers found no such difference. Members were 12.7 percentage points more likely to back the draft when their youngest son was a year above the proposed age limit than when he was a year below it (McGuirk, Hilger and Miller, 2023; votes from 1917 to 1974).

## Sources
- House and Senate, 1945 to 2013: Congressional Research Service, R42365, table 19: https://www.everycrsreport.com/reports/R42365.html
- House and Senate, 2015 to 2025: the Service's profile of each Congress; the newest: https://www.everycrsreport.com/reports/R48535.html
- The Congress of 2002: https://www.everycrsreport.com/reports/RS20760.html
- The votes on Iraq: https://clerk.house.gov/Votes/2002455 and https://www.senate.gov/legislative/LIS/roll_call_votes/vote1072/vote_107_2_00237.htm
- Second series: Brookings Institution, Vital Statistics on Congress, tables 1-8 and 1-11: https://www.brookings.edu/wp-content/uploads/2024/10/1-8-Full.pdf
- Veterans to 1970: Census Bureau, Historical Statistics of the United States, series Y 943-956, page 1144: https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chY.pdf
- Veterans 1980 to 2000: Census Bureau, C2KBR-22: https://www2.census.gov/library/publications/decennial/2000/briefs/c2kbr-22.pdf
- Veterans 2025: Census Bureau, American Community Survey, table B21001: https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b21001.dat
- Charles Rangel, "Bring Back the Draft", New York Times, December 31, 2002, reprinted: https://blackcommentator.com/23/23_briefs_pr.html
- Tonkin Gulf Resolution, National Archives: https://www.archives.gov/milestone-documents/tonkin-gulf-resolution
- Gelpi and Feaver, American Political Science Review, 2002: https://ideas.repec.org/a/cup/apsrev/v96y2002i04p779-793_00.html
- McGuirk, Hilger and Miller, Journal of Political Economy, 2023: https://doi.org/10.1086/724316

All addresses with days and checksums: `sources.tsv`.

## How to check
```
python3 build/count.py --check
python3 build/count.py --check --papers FOLDER
sha256sum -c MANIFEST.sha256
```

The first line tests the main results in the tables: the shares of 1973 and 2025, the years below half, the lowest years, the gap between the two series, the counts of 1964 and 2002 and the adults of 1970 and 2025. It also compares selected numbers in `README.md` and `ALT.txt` with the tables: the opening, the two small tables, the line under the card, and the numbers for 2002, 1964 and the members' sons. It doesn't test `LIMITS.md`, the card or every row of the tables. The second line also makes the tables again from the source files, saved into FOLDER under the names in `sources.tsv` (needs pdftotext), and compares every row. The veterans and adults of 1950 to 1970 were read from printed pages and stand in `build/count.py`. The third line shows whether any file has changed. `python3 build/draw.py` draws the card (needs Pillow).

By hand: open R42365, table 19, and read the rows of the 93rd, 101st and 106th Congress.

## What speaks against a big reading
- The country fell almost as far as Congress: from one adult in five to 6%.
- A Congress full of veterans voted almost without dissent for Vietnam.
- Service here is any service, also in peacetime, in the Reserves or in the National Guard. It doesn't mean combat.
- The study of members' sons is about votes on the draft. On votes unrelated to the draft, the researchers found no such difference.
- 1945 was lower than 1973, too: 46% of the House and 44% of the Senate. The peak belongs to the generation of World War II and Korea.

More: [LIMITS.md](LIMITS.md).
