# Half the people sent to state prison had been arrested nine times or more

**1 in 20 was there on a first arrest. As many had been arrested 31 times or more.**

![One hundred people sent to state prison in 2014, each with the number of arrests: 5 with one, 44 with two to eight, 51 with nine or more, 5 of these with 31 or more](cards/2_ONE_HUNDRED_PEOPLE.png)

| People admitted to state prison in 2014, 34 states | |
|---|---|
| People | 369,200 |
| Arrests in their records | 4,182,000 |
| Median | 9 arrests |
| First arrest | 4.6% |
| 2 to 8 arrests | 43.9% |
| 9 arrests or more | 51.3% |
| 31 arrests or more | 4.6% |

The arrest that led to prison is counted. Shares are added from figure 4 of the report and come to 99.8 because of rounding.

## The same in seven federal studies
| Year | People | States | 1 or 2 arrests | 3 or 4 | 5 or more |
|---|---|---|---|---|---|
| 1983 | released | 11 | 19.9% | 20.5% | 59.7% |
| 1994 | released | 15 | 14.3% | 15.5% | 70.2% |
| 2005 | released | 30 | 11.5% | 14.2% | 74.3% |
| 2008 | released | 24 | 9.3% | 12.3% | 78.5% |
| 2009 | admitted | 29 | 10.8% | 13.0% | 76.2% |
| 2012 | released | 34 | 11.6% | 14.0% | 74.4% |
| 2014 | admitted | 34 | 10.4% | 12.9% | 76.7% |

## Sources
All from the Bureau of Justice Statistics, U.S. Department of Justice. Addresses, days and checksums: [sources.tsv](sources.tsv). The files are in [sources/](sources/), the tables in [tables/](tables/). Two other pictures of the same numbers: [columns](cards/1_COLUMNS.png), [seven studies](cards/3_SEVEN_STUDIES.png).

## How to check
```
python3 build/build.py --check
```

It reads the saved reports again, makes the tables again, compares them, and counts each main number a second way. `python3 build/build.py` draws the cards. It needs Python 3, Pillow and pdftotext.

By hand: open the report NCJ 305022, page 1 (median of nine, 4.2 million) and figure 4 (4.6% at 1 arrest, 4.6% at 31 or more).

## What speaks against a big reading
See [LIMITS.md](LIMITS.md). The main point: this is about people sent to prison in a year. The people inside on one day have shorter records.
