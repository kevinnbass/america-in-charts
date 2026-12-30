# 6.7 million men in their prime have no job and aren't looking

In January to November 2026, 6,685,000 American men aged 25 to 54 had no job and weren't looking for one. That is 10.5% of all men this age. In 1955 it was 798,000 men, or 2.6%.

1983 was the last year in which more of the men without a job were looking for work than not.

![Share of American men aged 25 to 54 with no job, 1955 to 2026: not looking 2.6 percent in 1955 and 10.5 percent in 2026, looking 3.1 and 3.3 percent](CARD.png)

| Year | Men 25 to 54 | No job, not looking | Share | No job, looking | Share |
|---|---:|---:|---:|---:|---:|
| 1955 | 31,037,000 | 798,000 | 2.6% | 966,000 | 3.1% |
| 1983 | 43,898,000 | 2,717,000 | 6.2% | 3,382,000 | 7.7% |
| 2014 | 61,149,000 | 7,224,000 | 11.8% | 2,780,000 | 4.5% |
| 2020 | 62,218,000 | 7,543,000 | 12.1% | 3,785,000 | 6.1% |
| 2025 | 65,142,000 | 6,913,000 | 10.6% | 2,072,000 | 3.2% |
| 2026, 11 months | 63,933,000 | 6,685,000 | 10.5% | 2,107,000 | 3.3% |

The unemployment rate for these men is 3.7% in 2026. It counts only those who look for work. Every year: `tables/1_men_25_to_54_1955_2026.tsv`.

## What they say they do, 2026

| Answer | Men | Share |
|---|---:|---:|
| Ill or disabled | 2,911,000 | 44% |
| Taking care of house or family | 1,154,000 | 17% |
| In school | 821,000 | 12% |
| Retired | 732,000 | 11% |
| Something else | 1,067,000 | 16% |

16% say that they want a job, or might.

Of men with a high school degree or less, 15.6% have no job and aren't looking. Of men with a college degree it is 5.5%.

## Other countries, 2025

Israel 15.2%, Norway 11.6%, South Korea 11.3%, Turkey 10.8%, Finland 10.7%, United States 10.6%, Italy 10.5%, United Kingdom 8.4%, Canada 8.1%, Germany 7.9%, France 7.7%, Japan 4.7%. America is sixth of the 38 members of the OECD. All 38: `tables/4_countries_2025.tsv`.

## Why

- **White House economists, June 2016:** men choosing not to work "explain relatively little of the long-run trend". Falling demand for less skilled men looked like an important part.
- **Republicans of the Joint Economic Committee, October 2021:** the decline "has been mostly voluntary, as told by the men themselves".
- **Alan Krueger of Princeton, 2017:** of 571 such men asked online in fall 2016, 47% had taken pain medication the day before.

## Sources
- The American survey month by month since 1955: OECD, infra-annual labour statistics: https://sdmx.oecd.org/public/rest/data/OECD.SDD.TPS,DSD_LFS@DF_IALFS_INDIC,/USA.LF+UNE+EMP+WAP.PS._Z.N.M.Y25T54._Z.M?format=csvfile
- The raw answers of 2025 and 2026: U.S. Census Bureau, Current Population Survey: https://www2.census.gov/programs-surveys/cps/datasets/2026/basic/
- The printed table 1980 to 2025: Economic Report of the President 2026, table B-25: https://www.govinfo.gov/content/pkg/ERP-2026/pdf/ERP-2026.pdf
- Other countries: OECD, labour force indicators by sex and age: https://sdmx.oecd.org/public/rest/data/OECD.ELS.SAE,DSD_LFS@DF_LFS_INDIC,/.LF_RATE.PT_POP_SUB.M.Y25T54.LF?format=csvfile
- White House Council of Economic Advisers, June 2016: https://obamawhitehouse.archives.gov/sites/default/files/page/files/20160620_cea_primeage_male_lfp.pdf
- Joint Economic Committee Republicans, October 2021: https://www.jec.senate.gov/public/_cache/files/47745fcc-deba-418a-b05e-9fea2a32de71/connections-to-work.pdf
- Alan B. Krueger, September 2017: https://www.brookings.edu/wp-content/uploads/2017/09/1_krueger.pdf

All addresses with days and checksums: `sources.tsv`.

## How to check
```
python3 build/count.py --check
python3 build/count.py --papers FOLDER
sha256sum -c MANIFEST.sha256
```

The first makes the tables again from the saved files and tests the numbers on this page. The second counts the raw Census files again; FOLDER holds the 23 zip files named in `sources.tsv`. `python3 build/draw.py` draws the card (needs Pillow).

Three counts agree: the OECD file, the government's printed table (1980 to 2025) and our own count of the raw Census files (2025 and 2026).

## What speaks against a big reading
- The share has fallen since its peaks: 11.8% in 2014, 12.1% in 2020, 10.5% in 2026. Counted from any year from 2010 on, there is no rise. Counted from any year before 2010, there is.
- 44% say that they are ill or disabled, 12% are in school and 17% look after a home or family.
- Only 16% say that they want a job.
- Part of the drop in the number since 2025 comes from the new population figures that enter the survey every January. The share is the better measure.

More: [LIMITS.md](LIMITS.md).
