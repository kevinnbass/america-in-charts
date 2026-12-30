# In 1923 half of new prisoners had already been locked up before

Of the people sent to prison in the first half of 1923 whose past was known, 50.5% had already been in a jail, a workhouse, a prison or a reform school. The past of 73% was known: 14,018 of 19,083 people.

I found 20 national counts from 1923 to 2016 that ask about this. In 16 of them, most had been locked up before.

![Percent of prisoners locked up before, 20 official counts from 1923 to 2016. 1923: 50.5 percent. Lowest 43 percent in 1927, highest 79 percent in 2016, when the questions were new](CARD.png)

## People being sent to prison
| Year | Locked up before | Who | Source |
|---|---:|---|---|
| 1923 | 50.5% | first six months, those whose past was known | Best 1930, page 279; 1986 report, table 3-29 |
| 1926 | 44% | state and federal | 1986 report, table 3-29 |
| 1927 | 43% | state and federal | same |
| 1928 | 56% | state and federal | same |
| 1929 | 60% | state and federal | same |
| 1930 | 54% | state and federal | same |
| 1932 | 53% | state and federal | same |
| 1933 | 52% | state and federal | same |
| 1934 | 57% | state and federal | same |
| 1935 | 54% | state and federal | same |
| 1936 | 56% | state and federal | same |
| 1937 | 49% | men only | same |
| 1938 | 49% | men only | same |
| 1979 | 61% (61.3) | men only, state prisons, an estimate | Examining Recidivism, figure 2 |

1923 to 1938 come from prison records. 1979 is estimated from interviews with men inside that year.

## People inside state prison on one day, from interviews
| Year | Locked up before | Source |
|---|---:|---|
| 1974 | 64% | Prisons and Prisoners, page 2 |
| 1979 | 64% (63.9) | same |
| 1986 | 62% (61.9) | Profile of State Prison Inmates, 1986, table 4 |
| 1991 | 60% (59.6) | Comparing Federal and State Prison Inmates, 1991, table 7 |
| 2004 | 54% (54.2) | Parents in Prison and Their Minor Children, appendix table 17 |
| 2016 | 79% (79.2) | Profile of Prison Inmates, 2016, table 6, new questions |

**These are two different crowds. Don't join them to one line.**

## Sources
- Harry Best, "Crime and the Criminal Law in the United States", 1930, with the Census Bureau's tables for 1923: https://archive.org/details/crimecriminallaw00best
- Bureau of Justice Statistics, "Historical Corrections Statistics in the United States, 1850-1984", December 1986 (the "1986 report"): https://bjs.ojp.gov/content/pub/pdf/hcsus5084.pdf
- "Examining Recidivism", February 1985: https://www.ojp.gov/pdffiles1/Digitization/96501NCJRS.pdf
- "Prisons and Prisoners", January 1982: https://www.ojp.gov/pdffiles1/Digitization/80697NCJRS.pdf
- "Profile of State Prison Inmates, 1986": https://www.ojp.gov/pdffiles1/Digitization/109926NCJRS.pdf
- "Comparing Federal and State Prison Inmates, 1991": https://bjs.ojp.gov/content/pub/pdf/cfspi91.pdf
- "Parents in Prison and Their Minor Children", August 2008: https://bjs.ojp.gov/content/pub/pdf/pptmc.pdf
- "Profile of Prison Inmates, 2016", December 2021: https://bjs.ojp.gov/content/pub/pdf/ppi16.pdf

Every file with its address, day and checksum: `sources.tsv`.

## How to check
```
python3 build/build.py --check
sha256sum -c MANIFEST.sha256
```

It makes the tables again, compares them and counts the main numbers a second way. It needs Python 3, Pillow and pdftotext. `python3 build/build.py` draws the card.

The old tables are scans, read by eye. To see them yourself, open `sources/best_1930_p279.jpg` and `sources/cahalan_p62_table_3-29.png`. The 1986 report itself is not on this page, only the passage used (`sources/cahalan_1986_ncj102529_extract.txt`); its address and checksum stand in `sources.tsv`.

## What speaks against a big reading
- The counts don't say why people come back. They fit "prison fails" as well as "they got out too soon".
- People who keep coming back are counted each time. So a count at the gate shows more repeaters than there are among everybody ever locked up. The Bureau's report of 1985 estimates that nearly 49% of state prisoners return to prison within 20 years of release.
- There's no steady rise. Among people inside state prisons the share fell from 64% in 1974 to 54% in 2004. The 79% of 2016 comes from new questions, and the report itself warns against comparing it with older surveys (page 26).
- For 1923 the past of 27% wasn't known. If all of them were first-timers, the share is 37%. If none was, it's 64%.
- "Locked up" isn't "in prison". In 1923, 19.2 of the 50.5 points were jail or workhouse only.
- Four of the 20 counts are under half: 1926 (44%), 1927 (43%), and men in 1937 and 1938 (49%).

More: [LIMITS.md](LIMITS.md).
