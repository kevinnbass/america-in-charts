# 22,571 foreign criminals facing deportation from Britain are not locked up

At the end of September 2026 the Home Office counted 22,571 foreign offenders subject to deportation or removal who were living in the community. In September 2010 the number was 3,945, on a narrower count. In September 2022, the last date for which this table shows how long ago their sentences ended, 3,708 of 11,769 were more than five years past the end of their sentence.

![The chart](CARD.png)

| End of September | In the community | Count |
|---|---|---|
| 2010 | 3,945 | narrow |
| 2011 | 3,923 | narrow |
| 2012 | 3,980 | narrow |
| 2013 | 4,169 | narrow |
| 2014 | 4,702 | narrow |
| 2015 | 5,267 | narrow |
| 2016 | 5,884 | narrow |
| 2017 | 5,933 | narrow |
| 2018 | 6,762 | narrow |
| 2019 | 7,483 | narrow |
| 2020 | 9,987 | narrow |
| 2021 | 10,929 | narrow |
| 2022 | 11,769 | narrow |
| 2023 | 15,900 | wide |
| 2024 | 18,290 | wide |
| 2025 | 19,322 | wide |
| 2026 | 22,571 | wide |

Returned from the UK: 6,437 in 2016, 5,995 in the year to September 2026 (`tables/returns_by_year.csv`). Time since the sentence ended, March 2013 to September 2022: `tables/time_since_end_of_sentence.csv`. All 66 quarters: `tables/community_by_quarter.csv`.

## The two counts
- **Narrow (to September 2022):** cases pursued as deportation. 2010 and 2011 come from table FNO_11, 2012 on from FNO_08. The two agree in every shared quarter but September 2020 (9,987 and 9,144; the chart uses FNO_08).
- **Wide (from December 2022):** adds offenders who can't be deported but are being removed under Section 10 of the Immigration and Asylum Act 1999.

## How to check it

Python 3 with Pillow for the card, from this folder:

```sh
python3 -I build/count.py
python3 build/draw_card.py
sha256sum -c MANIFEST.sha256
```

The first reads the saved workbooks in `sources/` and writes `tables/`. The second draws the card. Addresses and fingerprints: `sources.tsv`. What it doesn't show: `LIMITS.md`.
