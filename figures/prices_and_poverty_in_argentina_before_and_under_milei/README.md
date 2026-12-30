# Prices and poverty in Argentina, before and under Milei

In November 2023, the last full month before Javier Milei took office, prices in Argentina rose 12.8%. In November 2026 they rose 1.5%. The official poverty rate was 41.7% in the second half of 2023, 52.9% in the first half of 2024 and 32.3% in the first half of 2026.

![Argentina: the rise of prices month by month from 2017 to November 2026, 12.8% in November 2023 and 1.5% in November 2026, and the official poverty rate for every half-year since 2016.](CARD.png)

## The numbers

- [poverty_half_years.tsv](proof/poverty_half_years.tsv): the official poverty rate for every half-year since 2016
- [prices_monthly.tsv](proof/prices_monthly.tsv): the price index for every month since December 2016, with its change on the month and on the year

## What this page does not show

- The poverty rate covers 31 urban areas with 30.1 million people, not the whole country. The first half of 2026 is provisional.
- The half-year of 41.7% has Milei's first three weeks in it. The half-year before had 40.1%.
- Poverty went up again from 28.2% in the second half of 2025 to 32.3% in the first half of 2026.
- The Catholic University's own survey puts poverty higher: 43.4% in the third quarter of 2026, against 44.7% in the third quarter of 2023.
- In 2016 to 2018 poverty was lower than today, and months with a price rise as low as 1.5% were normal in 2017.
- The series of prices begins in December 2016.
- No source here says why prices slowed down.

The same as a file: [LIMITS.md](LIMITS.md)

## Sources

- INDEC, consumer price index, monthly: https://www.indec.gob.ar/ftp/cuadros/economia/serie_ipc_divisiones.csv
- INDEC, poverty in 31 urban areas, every half-year: https://www.indec.gob.ar/ftp/cuadros/sociedad/cuadros_informe_pobreza_09_26.xls

The saved files that the programs read lie in `proof/`; the full address, the day and the sha256 of each stand in [sources.tsv](sources.tsv).

## How to check it

```
python3 proof/build.py --check
sha256sum -c MANIFEST.sha256
```

The check counts every printed number again from the saved files, some a second way, with controls that must fail. `proof/build.py` without `--check` makes tables and card anew (Python 3 with Pillow and xlrd).
