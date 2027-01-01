# Work kills eleven men for every woman in America

In 2024 work killed 4,657 men and 413 women in the United States. Men were 92% of the dead. In 1992, the first year of the count, they were 93%.

![People killed at work each year, 1992 to 2024: men from 5,774 to 4,657, women from 443 to 413](CARD.png)

| | 1992 | 2024 |
|---|---:|---:|
| Men killed at work | 5,774 | 4,657 |
| Women killed at work | 443 | 413 |
| Men's share of the dead | 93% | 92% |
| Men's share of the workers, 20 and older | 55% | 53% |
| Men for each woman | 13.0 | 11.3 |

In no year since 1992 were women 9% of the dead. The highest share was 8.6%, in 2021. Every year: `tables/1_killed_at_work_1992_2024.tsv`.

From 1992 through 2024 work killed more than 166,000 men.

## Every fourth year, 2024 back to 2004

![People killed on the job, men and women: 4,657 and 413 in 2024, 4,377 and 387 in 2020, 4,803 and 387 in 2016, 4,277 and 351 in 2012, 4,827 and 387 in 2008, 5,349 and 415 in 2004](CARD__v2.png)

| | Men | Women | Men for each woman |
|---|---:|---:|---:|
| 2024 | 4,657 | 413 | 11.3 |
| 2020 | 4,377 | 387 | 11.3 |
| 2016 | 4,803 | 387 | 12.4 |
| 2012 | 4,277 | 351 | 12.2 |
| 2008 | 4,827 | 387 | 12.5 |
| 2004 | 5,349 | 415 | 12.9 |

The years are counted back from 2024 in steps of four. In two of the years between, the number is under 11: 10.6 in 2021 and 10.8 in 2023.

[The table](tables/4_every_fourth_year_2024_to_2004.tsv) · [this card in words](ALT__v2.txt) · [What this page does not show](LIMITS.md)

## Hours and jobs
- Men worked 55% of the hours in 2024, among people aged 16 to 64.
- Hour for hour men died more than nine times as often from 1998 to 2022 (National Institute for Occupational Safety and Health).
- Men hold 96% of the jobs in construction and extraction, 2024.
- The risk of dying explains about a quarter of why men and women work in different jobs (DeLeire and Levy, 2004).

## Sources
- 2024: AFL-CIO, Death on the Job, April 2026, page 64, prints the count of the Bureau of Labor Statistics. Pages 35 and 36 print the yearly totals: https://aflcio.org/sites/default/files/2026-04/485%20DOTJ_2026%20FIN-NBUG%20rev.pdf
- 2003 to 2018: Bureau of Labor Statistics, Census of Fatal Occupational Injuries, all-worker profile, from a saved copy of its table
- 1992, 1997, 2002: Wyoming Department of Employment, March 2005: https://doe.state.wy.us/lmi/0305/a1.htm
- 1994, 1995 and the total for 1992 to 2011: Bureau of Labor Statistics, October 2014, copy at Cornell University: https://ecommons.cornell.edu/server/api/core/bitstreams/9968c77f-b053-4f04-85f6-1ab92115c942/content
- 1993, 1996, 1998 to 2000: New York State Department of Health, women's share for the whole country: https://healthweb-back.health.ny.gov/environmental/investigations/cfoi/figures.htm
- 2019 to 2022: Women In Academia Report: https://wiareport.com/2021/12/women-are-a-greater-percentage-of-all-work-related-fatalities-than-was-the-case-five-years-ago/ and https://wiareport.com/2024/01/gender-differences-in-workplace-fatalities/
- 2023: Insurance Journal: https://www.insurancejournal.com/news/national/2025/01/03/806740.htm
- Workers by sex: Economic Report of the President 2026, table B-23: https://www.govinfo.gov/content/pkg/ERP-2026/pdf/ERP-2026.pdf
- Hours and jobs: Census Bureau, American Community Survey 2024, tables B23020, B23022 and C24010: https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/1YRData/acsdt1y2024-b23020.dat
- Death rates by sex: Hendricks, Hendricks and Marsh, American Journal of Industrial Medicine, 2025: https://doi.org/10.1002/ajim.23687
- Why jobs differ: DeLeire and Levy, Journal of Labor Economics, 2004: https://econpapers.repec.org/RePEc:ucp:jlabec:v:22:y:2004:i:4:p:925-954
- The bureau's summary for 2024: https://vpppa.org/news/national-census-of-fatal-occupational-injuries-in-2024/
- Vietnam: National Archives: https://www.archives.gov/research/military/vietnam-war/casualty-statistics

The saved copies are from Dec. 30, 2026. All addresses with days and checksums: [sources.tsv](sources.tsv).

## How to check
```
python3 build/count.py --check
python3 build/count.py --check --papers FOLDER
sha256sum -c MANIFEST.sha256
```
The first line tests the numbers of this page. The second makes the tables again from the saved sources. `python3 build/draw.py` draws the first card, `python3 -IB build/draw_v2.py OUT.png` the second (both need Pillow).

## What speaks against a big reading
- Work got safer. In 2024 it killed 1,117 fewer men than in 1992.
- Men work more hours than women, and they hold most of the deadly jobs. The number doesn't say that men are treated worse in the same job.
- Women are a larger share of the people murdered at work: 72 of 470 in 2024, 15%.
- The count includes murders, suicides and overdoses at work, not only accidents.

What this page does not show: [LIMITS.md](LIMITS.md).
