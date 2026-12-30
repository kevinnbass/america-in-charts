# A justice said 60 percent. The lawyer for the ban said 24

At the Supreme Court on December 2, 2026 (No. 25-238), Justice Sotomayor said AR-15s are "60 percent, in -- in modern times, of the weapon used to kill -- to do mass shootings" (page 28). Elizabeth Prelogar, defending the bans, said "about 24 percent of all mass shootings. That's four-plus people who are killed" (page 130).

In the FBI's murder tables, hands, fists and feet killed more people than rifles of every kind in each of the 14 years from 2006 to 2019.

![60 percent, said a justice; 24 percent, said the lawyer for the bans. Below, people murdered with knives, with hands, fists and feet, and with rifles, 2006 to 2019](CARD.png)

| Murder victims, 2006 to 2019 | People | Share of all |
|---|---:|---:|
| All murders in the tables | 193,821 | 100% |
| Handguns | 91,724 | 47.3% |
| Knives | 23,201 | 12.0% |
| Hands, fists, feet | 10,322 | 5.3% |
| Rifles of every kind | 4,725 | 2.4% |
| Gun, type unknown | 30,644 | 15.8% |

Year by year: `tables/murders_by_weapon.tsv`.

## Sources
- Supreme Court, transcript, Nos. 25-238 and 25-566: https://www.supremecourt.gov/oral_arguments/argument_transcripts/2026/25-238_jiek.pdf
- FBI, Expanded Homicide Data Table 8, 2006 to 2010: https://ucr.fbi.gov/crime-in-the-u.s/2010/crime-in-the-u.s.-2010/tables/10shrtbl08.xls
- 2010 to 2014: https://ucr.fbi.gov/crime-in-the-u.s/2014/crime-in-the-u.s.-2014/tables/expanded-homicide-data/expanded_homicide_data_table_8_murder_victims_by_weapon_2010-2014.xls
- 2015 to 2019: https://ucr.fbi.gov/crime-in-the-u.s/2019/crime-in-the-u.s.-2019/tables/expanded-homicide-data-table-8.xls

## How to check
```
python3 build/build.py --check
sha256sum -c MANIFEST.sha256
```

It makes the table again from the saved FBI pages, adds it up a second way and looks for the quotations in the transcript. It needs Python 3 and pdftotext. `python3 build/build.py` draws the card (needs Pillow).

To see it yourself, open the transcript at page 28, lines 21 to 24, and page 130, lines 1 to 17.

## What speaks against a big reading
- The justice named no source for the 60 percent and no way of counting. The same number stands in two briefs for the bans: assault weapons of every kind, in mass public shootings of the 2020s ([page 23](https://www.supremecourt.gov/DocketPDF/25/25-238/431001/20261028153813412_261028a%20AC%20for%20efiling.pdf), [pages 12 and 19](https://www.supremecourt.gov/DocketPDF/25/25-238/431068/20261028170537082_25-238%20%2025-566%20consol%20Amicus%20Brief.pdf)). The lawyer counts four or more killed. This page sets the two numbers side by side and doesn't check either.
- The same lawyer put the share at 50% when six or more are killed, and higher in the largest shootings.
- And said that these rifles are 4 to 5 percent of firearms, so 24% is far above their share of guns.
- After 2019: the FBI's table for 2020 to 2024, read in [a copy posted by Gun Owners of America](https://www.gunowners.org/wp-content/uploads/FBI_UCR_Expanded_Homicide_Data_Table_8_Murder_Victims_by_Weapon_2020-2024-1.pdf), has fists ahead of rifles in all five years as counted, 3,441 against 2,458. The gun type is unknown in 38% of those gun murders. Split like the known ones, rifles come out ahead in all five years.
- "Rifles" in the FBI table is every rifle. It has no line for AR-15s.

More: [LIMITS.md](LIMITS.md).
