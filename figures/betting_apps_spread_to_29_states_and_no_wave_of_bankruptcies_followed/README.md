# Betting apps spread to 29 States and no wave of bankruptcies followed

Personal bankruptcy filings per person are down 28% since 2018 in the 29 States that let in sports betting apps. In the 19 States without the apps they are down 19%.

From the low of June 2022 they climbed 54% with the apps and 66% without. Without Texas and California the two groups moved alike: down 28% and 27% since 2018.

![Personal bankruptcy filings per 100,000 people, 2008 to September 2026, in States with and without betting apps](CARD.png)

| States | Filings, year to June 2018 | Per 100,000 people | Filings, year to Sept. 2026 | Per 100,000 people | Change per person |
|---|---:|---:|---:|---:|---:|
| 29 with betting apps | 455,611 | 242 | 343,115 | 174 | -28% |
| 19 without | 262,326 | 205 | 223,448 | 166 | -19% |

Twelve months to June 2018, the last quarter before the first State started, against twelve months to September 2026.

Counted from each State's own start and against the States without apps, filings were 3.8% lower in the years after (95% range -11% to +4%). That range includes zero and leaves out a rise of 25%.

## What the studies say
Eight pieces of work compare States before and after they let the apps in, or States with and without them.

Two results are read from J.P. Morgan's review of December 9, 2026, and each number has its own authors:
- **Bankruptcy, from 4 in 10,000 people a quarter to 5:** Brett Hollenbeck, Poet Larsen and Davide Proserpio, "The Financial Consequences of Legalized Sports Gambling", Management Science, 2026.
- **Low savers' net investment, from $153 a quarter to $7:** Scott Baker, Justin Balthrop, Mark Johnson, Jason Kotter and Kevin Pisciotta, "Gambling away stability", Journal of Financial Economics, 2026. The "study's median for savings" is theirs, too.

The bankruptcy marks and the late payments by age are from a third study: Jacob Goss and Daniel Mangrum, New York Fed.

| Study | What it uses | Bankruptcies | Other money trouble |
|---|---|---|---|
| Hollenbeck, Larsen and Proserpio, Management Science, 2026 | a 2% sample of the credit files of the country | where people could already bet in person, the authors estimate that adding apps raised the quarterly chance of filing for bankruptcy by 25%, from 4 in 10,000 to 5; larger in the matched sample; no longer statistically significant without the six States that also have online casinos, or in border counties | credit card and auto loans paid late more often |
| The same authors' drafts | the same | up 25% to 30% after three to four years (draft of 2024), about 10% on average (draft of 2025) | credit scores 0.3% lower where any sports betting is legal (2024) |
| Goss and Mangrum, New York Fed Staff Report 1184, revised October 2026 | credit files, a 5% sample of the country | no clear rise in bankruptcy marks in any age group | people 90 days late on a debt: up 0.36 points from 10.34%; under 40, up 0.74 points from 13.91% |
| Baker, Balthrop, Johnson, Kotter and Pisciotta, Journal of Financial Economics, 2026 | bank and card records of households | | estimated quarterly net investment fell from $153 to $7 for low savers and from $393 to $313 across the sample; low savers' credit card debt up $182, from $4,895 to $5,077 |
| Caliskan, University of Delaware, conference paper, May 2026 | two federal household surveys; all online gambling, not sports betting alone | | credit card debt up 11.6%; "No effects are found for income or savings" |
| Progressive Policy Institute, September 2025 | court filings, 2019 against 2024 | down 40% in the States that began by 2021, down 34% in the country | credit scores about the same |
| Regression Desk, July 2026, a run done by machine | court filings, 2013 to 2025 | 5.7% lower with the apps (range -14.3% to +3.0%) | |
| This page | court filings, 2008 to September 2026 | 3.8% lower with the apps (range -11% to +4%) | |

The 25% and the household investments are read from J.P. Morgan's review, pages 6 and 7. Its values after the start are "the pre-legalization value plus each study's estimated effect": $153 less $146 is $7.

## The betting took off
The Census Bureau's count of sports betting taxes starts with July to September 2021: $188 million, racing pools included. For the same months of 2026 it was $893 million. The highest quarter was October to December 2025, $1,172 million. Every quarter: `tables/6_betting_tax_2021_2026.tsv`.

## Sources
- Bankruptcy cases to September 2025: Federal Judicial Center, Integrated Database, bankruptcy files: https://www.fjc.gov/research/idb
- Bankruptcy cases from October 2025: U.S. Courts, table F-2, three-month tables: https://www.uscourts.gov/data-news/data-tables/2026/09/30/bankruptcy-filings/f-2
- People: Census Bureau, State population estimates, 2010 to 2020 and 2020 to 2026: https://www2.census.gov/programs-surveys/popest/datasets/2020-2026/state/totals/NST-EST2026-ALLDATA.csv
- Start of the apps: Goss and Mangrum, table A1: https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr1184.pdf
- Betting tax: Census Bureau, Quarterly Summary of State and Local Tax Revenue, table 3: https://www2.census.gov/programs-surveys/qtax/tables/2026/q3t3.xlsx
- J.P. Morgan, "The Wages of Sin", December 9, 2026: https://am.jpmorgan.com/content/dam/jpm-am-aem/global/en/insights/eye-on-the-market/the-wages-of-sin-amv.pdf
- Hollenbeck, Larsen and Proserpio, draft of 2025: https://www.anderson.ucla.edu/sites/default/files/document/2025-05/Hollenbeck_The_Financial_Consequences_of_Legalized_Sports_Gambling.pdf
- Baker and others, 2026: https://ideas.repec.org/a/eee/jfinec/v183y2026ics0304405x26001017.html
- University of Delaware paper: https://oasis.library.unlv.edu/gaming_institute/2026/May28/7
- Progressive Policy Institute: https://www.progressivepolicy.org/wp-content/uploads/2025/09/PPI-Legalized-Sports-Betting.pdf
- Regression Desk: https://regression.thestochasticparrot.com/runs/024-sports-betting/

All addresses with days and checksums: `sources.tsv`.

## How to check
```
python3 build/count.py --check
sha256sum -c MANIFEST.sha256
```

The check makes the six tables again from the saved files. It compares with the count: this page down to the line with the 95% range, the whole of ALT.txt, the betting tax, the total by hand below, the lines on the later States and on Texas and California, and the counted lines of LIMITS.md. It sets the federal case files against the courts' own printed tables, and looks up the start months and the main study results in the saved excerpts. The rest of the study table and the prose stand outside the check. `python3 build/count.py --papers FOLDER` compares the full saved sources with their checksums. `python3 build/draw.py` draws the card (needs Pillow).

By hand, add the 29 States' nonbusiness cases in column L of the four three-month F-2 tables ending December 2025 and March, June and September 2026. They total 343,115.

## What speaks against a big reading
- No wave isn't no harm. The New York Fed study and the household study both found money trouble that comes before a bankruptcy.
- The best-known study says the opposite: bankruptcies up 25%, in a journal with referees.
- Filings can fall and still be higher than they would have been. The 25% is about new filings; the New York Fed counts bankruptcy marks on credit reports, new and old.
- A small rise fits the record. The range for all years after the start ends at +4%.
- The 13 States that began in 2022 or later did worse than the early ones. Five of them have a full fourth year. Their change relative to the comparison group was +9.1% (range -5% to +28%).
- Texas makes much of the gap between 28% and 19%. Without Texas and California it is 28% and 27%, and from the low of June 2022 the States with the apps rose 54%, the others 52%.
- People in the 19 other States can drive across a border or bet in other ways.

More: [LIMITS.md](LIMITS.md).
