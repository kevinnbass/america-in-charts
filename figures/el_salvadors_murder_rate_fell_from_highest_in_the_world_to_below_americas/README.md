# El Salvador's murder rate fell from the highest in the world to below America's in eight years

In 2015, El Salvador had 107.6 murders for every 100,000 people, the highest of the 134 countries and territories with a United Nations figure for that year and 22 times America's 4.9. In 2023 it had 5.1 and America 5.8. In 2024 El Salvador was down to 3.3; the UN has no American figure for that year yet.

![Murders a year for every 100,000 people in El Salvador and America, 1994 to 2024. El Salvador stands at 108 in 2015, the highest in the world, and at 5.1 in 2023, below America's 5.8.](CARD.png)

## The numbers

- [every_country_2015_and_2023.tsv](proof/every_country_2015_and_2023.tsv): every country and territory with a UN figure for 2015 or 2023, with its rate and its place
- [murder_rates_1994_2024.tsv](proof/murder_rates_1994_2024.tsv): the two lines of the card: both countries' murder rates for every year from 1994 to 2024, with the number of victims from 2003 on

## What this page does not show

- Most of the fall came before the mass arrests that began in March 2022: 88% of the drop from 2015 to 2023 was done by 2021. The rate had already halved by 2018, from 107.6 to 53.8, before Nayib Bukele took office in June 2019. The numbers don't say what caused the fall.
- In 2023 the two countries were close: 5.09 against 5.76. A rights group, Socorro Jurídico Humanitario, counts at least 458 deaths in prison since the state of emergency began in March 2022, and the UN's figures don't show whether any of them are included. Spread evenly and all added as murders, they would put El Salvador at about 7 in 2023, above America, and at about 5.3 in 2024, below America's 2023 rate.
- Since July 2019 El Salvador's government leaves out of its count alleged gang members reported killed by police in confrontations. Human Rights Watch says that such changes and the limits on public crime data "make it hard to assess the accuracy of official claims" about the fall.
- The UN's figures come mostly from national authorities. For El Salvador they are higher than the government's own: 321 murders against 154 in 2023, and 209 against 114 in 2024.
- 2023 is the only year with a figure for both countries in which El Salvador is lower. In 2022 it was still higher, 7.9 against 6.5. The World Bank's copy of the series ends in 2022 for El Salvador and so doesn't show the change.
- "Highest in the world" means the highest of the 134 countries and territories with a figure for 2015. Some have none for that year, among them Syria, Iraq, Yemen and South Sudan.
- "Murder" here is the UN's intentional homicide: every unlawful killing meant to cause death or serious injury. It takes in voluntary manslaughter, too. It says nothing about other crimes.
- 2015 was a peak. The rate was 40.9 in 2013, and higher than in 2015 from 1994 to 1997.
- The price of the crackdown isn't in these numbers. Human Rights Watch puts 1.9% of the country's people in detention.

The same as a file: [LIMITS.md](LIMITS.md)

## Sources

- UN Office on Drugs and Crime, victims of intentional homicide, rates and counts, 2003 to 2024: https://data.unodc.org/datareport/hom-victim
- UN Office on Drugs and Crime, what the figures count and where they come from, July 2026: https://data.unodc.org/sites/dataportal.unodc.org/files/2026-07/metadata_intentional_homicide.pdf
- World Bank, intentional homicides, its copy of the UN series, for 1994 to 2002 and the second count: https://api.worldbank.org/v2/country/SLV;USA;HND;GTM/indicator/VC.IHR.PSRC.P5?format=json&per_page=500
- World Bank, the same for all countries: https://api.worldbank.org/v2/country/all/indicator/VC.IHR.PSRC.P5?format=json&per_page=20000
- World Bank, population, for the second count: https://api.worldbank.org/v2/country/SLV;USA/indicator/SP.POP.TOTL?format=json&per_page=200
- Human Rights Watch, World Report 2020, El Salvador (Bukele took office in June 2019): https://www.hrw.org/world-report/2020/country-chapters/el-salvador
- Human Rights Watch, World Report 2023, El Salvador (the arrests since March 2022, the change in the count): https://www.hrw.org/world-report/2023/country-chapters/el-salvador
- Human Rights Watch, World Report 2026, El Salvador (deaths in custody, detention, the limits on crime data): https://www.hrw.org/world-report/2026/country-chapters/el-salvador
- Diario El Mundo, Jan. 5, 2026, the government's own count for every year from 2017 to 2025: https://diario.elmundo.sv/nacionales/seguridad-oficializa-82-homicidios-durante-el-2025

The saved files that the programs read lie in `proof/`; the full address, the day and the sha256 of each stand in [sources.tsv](sources.tsv).

## How to check it

```
python3 proof/make.py --check
sha256sum -c MANIFEST.sha256
```

The check counts every printed number again from the saved files, some a second way, with controls that must fail. `proof/make.py` without `--check` makes tables and card anew (Python 3 with Pillow that reads woff2 fonts; the check alone needs only the standard library).
