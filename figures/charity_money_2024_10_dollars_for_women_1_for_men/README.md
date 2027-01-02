# Charity money in 2024: about $10 marked for women or girls for each $1 marked for men or boys

**In tax year 2024, American charities and foundations listed $1,314 million in paid gifts whose stated purpose names women or girls, and $133 million in gifts whose purpose names men or boys. That is 9.8 to 1. About $997 of every $1,000 they gave names neither.**

![Two bars: $1.3 billion in gifts marked for women or girls, $133 million in gifts marked for men or boys, tax year 2024](CARD.png)

| The stated purpose names | Gifts | Million dollars | Of every $1,000 given |
|---|---|---|---|
| women or girls | 9,845 | **1,314.1** | $2.59 |
| men or boys | 1,256 | **133.5** | $0.26 |
| both | 1,127 | 126.4 | $0.25 |
| neither | | 505,156.4 | $996.89 |

## What "marked for" means
Charities (Form 990) and private foundations (Form 990-PF) list their gifts for the IRS, and write beside each what it was for. A gift is counted here when that line has one of these words, as a whole word: women, woman, womens, girl, girls on one side; men, mens, boy, boys on the other. "Women" is never counted as "men". A gift with words of both sides, such as one to a Boys & Girls Club, stands in neither number.

Only money paid in the year is counted. Foundations also list promises for later years. With those added it would be 15 to 1, but a promise shows up again in the year it is paid.

## Every year
| Tax year | Women or girls, million | Men or boys, million | Women's dollars for each men's dollar | Without the Gates Foundation |
|---|---|---|---|---|
| 2019 | 548.4 | 81.6 | 6.7 | 6.3 |
| 2020 | 827.5 | 82.8 | 10.0 | 8.4 |
| 2021 | 949.3 | 86.5 | 11.0 | 9.5 |
| 2022 | 1,080.5 | 91.0 | 11.9 | 9.4 |
| 2023 | 1,250.4 | 84.3 | 14.8 | 9.4 |
| 2024 | 1,314.1 | 133.5 | **9.8** | 6.3 |
| 2025, returns still coming in | 1,514.3 | 77.7 | 19.5 | 12.5 |

Dollars of each year, not adjusted for prices. The comparison is between the two groups inside a year.

## Who is in the name of a federal grant
![Three pairs of bars: federal grant programs 38 and 2, juvenile justice grant notices 15 and 0, projects in the NIH list 634 and 119](CARD_2.png)

| | Women or girls | Men or boys |
|---|---|---|
| Federal grant programs, by name, 2008 to 2026 | 38 | 2 |
| Grant notices of the Justice Department's juvenile office, by title, April 2008 to July 2026 (639 notices) | 15 | 0 |
| Projects in the public list of the NIH, by title, fiscal 2025 (74,855 projects; a few belong to other agencies, the NIH's own are 616 and 115) | 634 | 119 |

- The two programs for men: 16.014, "Engaging Men and Youth in Preventing Domestic Violence, Dating Violence, Sexual Assault, and Stalking", and 16.888, which is to "Engage Men and Boys as Allies" against domestic and sexual violence.
- The 38 are program numbers. A few are one program under two numbers, so the post says "more than 30". The largest is WIC, food for women, infants and children.
- One of the 15 notices says "Female Juvenile Delinquents", the others say girls. Three more notices are for young fathers, one of them for young mothers too.
- In October 2023, 85 percent of the young people detained and 86 percent of those committed to a facility were boys, says the same office.

All names: `tables/4_program_names.tsv`, `tables/5_juvenile_justice_offers.tsv`.

## What the other side says
Women were shut out of much for a long time, and much of this money goes to things that hit them harder: violence at home, childbirth, schooling for girls in poor countries. And a grant without a sex in its name often helps boys and men as much as anybody.

## What speaks against a big reading
- **These are words, not people served.** Almost all charity money names neither sex.
- **One giver is large.** The Gates Foundation gave $469 million of the $1,314 million. Without it 2024 is 6.3 to 1.
- **One gift is large on the other side, too.** $28.7 million of the $133.5 million went from a Boy Scouts foundation to the Boy Scouts.
- **One program names fathers:** 93.086, Healthy Marriage Promotion and Responsible Fatherhood, $110.9 million in fiscal 2024. Fourteen name mothers or maternal health. None of them is in the 38 and the 2.
- **Much of the NIH's men's research doesn't use the word men.** Another 386 titles of 2025 name prostate cancer; 631 name breast cancer.
- More in `LIMITS.md`.

## Sources
- Internal Revenue Service, electronically filed Forms 990 and 990-PF: https://www.irs.gov/charities-non-profits/form-990-series-downloads
- USAspending.gov, award data archive: https://www.usaspending.gov/download_center/award_data_archive
- Grants.gov, database extract: https://www.grants.gov/xml-extract
- NIH RePORTER, project files: https://reporter.nih.gov/exporter
- Office of Juvenile Justice and Delinquency Prevention, Trends and Characteristics of Youth in Residential Placement, 2023: https://ojjdp.ojp.gov/publications/data-snapshot-trends-characteristics-youth-residential-placement-2023.pdf

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). Every counted gift of 2024 stands in `sources/gifts_2024_with_a_sex_in_the_purpose.tsv` with the number of the IRS return and the line on it, so that each can be looked up. By hand: 1,314.1 / 133.5 = 9.8.
