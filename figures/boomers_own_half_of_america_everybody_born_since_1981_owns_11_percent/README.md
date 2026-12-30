# Boomers own half of America. Everybody born since 1981 owns 11%

The Federal Reserve estimates every quarter what each generation of American households owns, minus what it owes. In the third quarter of 2026 the boomers had half of it and everybody born since 1981 had 11%. In 1989, when the oldest boomer was 43, the boomers and everybody younger had 20%.

![Share of household wealth by generation, every quarter since 1989, from the Federal Reserve: boomers about half in 2026, everybody born since 1981 11%.](CARD.png)

## The numbers

- [1_generations.tsv](proof/tables/1_generations.tsv): every quarter since 1989: each generation's share of wealth, of households and of stocks
- [2_ages.tsv](proof/tables/2_ages.tsv): the same by age
- [3_median_by_age.tsv](proof/tables/3_median_by_age.tsv): the median wealth of a household by age, from the Survey of Consumer Finances

## What this page does not show

- These are estimates. The Fed spreads the national totals over the generations with a survey held every three years; the quarters after the third of 2025 are projected. In that quarter, the last one tied to a survey, boomers had 49.8% and those born since 1981 10.7%.
- A household belongs to the generation of the person it is named for. Young adults who live with their parents count in the parents' household.
- Wealth is houses, cars, stocks, businesses and pension rights minus debts. Social Security isn't in it.
- It is a share, not dollars. In dollars, after inflation, the young households of today have more than young boomer households had in 1989.
- Boomers and everybody younger were almost half of all households in 1989; those born since 1981 are more than a third now. That explains a part of the gap.
- "Stocks and funds" is the Fed's line for corporate equities and mutual fund shares, without what is held in 401(k)-style plans.

The same as a file: [LIMITS.md](LIMITS.md)

## Sources

- Federal Reserve, Distributional Financial Accounts, Dec. 18, 2026: https://www.federalreserve.gov/releases/z1/dataviz/download/zips/dfa.zip
- Federal Reserve, Survey of Consumer Finances 2025, historical tables: https://www.federalreserve.gov/econres/files/scf2025_tables_public_real_historical.xlsx
- Ben S. Bernanke, "Aiding the Economy: What the Fed Did and Why", Nov. 5, 2010: https://www.federalreserve.gov/newsevents/other/o_bernanke20101105a.htm

The saved files that the programs read lie in `proof/`; the full address, the day and the sha256 of each stand in [sources.tsv](sources.tsv).

## How to check it

```
python3 proof/make.py --check
sha256sum -c MANIFEST.sha256
```

The check counts every printed number again from the saved files, some a second way, with controls that must fail. `proof/make.py` without `--check` makes tables and card anew (Python 3 with Pillow).
