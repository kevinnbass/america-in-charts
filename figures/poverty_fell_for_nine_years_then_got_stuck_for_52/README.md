# Poverty fell fast in the nine years after 1964. Then it got stuck for 52

The claim that poverty is "almost identical to where Lyndon Johnson found it in 1964" is false: 19.0% then, 10.2% in 2025, the lowest of all 67 years in the table. Most of the fall came by 1973, when it was 11.1%.

"Poverty has declined by more than one-third since 1967" is true when the government's help is counted: 25.8% to 16.0% in 2012. Without that help it went from 27.0% to 28.7%.

![Americans in poverty by the Census count, 1959 to 2025: 19 percent in 1964, 11.1 in 1973, 10.2 in 2025. Below, federal spending on Medicaid, food stamps and the like after inflation](CARD.png)

| Year | In poverty, Census count | Medicaid and other means-tested entitlements, billions of 2017 dollars |
|---|---:|---:|
| 1959 | 22.4% | |
| 1964 | 19.0% | 30.7 |
| 1973 | 11.1% | 76.6 |
| 2000 | 11.3% | 316.6 |
| 2012 | 15.0% | 565.0 |
| 2025 | 10.2% | 936.5 |

From 1973 to 2025 the spending rose 12.2 times, 7.5 times per person. Every year: `tables/poverty_and_spending.tsv`.

## Sources
- The claim: https://x.com/handre/status/2096620186329571710
- Census Bureau, Historical Poverty Table 2: https://www2.census.gov/programs-surveys/cps/tables/time-series/historical-poverty-people/hstpov2.xlsx
- Council of Economic Advisers, "The War on Poverty 50 Years Later", January 2014: https://obamawhitehouse.archives.gov/sites/default/files/docs/50th_anniversary_cea_report_-_final_post_embargo.pdf
- Office of Management and Budget, Historical Table 8.2: https://www.whitehouse.gov/wp-content/uploads/2026/04/hist08z2_fy2027.xlsx
- What its categories hold: https://www.whitehouse.gov/wp-content/uploads/2026/04/hist_intro_fy2027.pdf
- Lyndon B. Johnson, State of the Union, January 8, 1964: https://www.lbjlibrary.org/object/text/annual-message-congress-state-union-01-08-1964

## How to check
```
python3 build/build.py --check
sha256sum -c MANIFEST.sha256
```

It makes the table again from the saved files, works out the rates from the head counts and looks for the quotations. It needs Python 3 and pdftotext. `python3 build/build.py` draws the card (needs Pillow).

To see it yourself, open the report of January 2014, pages 2 and 3.

## What speaks against a big reading
- The Census count leaves out food stamps, Medicaid and tax credits. Most of the spending on the card can't show up in it.
- Poverty was already falling before 1964, from 22.4% in 1959.
- The number without help includes retirees on Social Security. The report itself names "inequality, wage stagnation, and a declining minimum wage" as reasons (page 3).
- "Stuck" is the Census count. By the measure with the help in it, poverty "continued to fall after the early 1970s", says the report (page 20).
- None of this says what poverty would have been without the programs.

More: [LIMITS.md](LIMITS.md).
