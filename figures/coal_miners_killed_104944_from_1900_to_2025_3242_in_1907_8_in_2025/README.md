# Coal miners killed in America: 104,944 from 1900 to 2025, 3,242 in 1907, 8 in 2025

**From 1900 through 2025, 104,944 miners were killed in American coal mines. That is exactly the number of seats that Ohio State University gave for its football stadium in September 2014. The worst year was 1907 with 3,242 killed, one miner in 210. In 2025 it was 8, one in 7,781. By the end of 1969, when Congress ordered four inspections a year, 101,444 of the 104,944 were dead.**

![Coal miners killed in the United States in every year from 1900 to 2025: 3,242 in 1907, 8 in 2025](CARD.png)

| Years | Killed | A year |
|---|---|---|
| 1900 to 1909 | 21,407 | 2,141 |
| 1910 to 1919 | 25,229 | 2,523 |
| 1920 to 1929 | 22,461 | 2,246 |
| 1930 to 1939 | 13,203 | 1,320 |
| 1940 to 1949 | 11,652 | 1,165 |
| 1950 to 1959 | 4,830 | 483 |
| 1960 to 1969 | 2,662 | 266 |
| 1970 to 1979 | 1,547 | 155 |
| 1980 to 1989 | 944 | 94 |
| 1990 to 1999 | 454 | 45 |
| 2000 to 2009 | 318 | 32 |
| 2010 to 2019 | 183 | 18 |
| 2020 to 2025 | 54 | 9 |
| **1900 to 2025** | **104,944** | **833** |

Every single year, with the number of miners: `tables/1_miners_and_killed_every_year.tsv`.

## The stadium
On September 1, 2014 Ohio State wrote: "Official capacity of Ohio Stadium is now 104,944. That total includes only fans in seats." The stadium was changed later and holds fewer. That the two numbers are the same is chance. It makes the size of the count something one can picture.

## Who they were
The federal table doesn't give men and women apart. The Census does, for the people who worked in coal mines at age 14 or older:

| Census | Workers | Men and boys | Women and girls | Men and boys in 1,000 |
|---|---|---|---|---|
| 1910 | 612,159 | 611,759 | 400 | 999.3 |
| 1920 | 733,449 | 731,991 | 1,458 | 998.0 |
| 1930 | 621,583 | 621,467 | 116 | 999.8 |

69,097 of the 104,944 were killed from 1900 through 1929.

## What Congress did, and when
| Year | Law | What it did | Killed until the next step |
|---|---|---|---|
| 1910 | Act of May 16, 1910 | Created the Bureau of Mines to study accidents. Section 5: nothing in the law gives it "any right or authority in connection with the inspection or supervision of mines" in any State | 59,460 from 1911 through 1940 |
| 1941 | Public Law 49, May 7, 1941 | Gave federal inspectors the right to enter coal mines. They couldn't set safety rules or enforce them | 17,756 from 1941 through 1969 |
| 1969 | Public Law 91-173, December 30, 1969 | Ordered at least four inspections of every whole underground coal mine a year, with penalties up to $10,000 for each violation | 3,500 from 1970 through 2025 |

Between the last two stand the law of 1952, which ordered yearly inspections in certain underground mines and gave limited power to enforce, and one of 1966, which took in the small mines. Republicans had the Senate in 1910, Democrats in 1941 and in 1969. Between 1910 and 1941 its majority changed three times.

## For every 10,000 miners
![Coal miners killed for every 10,000 miners in every year from 1900 to 2025: 1 in 210 in 1907, 1 in 7,781 in 2025](CARD_2.png)

Most of the fall in the count before 1969 came while the number of miners fell, from 862,536 in 1923 to 133,302 in 1969. So the second chart holds the deaths against the miners. In 1970 it was 18.0 killed for every 10,000 miners, in 1980 it was 5.3.

## What the other side says
- **The States had inspectors.** They did. By 1910 every coal State is in the count that the Bureau of Mines made from the State inspectors' reports. 2,000 or more miners were killed in 24 years, all of them from 1905 to 1930.
- **Machines and surface mines made coal safer, not only laws.** The mining agency itself names both: federal and State laws, and "vastly safer and more productive mining machines". The table can't divide the fall between them.

## What speaks against a big reading
- **Most of it is long past.** 96.7 percent of the deaths came before 1970.
- **No cause is shown.** The table counts deaths. It doesn't say who or what was to blame.
- **The miners' sex is known from the Census and not from the table of deaths.**
- **2026 was a little worse than 2025.** The agency's list shows 10 coal deaths for 2026 on January 2, 2027.

More in `LIMITS.md`.

## Sources
- Mine Safety and Health Administration, Coal Fatalities for 1900 Through 2025: https://www.msha.gov/coal-fatalities
- Ohio State University Athletics, September 1, 2014: https://ohiostatebuckeyes.com/news/2014/9/1/no-5-6-ohio-state-welcomes-virginia-tech-saturday-night
- Census Bureau, Comparative Occupation Statistics for the United States, 1870 to 1940, table 4, page 63
- Bureau of Mines, Bulletin 115, Coal-Mine Fatalities in the United States, 1870-1914, table 2, page 11
- The laws of May 16, 1910, May 7, 1941 and December 30, 1969, and House Report 91-563

Addresses, days and checksums: `sources.tsv`. The words of the laws: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` counts everything again from the rows in `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).
