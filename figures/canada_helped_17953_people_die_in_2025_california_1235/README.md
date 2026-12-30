# Canada helped 17,953 people die in 2025. California helped 1,235.

**Assisted death became legal across Canada and in California in June 2016. About 40 million people live in each. In 2025 it was 1 death in 18 in Canada and 1 in 229 in California.**

![Assisted deaths by year, 2016 to 2025. Canada rises from 1,018 to 17,953, California from 151 to 1,235](CARD.png)

| Year | Canada | share of all deaths | California | share of all deaths |
|---|---:|---:|---:|---:|
| 2016 | 1,018 | 0.38% | 151 | |
| 2017 | 2,838 | 1.02% | 409 | |
| 2018 | 4,480 | 1.57% | 431 | |
| 2019 | 5,461 | 1.91% | 504 | |
| 2020 | 7,469 | 2.42% | 497 | |
| 2021 | 10,067 | 3.21% | 536 | |
| 2022 | 13,210 | 3.91% | 899 | |
| 2023 | 15,444 | 4.72% | 983 | |
| 2024 | 16,575 | 5.07% | 1,113 | 0.39% |
| 2025 | 17,953 | 5.45% (provisional) | 1,235 | 0.44% |
| Ten years | 94,515 | | 6,758 | |

2016 is a part year. California's shares are given for the two years whose reports are saved here.

## How the two laws differ
In California a person must be terminally ill and has to take the drug themselves. Canada's law also lets a person take the drug themselves, except in Quebec. Fewer than five people did in 2025. For everybody else a doctor or a nurse practitioner gave it.

Of the 17,953 people, 17,146 (95.5%) were close to death. Since March 2021 Canada's law also covers people whose death is not near. In 2025 that was 807 people.

Doctors and nurse practitioners report what each person was suffering from, and almost always they name several things:

| Named, 2025 | The 17,146 close to death | The 807 others |
|---|---:|---:|
| Feeling of being a burden on family, friends or caregivers | 51.2% | 58.1% |
| Isolation or loneliness | 21.3% | 44.9% |

## Every province is above California (2024)
| Place | Assisted deaths | All deaths | Share |
|---|---:|---:|---:|
| Quebec | 5,998 | 78,669 | 7.62% |
| British Columbia | 2,997 | 44,164 | 6.79% |
| Netherlands | 9,958 | | 5.79% |
| All of Canada | 16,575 | 326,779 | 5.07% |
| Ontario | 4,944 | 119,841 | 4.13% |
| Nova Scotia | 445 | 11,076 | 4.02% |
| Prince Edward Island | 57 | 1,568 | 3.64% |
| Alberta | 1,117 | 32,027 | 3.49% |
| New Brunswick | 283 | 8,727 | 3.24% |
| Saskatchewan | 341 | 10,719 | 3.18% |
| Newfoundland and Labrador | 108 | 6,286 | 1.72% |
| Manitoba | 186 | 12,823 | 1.45% |
| California | 1,113 | 283,824 | 0.39% |

The provinces are from the sixth report. All of Canada is the revised number of the seventh, so the provinces don't add to it.

## Sources
- Health Canada, seventh annual report on medical assistance in dying, December 14, 2026: https://www.canada.ca/en/health-canada/services/publications/health-system-services/seventh-annual-report-medical-assistance-dying.html
- Health Canada, sixth report, November 2025 (provinces, 2024): https://www.canada.ca/en/health-canada/services/publications/health-system-services/annual-report-medical-assistance-dying-2024.html
- Health Canada, third report, July 2022 (2016 to 2018): https://www.canada.ca/en/health-canada/services/medical-assistance-dying/annual-report-2021.html
- California Department of Public Health, report for 2025, July 2026: https://www.cdph.ca.gov/Programs/CHSI/CDPH%20Document%20Library/CDPH_End_of_Life_Option_Act_Report_2025.pdf
- California, report for 2024: https://www.cdph.ca.gov/Programs/CHSI/CDPH%20Document%20Library/CDPH_End_of_Life_Option_Act_Report_2024.pdf
- Parliament of Canada, Bill C-14 (2016): https://www.parl.ca/DocumentViewer/en/42-1/bill/C-14/royal-assent
- Parliament of Canada, Bill C-7 (2021): https://www.parl.ca/DocumentViewer/en/43-2/bill/C-7/royal-assent
- Statistics Canada, deaths by month and province: https://www150.statcan.gc.ca/n1/tbl/csv/13100708-eng.zip
- Statistics Canada, weekly deaths: https://www150.statcan.gc.ca/n1/tbl/csv/13100768-eng.zip
- Statistics Canada, population: https://www150.statcan.gc.ca/n1/tbl/csv/17100005-eng.zip
- Census Bureau, population of the states: https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/state/totals/NST-EST2025-ALLDATA.csv
- Dutch government, letter of March 26, 2026: https://zoek.officielebekendmakingen.nl/dossier/kst-32647-112.pdf
- Oregon Health Authority, report for 2025: https://www.oregon.gov/oha/PH/PROVIDERPARTNERRESOURCES/EVALUATIONRESEARCH/DEATHWITHDIGNITYACT/Documents/year28.pdf

Health Canada's reports were read in copies kept by the Internet Archive. Address, day and checksum of every file: `sources.tsv`. The files are in `sources/`.

## How to check
```
python3 build/build.py --check
sha256sum -c MANIFEST.sha256
```

It makes the tables again from the saved files, counts the main numbers a second way (`tables/second_count.tsv`) and looks for the numbers in this page. It needs Python 3, Pillow and pdftotext. `python3 build/build.py` draws the card.

By hand: Health Canada's seventh report, section 2.2 (17,953; 94,515; 5.5%). California's 2025 report, page 3 (1,235; 6,758) and page 7 (0.438 percent).

## What speaks against a big reading
- California may be the unusual one, not Canada. The Netherlands is higher than Canada: 5.97% of all deaths in 2025 against 5.5%. In Oregon, where people also take the drug themselves, it was an estimated 1.0%, more than twice California's share.
- No source here measures why the two numbers are so far apart. The laws differ in who may ask and in who gives the drug. This page claims no cause.
- 95.5% of the people Canada helped were close to death. Without the other 807 it is 17,146, still 13.9 times California's number.
- California doesn't know what became of 380 of the 1,839 people who were prescribed the drug in 2025. Count all 380 as assisted deaths, and Canada still has 11.1 times as many.
- Growth in Canada has slowed: 7.3% in 2024 and 8.3% in 2025, after 16.9% in 2023. Health Canada says the number "may be beginning to stabilize".
- The numbers don't say whether 1 in 18 is too many or 1 in 229 too few.

More: [LIMITS.md](LIMITS.md).
