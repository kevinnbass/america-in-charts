# Marijuana is now more common at 65+ than at 12 to 17

In 2025 7.1% of Americans 65 and older had used marijuana in the past month, and 5.1% of kids 12 to 17. In 2002 it was 0.4% and 8.2%.

The older group moved ahead in 2023. In 2025, an estimated 4.5 million people aged 65 and older and 1.3 million aged 12 to 17 had used marijuana in the past month.

![Marijuana use in the past month, 2002 to 2025: ages 12 to 17 fall from 8.2 to 5.1 percent, 65 and older rise from 0.4 to 7.1 percent](CARD.png)

| Year | Ages 12 to 17 | 65 and older | Older minus younger, points | Standard error of the gap |
|---|---:|---:|---:|---:|
| 2002 | 8.2% | 0.4% | -7.8 | 0.3 |
| 2012 | 7.3% | 0.9% | -6.4 | 0.3 |
| 2019 | 7.6% | 3.4% | -4.2 | 0.5 |
| 2021 | 6.1% | 4.8% | -1.3 | 0.7 |
| 2022 | 6.3% | 5.2% | -1.1 | 0.6 |
| 2023 | 6.1% | 7.0% | +0.9 | 0.6 |
| 2024 | 5.9% | 6.9% | +1.0 | 0.5 |
| 2025 | 5.1% | 7.1% | +2.0 | 0.5 |

Every year: `tables/1_past_month_use_2002_2025.tsv`. From 2021 to 2024 the gap was less than two standard errors. In 2025 it was 3.7.

## Every age

| Ages | 2002 | 2025 |
|---|---:|---:|
| 12 to 17 | 8.2% | 5.1% |
| 18 to 25 | 17.3% | 23.4% |
| 26 to 34 | 7.7% | 23.5% |
| 35 to 49 | 5.4% | 18.4% |
| 50 to 64 | 1.8% | 13.7% |
| 65 and older | 0.4% | 7.1% |

## What speaks against a big reading
- **Older kids are ahead.** In 2025 it was 9.2% at 16 and 17, 4.2% at 14 and 15, and 1.3% at 12 and 13. The group starts at 12, and that pulls it down.
- **High school seniors are far ahead**: 14% in the school survey of 2026, 17.1% in 2025, both for the past month. Past-month marijuana use among high school seniors peaked at 37.1% in 1978. Their 1975-2022 low was 11.9% in 1992, long before legal sales. That was 20 years before the first states legalized it for adults.
- **The lead is new.** In the full survey file, two years together, 2022 and 2023 were level: 6.2% of the kids and 6.1% of the older group. In 2023 and 2024 it was 6.0% and 6.9%.
- **Young adults use it most**: 23.4% at 18 to 25 and 23.5% at 26 to 34 in 2025.
- **Cause.** These lines don't show why. A study of 2008 to 2016 found a bigger rise among adults 26 and older in the states that legalized (5.65% to 7.10%), and more past-year marijuana use disorder among kids 12 to 17 there (2.18% to 2.72%). Its authors call the result for kids sensitive to omitted variables.

More: [LIMITS.md](LIMITS.md).

## Sources
- Marijuana in the past month by age, 2002 to 2025: Substance Abuse and Mental Health Services Administration, National Survey on Drug Use and Health, official table tool. 2025: https://datatools.samhsa.gov/api/surveys/NSDUH-2025-DS0001/crosstab.csv/?row=CATAG6&column=MRJMON&weight=ANALWT2_C&run_chisq=false
- 2002: https://datatools.samhsa.gov/api/surveys/NSDUH-2002-DS0001/crosstab.csv/?row=AGE2&column=MRJMON&weight=ANALWT_C&run_chisq=false
- High school seniors 1975 to 2022: University of Michigan, Monitoring the Future, table 5-3: https://files.eric.ed.gov/fulltext/ED627366.pdf
- High school seniors 2025 and 2026: Marijuana Moment, December 2026: https://www.marijuanamoment.net/teen-marijuana-use-keeps-falling-as-more-states-legalize-it-for-adults-annual-federally-funded-survey-shows
- Legal states against the others, 2008 to 2016: JAMA Psychiatry, 2020: https://doi.org/10.1001/jamapsychiatry.2019.3254
- Who is asked: Federal Register, September 18, 2020: https://www.govinfo.gov/content/pkg/FR-2020-09-18/html/2020-20556.htm

The saved files with address, day and checksum: `sources.tsv`.

## How to check
```
python3 build/count.py --check
sha256sum -c MANIFEST.sha256
```

The check makes the seven tables again from the saved files and counts both lines a second way, from the finer age groups. It compares, on this page, the title and the lines above the picture word for word, the rows of the two tables and the percents under "What speaks against a big reading". In ALT.txt it compares the title, the percents and the first year the older group leads. `python3 build/count.py --papers FOLDER` counts both lines again from downloaded tables in FOLDER/nsduh and reads 1978 and 1992 again in the University of Michigan's report. `python3 build/draw.py` draws the card (needs Pillow).

By hand: open the 2025 address and read the rows "1 - Used within the past month", column "Row %".
