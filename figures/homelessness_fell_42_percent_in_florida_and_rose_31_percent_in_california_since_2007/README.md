# Since 2007 homelessness fell 42% in Florida and rose 31% in California

In January 2007 the government counted 48,069 homeless people in Florida and 138,986 in California. In January 2025 it counted 27,888 in Florida, 42% fewer, and 181,934 in California, 31% more. The median rent doubled in both states between 2007 and 2025.

![Change since 2007 in the number of homeless people counted each January. Florida first rises to plus 20% in 2010, then falls to minus 42% in 2025, from 48,069 to 27,888 people. California falls to minus 18% in 2014, then rises to plus 31% in 2025, from 138,986 to 181,934 people. A band from July 2018 to June 2023 marks the nearly $24 billion that California set aside for homelessness and housing.](CARD.png)

## The numbers

- [california_and_florida_2007_2025.tsv](proof/california_and_florida_2007_2025.tsv): the two lines of the card: homeless people counted each January in California, Florida and the whole country, and the change since 2007
- [change_to_2025_from_every_year.tsv](proof/change_to_2025_from_every_year.tsv): the change up to 2025 in both states from every start year. From January 2019 it is plus 20.3% in California and minus 1.6% in Florida
- [every_state_2007_and_2025.tsv](proof/every_state_2007_and_2025.tsv): the counts of 2007 and 2025 and the change in every state and Washington, D.C.
- [money_and_rent.tsv](proof/money_and_rent.tsv): rents, federal grants and state grants in both states, in all and per homeless person
- [numbers_of_the_post.tsv](proof/numbers_of_the_post.tsv): every line of the long text that has a number, with the exact figure and its source

## What this page does not show

- The nearly $24 billion was set aside for homelessness and housing together, and not all of it had to be spent by 2023: cities and counties had until June 2026 to spend rounds 2 and 3 of California's main homeless grant, and until June 2027 for round 4. The numbers don't show that the money caused the rise.
- California's count has turned. It fell 2.8% from 2024 to 2025, and the state's early figures put the number of people without shelter 12.8% lower in 2026 than in 2024 and slightly below January 2019, the month in which Gavin Newsom took office as governor. Those figures leave out people in shelters.
- The last years look different. From 2022 to 2025 the count rose 7.4% in Florida and 6.1% in California. From 2020 to 2025 it rose 1.5% in Florida and 12.6% in California. From every start year between 2007 and 2019, Florida is down and California is up.
- These are two states out of 50. From 2007 to 2025 the count rose in 27 of the 50 states and Washington, D.C., and fell in 24. Vermont, South Dakota and New York rose more than California, and Michigan fell more than Florida.
- No source here says why Florida's count fell. Its year-round shelter beds, without those for victims of domestic violence, fell 20% from 2014 to 2024.
- It is a count on one night in January, and it misses people. HUD asks for a count of people without shelter only every second year. January 2021 had no full count and is dashed on the card.
- Florida's own report prints 28,498 for January 2025, marked as preliminary, where HUD has 27,888. With 28,498 the fall since 2007 is 41%. The report has 25,519 for January 2026.
- The rent is the median with utilities, not adjusted for inflation. It says nothing about the cheapest rents or the price of a home. In 2025 it was still 16% higher in California than in Florida.
- The two state grants are each state's main homeless grant for the 2026-27 budget year, divided by the people counted in January 2025. They aren't all that a state pays: Florida has a second homeless grant of $5.2 million for staff, and both states pay for housing besides. California's $890 million is one-time money.
- The federal grants for 2024 are divided by the count of January 2025. Divided by the count of January 2024 they are $3,649 per person in California and $3,519 in Florida.
- The same State Auditor found two of the five California programs it reviewed likely cost-effective. For the other three the state hadn't collected enough data to tell.

The same as a file: [LIMITS.md](LIMITS.md)

## Sources

- HUD, 2007-2025 Point-in-Time Estimates by State, one sheet a year: https://www.huduser.gov/portal/sites/default/files/xls/2007-2025-PIT-Counts-by-State.xlsb
- HUD, 2025 Annual Homelessness Assessment Report, part 1, on how the count is made: https://www.huduser.gov/portal/sites/default/files/pdf/2025-AHAR-Part-1.pdf
- HUD, FY 2024 CoC Awards by State: https://www.hud.gov/sites/dfiles/CPD/documents/CoC/CoC-2024-Awards-by-State.pdf
- Florida Council on Homelessness, 2026 Annual Report, residents and state grants: https://www.myflfamilies.com/documents/DCF%20-%20Council%20on%20Homelessness%20Annual%20Report%20-%202026.pdf
- California State Auditor, Homelessness in California, report 2023-102.1, April 9, 2024: https://www.auditor.ca.gov/reports/2023-102-1/
- California Legislative Analyst's Office, The 2026-27 California Spending Plan, September 18, 2026: https://lao.ca.gov/Publications/Report/5199
- California Department of Housing and Community Development, early figures for 2026: https://www.hcd.ca.gov/about-hcd/newsroom/erf-1226
- Florida Senate, House Bill 1365 of 2024: https://www.flsenate.gov/Session/Bill/2024/1365
- Census Bureau, American Community Survey, median gross rent, table B25064, 2007 and 2025: https://www2.census.gov/programs-surveys/acs/summary_file/

The saved files that the programs read lie in `proof/`; the full address, the day and the sha256 of each stand in [sources.tsv](sources.tsv).

## How to check it

```
python3 proof/build.py --check
sha256sum -c MANIFEST.sha256
```

The check counts the numbers of the text, the card and the tables again from the saved files, some a second way, with controls that must fail. `proof/build.py` without `--check` makes tables and card anew (Python 3 with Pillow).
