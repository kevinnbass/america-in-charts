# Middle wait for a new knee: Canada 146 days, Denmark 42

These are the numbers for 2025. The median is the middle wait. Both countries cover everybody. In 2024 Canada spent $7,372 a person on health care and Denmark $7,401, in U.S. dollars adjusted for prices.

Canada's median knee wait was 99 days in 2008, Canada's first year in this OECD series, and it peaked at 198 days in 2022. It has come down since, but 2025 is still longer than every year from 2008 to 2019.

![The middle wait for a knee replacement, 2005 to 2025: Canada 99 days in 2008, 198 in 2022, 146 in 2025; Denmark 91 in 2022 and 42 in 2025](CARD.png)

| Year | Canada, days | Denmark, days |
|---|---:|---:|
| 2008 | 99 | 63 |
| 2010 | 99 | 46 |
| 2018 | 122 | 44 |
| 2020 | 197 | 71 |
| 2022 | 198 | 91 |
| 2024 | 151 | 55 |
| 2025 | 146 | 42 |

Denmark counts in a new way from 2020, so its years up to 2018 and its years from 2020 are two series. Every year: `tables/1_knee_canada_denmark_2005_2025.tsv`.

## The other numbers

| | Canada | Denmark |
|---|---:|---:|
| Knee patients who waited more than three months, 2025 | 63% | 19% |
| Middle wait for a new hip, 2025 | 120 days | 34 days |
| Hip patients who waited more than three months, 2025 | 58% | 9% |
| People covered by the public system, 2024 | 100% | 100% |
| Health spending a person, 2024, U.S. dollars adjusted for prices | $7,372 | $7,401 |
| Health spending as a share of the economy, 2024 | 11.5% | 9.6% |
| Knee replacements per 100,000 people, 2024 | 231 | 264 |
| Life expectancy at birth, 2024 | 82.2 years | 82.0 years |

Two clocks and two limits:
- Canada's clock starts when patient and doctor agree on surgery and the patient is ready. Denmark's starts at the referral, which is earlier.
- Denmark's 30-day rule starts after assessment or on direct referral for treatment. If the region can't start treatment in time, patients can choose a contracted private hospital at public expense. In 2005 Canada's provinces and territories agreed on a recommended maximum wait of 26 weeks (182 days) for hips and knees. That is a benchmark, not a guarantee.

## What speaks against a big reading
- **Covering everybody is no promise of a short wait.** Australia covers everybody, and for 2024 the OECD reports a middle wait for a knee of 255 days there. Canada stood in the middle of the 17 countries with a number for 2024: seven were shorter, nine longer. All of them: `tables/2_knee_every_country_2024_2025.tsv`.
- **Canada is getting better since 2022:** 198 days, then 161, 151 and 146.
- **The United States isn't in the table of waits.** Not everybody there is covered: 26.7 million people had no health insurance for all of 2025. Life expectancy in 2024 was 82.2 years in Canada and 79.0 in the United States.
- **These numbers don't say why Denmark is faster.** In a Danish study, about 1% of publicly funded knee replacements went private under the wait guarantee from 2013 to 2015. Denmark also does more knee replacements per person.
- **One operation.** Hips show the same picture. For cataracts Canada's middle wait was 66 days in 2025; Denmark's last number is 36 days, in 2018.

More: [LIMITS.md](LIMITS.md).

## Sources
- Waits: OECD, Waiting times, read December 30, 2026: https://sdmx.oecd.org/public/rest/data/OECD.ELS.HD,DSD_HEALTH_PROC@DF_WAITING,/all?dimensionAtObservation=AllDimensions&format=csvfilewithlabels
- How each country counts: OECD, Definitions, Sources and Methods 2025: https://stats.oecd.org/wbos/fileview2.aspx?IDFile=cae608c4-fa81-4f56-8d7f-a0d4d609de80
- Coverage, spending, operations, life expectancy: OECD, addresses in `sources.tsv`
- Wait for a specialist: Statistics Canada, July 29, 2025: https://www150.statcan.gc.ca/n1/daily-quotidien/250729/dq250729a-eng.htm
- Private hospitals under the Danish wait guarantee, 2013 to 2015: Simonsen and others, Health Economics, 2020: https://eprints.whiterose.ac.uk/id/document/1997830
- Denmark's 30-day rule: borger.dk, the citizen portal: https://www.borger.dk/sundhed-og-sygdom/dine-rettigheder-som-patient/frit-og-udvidet-frit-valg-af-sygehus and Danish guidance 10109, sections 4.3 to 4.7: https://www.retsinformation.dk/api/pdf/241318
- Canada's benchmark: Bernier, MacLellan and Clow, Waiting for Care in Canada, March 2010, page 4: https://cdn.dal.ca/content/dam/dalhousie/pdf/diff/ace-women-health/live/ACEWH_waiting_for_care_full_report.pdf
- Uninsured in the United States: Census Bureau, P60-291, September 2026: https://www2.census.gov/library/publications/2026/demo/p60-291.pdf

All addresses with days and checksums: `sources.tsv`.

## How to check
```
python3 build/count.py --check
sha256sum -c MANIFEST.sha256
```
The first command makes the tables again from the saved rows, tests the main numbers (for the waits of 2025 also a second way, by the share who waited more than three months), looks for the main passages in `sources/quoted_passages.txt`, compares the first three passages and the year table of this page with the count, and looks for the title and four waits in `ALT.txt`. It doesn't read the other numbers on this page, nor `LIMITS.md` or the picture. `python3 build/count.py --papers FOLDER` cuts the rows again from the official files, saved under the names in `sources.tsv`. `python3 build/draw.py` draws the card (needs Pillow).

By hand: open the first address above and look for Canada or Denmark, knee replacement, median, from specialist assessment to treatment.
