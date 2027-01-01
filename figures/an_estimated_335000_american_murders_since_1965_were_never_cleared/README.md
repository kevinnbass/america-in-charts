# An estimated 335,000 American murders since 1965 were never cleared

For 1965 to 2025 without 2021, the Murder Accountability Project's figures imply 1,082,192 murders and 747,463 clearances. The estimated gap is 334,729, or 31 of every 100 murders.

The annual clearance rate was 91% in 1965, 52% in 2022 and 69% in 2025.

![Estimated murders, clearances and annual gaps, 1965 to 2025 excluding 2021](CARD.png)

| Year | Estimated murders | Annual clearance rate | Estimated clearances | Murders minus estimated clearances |
|---|---:|---:|---:|---:|
| 1965 | 9,960 | 91% | 9,064 | 896 |
| 1980 | 23,040 | 72% | 16,589 | 6,451 |
| 1994 | 23,326 | 64% | 14,929 | 8,397 |
| 2000 | 15,586 | 63% | 9,819 | 5,767 |
| 2010 | 14,772 | 64.8% | 9,572 | 5,200 |
| 2019 | 16,425 | 61.4% | 10,085 | 6,340 |
| 2022 | 21,156 | 52.3% | 11,065 | 10,091 |
| 2025 | 13,471 | 68.8% | 9,268 | 4,203 |

Every year: [the table](tables/1_murders_and_clearances_1965_2025.tsv). Murder here is the FBI's "murder and nonnegligent manslaughter".

## The same count, five years a bar

![Twelve bars of estimated murders minus police clearances, five years a bar, from 7,577 in 1965 to 1969 to 37,946 in 2020 to 2025 without 2021; they add up to 334,729](CARD__v2.png)

The gap was 7,577 in 1965 to 1969, 40,939 in 1990 to 1994 and 37,946 in 2020 to 2025 without 2021. All twelve bars add up to 334,729. The last bar is no sign that things are getting worse: inside it the yearly gap fell from 10,091 in 2022 to 4,203 in 2025.

[This card in words](ALT__v2.txt) · [the twelve bars as a table](tables/7_five_years_a_bar.tsv) · [What this page does not show](LIMITS.md)

Draw this card again: `python3 -IB build/draw_v2.py OUT.png`.

## How the sum is made

It takes the murders of every year from 1965 to 2025, without 2021, and subtracts the clearances of the same years, whatever year the murder was. The Project calls the difference of a year "Estimated Unsolved Homicides". Adding up the years is our step.

The estimate subtracts clearances recorded in the years shown, including those for older murders. It misses clearances made in 2021:

- Clearances made in 2021 for older murders aren't taken off. That makes the sum larger.
- The uncleared murders of 2021 itself, about 11,000 by the Justice Department's estimate, aren't put in. That makes it smaller.

The count with 2021 in it gives 350,199 of 1,111,650 murders.

## What "cleared" means

Police clear a murder by arresting someone, charging them and handing them over to a court for prosecution. They can also clear it if they know the offender's identity and location and have enough evidence to prosecute, but something beyond their control, such as the offender's death, prevents it. Cleared doesn't mean convicted.

## A comparison using two different measures

The mixed series totals 339,176 without 2021 and 350,199 with it. From 2021 it estimates uncleared offenses for each year's own murders. Before 2021 it takes the Justice Department's prints of the murders and the rate where there are any, and the first series for the rest. In the first series alone, raising all rates by half their printed rounding unit gives a gap of 330,874.

| Year | Annual clearance rate, first series | Printed elsewhere | Where |
|---|---:|---:|---|
| 1963 | | 91.5% | 1,679 cities, Statistical Abstract 1965 |
| 1968 | 86% | 85.8% | 2,530 cities, Statistical Abstract 1970 |
| 1970 | 86% | 86.5% | Cook and Mancik |
| 1991 | 67% | 67.2% | Cook and Mancik |
| 2000 | 63% | 63.1% | Cook and Mancik |
| 2010 | 64.8% | 64.8% | Cook and Mancik |

For 1976 to 2005 the Bureau of Justice Statistics' own table has the same whole percent in all 30 years.

## Two official rates since 2021

| Year | FBI yearly table | Justice Department, that year's own murders |
|---|---:|---:|
| 2021 | none | 52.2% |
| 2022 | 52.3% | 53.3% |
| 2023 | 57.8% | 55.8% |
| 2024 | 61.4% | 59.2% |
| 2025 | 68.8% | 59.5% |

The FBI's table divides all clearances of a year, older murders included, by the murders of that year. The Justice Department follows the murders of the year itself. The statistical error of its rates for 2022 to 2025 is 0.35 to 0.93 points.

## What the study says on the fall

Philip Cook and Ashley Mancik reviewed the evidence in 2024.

- Workload: murders per officer fell between 1970 and 2000, from 6.0 to 2.4 homicides for every 100 officers. This workload measure doesn't explain the fall. "A more refined measure might tell a different story", the study says.
- Witnesses: the study found no direct national trend data on cooperation by murder witnesses. From 1973 to 1991 victims reported between 44% and 50% of violent crimes to the police, with no downward trend.
- Guns: the researchers estimated clearance from whether police knew a suspect's age. From 1977 to 1994 that share fell 29.1 points for Black victims killed with guns and rose 6.3 points for white victims killed without guns.
- Strangers: we can't tell whether the share killed by strangers rose. The recorded share went from 14% in 1976 to 9% in 2020, but "unknown" rose from 24% to 55%.
- One explanation the authors favor for the decline through 1994 is a rising standard for an arrest. They say that their findings "fall short of solving the mystery".

In 19 states, prison admissions for murder or manslaughter, excluding negligent manslaughter after 1970, went from 34.8 for every 100 homicides of the year before in 1970 to 63.3 in 2000 and 61.2 in 2010.

## Sources
All were opened on December 30, 2026. Both cards come from the first one.

- The Project's murder estimates and FBI clearance rates, 1965 to 2025: Murder Accountability Project: https://public.tableau.com/views/ClearanceRates/ClearanceRate_1
- The Project on the rates of 2024 and 2025, August 24, 2026: https://www.murderdata.org/
- Murders 1950 to 2005 and clearance rates 1976 to 2005: Bureau of Justice Statistics, Homicide Trends in the U.S.: https://bjs.ojp.gov/content/pub/pdf/htius.pdf
- 2014 and 2015: Bureau of Justice Statistics, Homicide Victimization in the United States, 2023: https://bjs.ojp.gov/document/hvus23.pdf
- 2016 to 2025: the same, 2025: https://bjs.ojp.gov/document/hvus25.pdf
- 1963: Census Bureau, Statistical Abstract 1965, page 149, table 202: https://www2.census.gov/library/publications/1965/compendia/statab/86ed/1965-02.pdf
- 1968: Census Bureau, Statistical Abstract 1970, page 146, table 222: https://www2.census.gov/library/publications/1970/compendia/statab/91ed/1970-02.pdf
- The study: Cook and Mancik, The Sixty-Year Trajectory of Homicide Clearance Rates, Annual Review of Criminology 7, 2024, pages 59 to 83: https://doi.org/10.1146/annurev-criminol-022422-122744
- Why the FBI skipped its usual national clearance table for 2021: Jeff Asher, November 6, 2023: https://jasher.substack.com/p/murder-clearances-were-near-an-all
- The FBI's estimate for 2025: Jeff Asher, August 14, 2026: https://jasher.substack.com/p/the-fbi-reports-that-murder-officially

Addresses with days and checksums: [sources.tsv](sources.tsv).

## How to check
```
python3 build/count.py --check
python3 build/count.py --papers FOLDER --check
sha256sum -c MANIFEST.sha256
```

The first line covers this and no more:

- the tables: the years, the sums, each year's arithmetic, and that tables 1 to 4, 6 and 7 agree where they overlap; table 5 against its seven pairs of numbers
- this page: every number above the card, the table under the card, every number under the second card, and every number in "How the sum is made"
- ALT.txt and ALT__v2.txt: every number
- LIMITS.md: every number in the paragraphs on clearances made in 2021 and on the five-year bars

The second makes all seven tables again from the saved sources in FOLDER (needs pdftotext) and compares them, then does the same as the first. `python3 build/draw.py` draws the first card, `python3 -IB build/draw_v2.py OUT.png` the second and compares it with CARD__v2.png pixel for pixel (both need Pillow).

By hand: open the first address and read 1965, 2022 and 2025.

## What speaks against a big reading
- A lower rate isn't the same as worse police work. For every 100 murders, more people went to prison in 2000 than in 1970.
- The rate has risen three years in a row since 2022.
- The rates come from departments that reported. The sum applies them to the whole country.
- The series isn't taken from the FBI's reports themselves. It is the one that the Murder Accountability Project keeps, checked against government prints.

What this page does not show: [LIMITS.md](LIMITS.md).
