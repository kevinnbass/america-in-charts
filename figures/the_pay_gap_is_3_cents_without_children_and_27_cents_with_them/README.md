# The pay gap is 3 cents without children and 27 cents with them

Among Americans aged 25 to 44 who worked full time all year in 2025, women with no child at home earned 97 cents for every dollar earned by men with no child at home. Mothers earned 73 cents for every dollar earned by fathers.

The usual number for 2025, 84 cents, puts both groups and all ages together.

![What women earn for every dollar men earn, 1997 to 2025: 90 cents then and 97 now without children, 65 then and 73 now for mothers and fathers](CARD.png)

| Middle pay, full time, ages 25 to 44 | Men | Women | Women per $1 of men |
|---|---:|---:|---:|
| No children at home, 1997 | $30,217 | $27,161 | 90 cents |
| No children at home, 2025 | $63,089 | $61,205 | 97 cents |
| Children at home, 1997 | $36,602 | $23,931 | 65 cents |
| Children at home, 2025 | $83,741 | $61,151 | 73 cents |

Dollars of each year, not adjusted for prices. Children are one's own, under 18, living in the home. Every year: `tables/1_pay_by_children_1997_2025.tsv`.

The gap was wider with children in each of the 29 years, by 18 to 31 cents. The average of 2021 to 2025 is 97 cents without children and 74 with them.

## A second, larger survey

The American Community Survey asks far more people. For 2024 it gives 94 cents without children and 75 with them. The Current Population Survey, which the card uses, gives 98 and 74 for that year. The official "84 cents" comes from the Current Population Survey, so the card stays with it.

## Every state, 2020 to 2024

The gap is wider with children in all 50 states and in Washington, D.C., by at least 8 cents. Without children women earn as much as men or more in two states: New York (102 cents) and California (100). At the bottom are Wyoming (85), North Dakota (87) and Louisiana (87). The full list, with the number of answers in each state: `tables/4_every_state_2020_2024.tsv`.

## What the other cuts say, 2025

| Who | No children | Mothers and fathers |
|---|---:|---:|
| Ages 25 to 44 | 97 | 73 |
| The same, each group given the same mix of ages | 94 | 71 |
| Bachelor's degree or more | 88 | 70 |
| No bachelor's degree | 89 | 69 |
| Ages 25 to 34 | 99 | 74 |
| Ages 35 to 44 | 90 | 72 |
| Ages 45 to 54 | 85 | 75 |

Cents for every dollar men earn. Years 2021 to 2025: `tables/2_other_ways_to_cut_it.tsv`.

## Mothers and fathers

- In 2025, 51% of mothers aged 25 to 44 worked full time all year, and 64% of women without children. For men it was 84% of fathers and 70% of men without children. Mothers who cut their hours or stopped are not in the 73 cents.
- At the same mix of ages, full-time mothers earned 8% less than women without children. Full-time fathers earned 21% more than men without children. This compares different people. It does not show that a child raises a man's pay.
- Census Bureau researchers followed the same couples in tax records from 1978 to 2011, whether they worked or not. The gap between the spouses doubled between two years before the first birth and the year after it. In dollars of 2011 the men earned $12,607 a year more than the women before the birth, and $25,130 more after it. The drop at the birth was in the women's pay.
- In an experiment published in 2007, 1,276 made-up applications went to 638 employers. Women without children got 2.1 times as many callbacks as equally qualified mothers (6.6% against 3.1%). Fathers were not called back less.

## Sources
- Pay by sex, age and children, 1997 to 2025: Census Bureau, Current Population Survey, Annual Social and Economic Supplement, person files of 1998 to 2026: https://www2.census.gov/programs-surveys/cps/datasets/2026/march/asecpub26csv.zip
- The usual number: Census Bureau, table P-40: https://www2.census.gov/programs-surveys/cps/tables/time-series/historical-income-people/p40.xlsx
- The larger survey, 2024: Census Bureau, American Community Survey, person file: https://www2.census.gov/programs-surveys/acs/data/pums/2024/1-Year/csv_pus.zip
- The states, 2020 to 2024: the same survey, five years: https://www2.census.gov/programs-surveys/acs/data/pums/2024/5-Year/csv_pus.zip
- The couples: Chung, Downs, Sandler and Sienkiewicz, The Parental Gender Earnings Gap in the United States, 2017, table 3 and figure 2: https://www2.census.gov/ces/wp/2017/CES-WP-17-68.pdf
- The applications: Correll, Benard and Paik, Getting a Job: Is There a Motherhood Penalty?, American Journal of Sociology, 2007, table 6: https://sociology.stanford.edu/sites/sociology/files/getting_a_job-_is_there_a_motherhood_penalty.pdf

All addresses with days and checksums: `sources.tsv`.

## How to check
```
python3 build/count.py --check
sha256sum -c MANIFEST.sha256
```

The first line makes every table again from the counts in `sources/` and tests the numbers on this page. `python3 build/count.py --papers FOLDER` counts again from the Census files themselves, saved under the names in `sources.tsv`. `bash build/acs_counts.sh ZIP OUT` does it for the larger survey. `python3 build/draw.py` draws the card (needs Pillow).

By hand: the same count without the split by children gives the Census Bureau's own table P-40 to within half a cent in all 29 years. Both stand side by side in table 1.

## What speaks against a big reading
- One year is a sample. The Census Bureau's own method gives 97 cents a margin of 5.5 cents each way, and 73 cents a margin of 3. The gap without children could be zero or 8 cents. The larger survey says 6.
- Women without children hold more degrees: 59% have a bachelor's degree, against 44% of the men. Among college graduates the gap without children is 12 cents. With children it is 30.
- Without children the gap grows with age, to 15 cents at 45 to 54. Many women in that group raised children who have moved out.
- Before the first birth the couples in the tax records already had a gap of $12,607.
- Nothing here compares men and women in the same job.

More: [LIMITS.md](LIMITS.md).
