# Three governments wanted more births. In all three, births rose and then fell again

**Hungary went from 1.25 children per woman in 2010 to 1.61 in 2021 and back to 1.31 in 2025. Iran went from 1.74 in 2009 to 2.05 in 2016 and 1.70 in 2023. Romania banned most abortions in 1966: births went from 273,678 to 527,764 in one year, to 321,498 in 1983, and to 275,275 in 1991, two years after the ban ended.**

![Hungary, children per woman: 1.25 in 2010, 1.61 in 2021, 1.31 in 2025; the goal set for 2030 was 2.1](CARD.png)

"Children per woman" is the total fertility rate: the number of children a woman would have if she lived her life at the rates of that one year.

| Hungary | 2007 | 2010 | 2015 | 2021 | 2023 | 2025 |
|---|---|---|---|---|---|---|
| Children per woman | 1.31 | 1.25 | 1.45 | 1.61 | 1.51 | 1.31 |
| Live births | 97,613 | 90,335 | 91,690 | 93,039 | 85,225 | 72,017 |

January to November 2026, preliminary: 63,723 births and 1.28 children per woman, against 65,992 and 1.31 in the same months of 2025.

![Romania, live births a year from 1960 to 1991: 273,678 in 1966, 527,764 in 1967, 321,498 in 1983, 275,275 in 1991](CARD_2.png)

| Romania | 1966 | 1967 | 1976 | 1983 | 1987 | 1989 | 1991 |
|---|---|---|---|---|---|---|---|
| Live births | 273,678 | 527,764 | 417,353 | 321,498 | 383,199 | 369,544 | 275,275 |

1983 was the lowest year under the ban. Births rose again after it, to 383,199 in 1987, and fell once the ban was gone.

| Iran | 2009 | 2014 | 2016 | 2020 | 2021 | 2023 |
|---|---|---|---|---|---|---|
| Children per woman (UN estimate) | 1.74 | 1.98 | 2.05 | 1.70 | 1.71 | 1.70 |

## What each government did
- **Hungary:** leave, allowances, housing help, cheap loans and tax breaks for parents. In 2018 it set a goal of 2.1 children per woman by 2030.
- **Iran:** the supreme leader announced new population policies in May 2014. Free contraceptives ended for the general population, with exceptions until 2020. Most of the other policies became law only in 2021: that law added loans, leave, housing and up to 10 percent extra points in hiring exams.
- **Romania:** abortion was banned for most women, with exceptions (older than 45, more than four children, a risky pregnancy, rape or incest). Modern contraception was heavily restricted. There were mandatory gynecological exams, extra income tax for married couples without a child after two years (unless a doctor certified infertility), and prison for self-induced abortions and for medical staff who performed illegal ones.

## The strongest facts on the other side
- **Romania stayed at or above replacement for 16 straight years, 1967 to 1982,** and again from 1984 to 1989: 22 of the 23 years under the ban. That was force.
- **Elsewhere the higher level lasted ten years or more.** In France, Australia and Russia, births and children per woman were above the starting year in all ten years after a new benefit. None of the three reached replacement in those years.

| Country, new benefit | Year before | Tenth year | 2023 |
|---|---|---|---|
| France, parental allowance from the second child, 1994 | 1.66 | 1.87 | 1.64 |
| Australia, baby bonus, 2004 | 1.76 | 1.88 | 1.64 |
| Russia, maternity capital, 2007 | 1.31 | 1.77 | 1.45 |

So "it always fails" would be wrong. More in `LIMITS.md`.

## Sources
- Hungarian Central Statistical Office: [births and children per woman](https://www.ksh.hu/stadat_files/nep/en/nep0006.html), [by month](https://www.ksh.hu/stadat_files/nep/en/nep0064.html), [by age](https://www.ksh.hu/stadat_files/nep/en/nep0008.html), [cash benefits](https://www.ksh.hu/stadat_files/szo/en/szo0005.html), [release of December 18, 2026](https://www.ksh.hu/en/first-releases/nep/enep2611.html)
- Eurostat, live births, table demo_gind
- United Nations, World Population Prospects 2024: https://population.un.org/wpp/
- Hungary's measures and goal: Berde and Drabancz, 2022, https://doi.org/10.3389/fsoc.2022.1009115
- Iran's policies: Asadisarvestani and Sobotka, 2023, https://doi.org/10.1080/26410397.2023.2257075
- Romania's ban: Köksal and others, 2026, https://doi.org/10.1007/s10680-026-09768-8

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` reads the saved tables again and stops on any changed number. `python3 build/draw.py` draws the cards (needs Pillow).
