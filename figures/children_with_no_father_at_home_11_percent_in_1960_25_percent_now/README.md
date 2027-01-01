# Children with no father at home: 11% in 1960, 25% now

**In 1960, 11% of American children under 18 had no father in the home. In 2026 it was 25%. That was 1 in 9, and it is 1 in 4. Nearly 9 million of them are boys.**

![Children with no father at home rose from 11 percent in 1960 to a peak of 28 percent in 1996 and stand at 25 percent in 2026](CARD.png)

| Year | Children, thousands | With mother only | With neither parent | No father at home |
|---|---:|---:|---:|---:|
| 1960 | 63,727 | 5,105 | 2,021 | 11.2% |
| 1970 | 69,162 | 7,452 | 2,023 | 13.7% |
| 1980 | 63,427 | 11,406 | 2,337 | 21.7% |
| 1996 | 70,908 | 16,993 | 2,932 | 28.1% |
| 2012 | 73,817 | 17,991 | 2,634 | 27.9% |
| 2026 | 71,910 | 15,050 | 2,700 | 24.7% |

Every year: `tables/1_children_with_no_father_at_home_1960_2026.tsv`.

## Boys and girls, 2026

| Age | Boys | Girls |
|---|---:|---:|
| 0 to 5 | 20.4% | 19.9% |
| 6 to 11 | 24.8% | 25.1% |
| 12 to 17 | 27.4% | 29.2% |
| All under 18 | 24.4% (8.95 million) | 25.0% (8.80 million) |

Our sum from the survey's public file. It gives the totals of the printed table for 2026. The last printed table by sex, for 2023, has 24.4% of boys and 24.9% of girls.

![Of 100 children, 11 had no father at home in 1960 and 25 in 2026](CARD_2.png)

## Widows
In 1960, 26% of the children who lived with only their mother had a widowed mother. In 2023 it was 4% (`tables/4_children_with_mother_only_and_widowed_mothers.tsv`).

## The law of 1935
The Social Security Act, section 406, counted a child as dependent when a parent was dead, incapacitated or absent from the home. In 1961 Congress let the states add children of unemployed parents. In 1968 the Supreme Court wrote that 21 states took part. In 1988 Congress ordered all states to do it.

## Sources
- Every year: U.S. Census Bureau, table CH-1, November 2026. The 1960 row comes from the census of 1960, the others from the Current Population Survey.
- Boys and girls: the survey's public file for 2026, and table C3 for 2023.
- Widowed mothers: table CH-5 (1960) and table C3 (2023).
- The laws of 1935, 1961 and 1988, and King v. Smith, 392 U.S. 309 (1968).

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` makes the tables again from `sources/`, compares them and tests every number used. It fails when one has changed. `python3 build/count.py --papers FOLDER` reads the original files again (needs xlrd). `python3 build/draw.py` draws the two cards (needs Pillow).

By hand: open table CH-1, add "Mother only" and the two columns under "No parents", and divide by all children, in the rows 1960 and 2026.

## What speaks against a big reading
The share has come down from 28% in 1996. Girls are in the same position as boys. A father who lives elsewhere may see his child often. See `LIMITS.md`.
