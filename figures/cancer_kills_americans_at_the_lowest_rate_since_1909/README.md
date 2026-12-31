# Cancer's death rate fell to its lowest since 1909

In 2024 cancer killed 139.4 of every 100,000 Americans, adjusted for age. No year since 1909 (138.1) was lower. The rate rose to 216.0 in 1990 and had fallen 35% by 2024.

![Cancer deaths per 100,000 Americans adjusted for age, 1900 to 2024: 138 in 1909, 216 in 1990, 139 in 2024](CARD.png)

| Deaths per 100,000, adjusted for age | Then | 2024 | Change |
|---|---:|---:|---:|
| All cancers, since 1990 | 216.0 | 139.4 | -35% |
| Men, since 1990 | 280.4 | 162.7 | -42% |
| Women, since 1991 | 175.4 | 121.5 | -31% |
| Lung cancer, since 1991 | 58.9 | 27.9 | -53% |
| All other cancers, since 1991 | 156.2 | 111.2 | -29% |
| Children under 15, all cancers, since 1975 | 4.89 | 1.95 | -60% |

For the twelve months ending in September 2025 the provisional rate is 137.6. The final rate for 2025 is 133.9, as [QUE.com](https://que.com/america-just-hit-a-record-79-3-years-and-the-gains-came-from-fewer-overdoses-not-a-longevity-breakthrough/) quoted it on December 28, 2026 from the National Center for Health Statistics (Data Brief 581, December 17, 2026). As published, that is the lowest since 1907 (133.0).

More than half of the drop from 2024 to 2025 comes from a new estimate of the population. As published the cancer rate fell by 5.58, and with the new estimate for both years by 2.55 ([Department of Health and Human Services](https://www.aspe.hhs.gov/sites/default/files/documents/ead016832f01b0c2087e5ce38a2efb9d/Data-Point-Age-Adjusted-Death-Rate.pdf), October 27, 2026, with provisional deaths). So this page compares the years up to 2024.

The first row is the count of the National Center for Health Statistics. The other rows are the National Cancer Institute's, from the same death certificates. Every year: `tables/`.

## The number of deaths rose

| | 1991 | 2024 | Change |
|---|---:|---:|---:|
| Cancer deaths | 514,684 | 619,871 | +20% |
| People | 252,980,941 | 340,110,988 | +34% |
| People 65 and older | 31,811,624 | 61,179,918 | +92% |

Among children under 15 there were 2,636 cancer deaths in 1975 and 1,168 in 2024.

## How much of it is fewer smokers

- Lung cancer accounted for 51.4% of the estimated cancer deaths avoided from 1970 to 2022: 60.1% for men, 42.7% for women (Islami and others, 2025). The study links most of the decline in lung cancer mortality to less smoking.
- Lung cancer makes up 41% of the fall in the rate from 1991 to 2024. Without it the rate still fell 29%.
- The committee that named cigarettes a cause of lung cancer in men in 1964 had smoking histories from about 1,123,000 men in seven studies. Its comparison of cigarette smokers and nonsmokers included 37,391 deaths.

## Five cancers, 1975 to 2020

The National Cancer Institute estimates that 5.94 million deaths from five cancers were avoided from 1975 to 2020. Prevention and screening account for 4.75 million of them, or 80%.

| Cancer | Deaths avoided | Prevention and screening | Treatment |
|---|---:|---:|---:|
| Lung | 3,450,000 | 98% | 2% |
| Breast | 1,000,000 | 25% | 75% |
| Colon and rectum | 940,000 | 79% | 21% |
| Prostate | 360,000 | 56% | 44% |
| Cervix | 160,000 | 100% | 0% |

- Lung: the 98% is tobacco control.
- Breast: better treatment accounted for three quarters of the deaths avoided, screening mammograms for the rest.
- Cervix: all of it is screening (Pap and HPV tests) and the removal of precancerous lesions.
- Colon and rectum: screening and the removal of precancerous polyps. Prostate: PSA tests.

## Sources
- Rate 1900 to 2018: National Center for Health Statistics: https://data.cdc.gov/d/6rkc-nb2q
- Rate 2018 to 2024: National Center for Health Statistics: https://data.cdc.gov/d/h3hw-hzvg
- Twelve months ending in each quarter, provisional: https://data.cdc.gov/d/489q-934x
- Deaths, men, women, lung cancer, children: National Cancer Institute, SEER*Explorer, U.S. Mortality: https://seer.cancer.gov/statistics-network/explorer/application.html
- People by age: Census Bureau, 1991: https://www2.census.gov/programs-surveys/popest/tables/1990-2000/intercensal/national/us-est90int-07-1991.csv and 2024: https://www2.census.gov/programs-surveys/popest/datasets/2020-2024/national/asrh/nc-est2024-agesex-res.csv
- Smoking: Islami and others, CA: A Cancer Journal for Clinicians, 2025: https://doi.org/10.3322/caac.70005
- Five cancers, prevention, screening, treatment: National Cancer Institute, December 5, 2024: https://www.cancer.gov/news-events/press-releases/2024/cancer-deaths-averted-prevention-screening-contribution
- The report of 1964, pages 28, 31, 82–83 and 102–103: https://www.govinfo.gov/content/pkg/GPO-SMOKINGANDHEALTH/pdf/GPO-SMOKINGANDHEALTH.pdf
- Which part of the country the records covered: history of the U.S. civil registration system, published by the International Institute for Vital Registration and Statistics, 1980: https://unstats.un.org/unsd/demographic-social/crvs/documents/IIVRS_papers/IIVRS_paper8.pdf

All addresses with days and checksums: `sources.tsv`.

## How to check
```
python3 build/count.py --check
python3 build/count.py --check --papers FOLDER
sha256sum -c MANIFEST.sha256
```
The first command
- makes the five files in `tables/` again and compares them. Tables 1 to 4 come from `sources/`. Table 5 is typed from the Institute's release and stands in `build/count.py`;
- tests selected figures a second way;
- works out the rows of the three tables on this page and compares them;
- looks for selected figures in the sentences of this page, `LIMITS.md` and `ALT.txt`.

The second reads a folder with the original downloads, under the names in `sources.tsv`. It also looks for one sentence of the smoking study and seven of the Institute's release, and tests the figures on colon and rectum cancer under age 50. Of the two PDF files that it opens it checks only that they are PDF files: the figures from the 1964 report and the shares of 26% and 81% were read by eye. No command reads the numbers off the card. The third compares the files with their checksums. `python3 build/draw.py` draws the card (needs Pillow).

By hand: open the first address, choose Cancer, and look for years below 139.4.

## What speaks against a big reading
- In 1900 the rate was 114.8, lower than in 2024. From 1900 to 1909 every year was below 2024.
- Before 1933 the records covered only part of the country: 26% of the population in 1900, 81% in 1920.
- More people die of cancer each year than in 1991, because there are more people and more old people.
- The study of 2025 links most of the decline in lung cancer mortality to less smoking. Smoking also causes other cancers.
- In the five cancers most of the deaths avoided come from prevention and screening. Only in breast cancer did treatment do most of it.
- Nothing here measures what any one study or treatment did.

More: [LIMITS.md](LIMITS.md).
