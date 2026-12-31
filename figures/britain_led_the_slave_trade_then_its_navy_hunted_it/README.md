# Britain led the slave trade of the 1700s, then its navy hunted it

British ships carried off about 2,545,293 Africans from 1701 to 1800, more than the ships of any other flag. Parliament banned the trade in 1807, and from 1811 on the estimate for British ships is zero. Ships under other flags carried off another 3,195,608 people from 1808 to 1866. British forces seized 1,596 of the 1,994 slave ships that any country caught.

![The card](CARD.png)

## The table: Africans put on slave ships, by flag

| Years | Britain | France | Netherlands | United States | Denmark and Baltic | Spain and Uruguay | Portugal and Brazil | all |
|---|---|---|---|---|---|---|---|---|
| 1701 to 1710 | 151,890 | 27,195 | 35,589 | 120 | 4,316 | 0 | 175,140 | 394,251 |
| 1711 to 1720 | 167,417 | 60,279 | 22,466 | 2,020 | 652 | 0 | 199,928 | 452,762 |
| 1721 to 1730 | 226,173 | 74,355 | 31,794 | 5,365 | 1,563 | 0 | 206,932 | 546,183 |
| 1731 to 1740 | 243,925 | 100,730 | 29,458 | 17,507 | 1,178 | 0 | 201,173 | 593,972 |
| 1741 to 1750 | 175,235 | 117,475 | 37,607 | 12,273 | 2,915 | 0 | 217,888 | 563,393 |
| 1751 to 1760 | 255,345 | 99,128 | 41,044 | 23,066 | 8,148 | 284 | 215,632 | 642,646 |
| 1761 to 1770 | 360,786 | 138,214 | 59,797 | 37,448 | 6,108 | 3,955 | 211,040 | 817,347 |
| 1771 to 1780 | 301,320 | 164,757 | 47,712 | 24,838 | 6,541 | 0 | 209,111 | 754,279 |
| 1781 to 1790 | 277,274 | 283,894 | 16,772 | 16,330 | 18,307 | 510 | 254,931 | 868,020 |
| 1791 to 1800 | 385,927 | 72,986 | 7,775 | 50,353 | 17,594 | 5,906 | 307,878 | 848,419 |
| 1801 to 1810 | 283,940 | 10,944 | 1,604 | 103,927 | 16,316 | 13,419 | 393,389 | 823,539 |
| 1811 to 1820 | 0 | 38,733 | 734 | 5,276 | 0 | 124,236 | 516,855 | 685,833 |
| 1821 to 1830 | 0 | 152,590 | 686 | 2,197 | 0 | 105,847 | 594,419 | 855,739 |
| 1831 to 1840 | 0 | 1,609 | 0 | 0 | 0 | 245,850 | 438,827 | 686,286 |
| 1841 to 1850 | 0 | 0 | 0 | 0 | 0 | 79,465 | 517,074 | 596,539 |
| 1851 to 1860 | 0 | 0 | 0 | 476 | 0 | 161,632 | 9,309 | 171,417 |
| 1861 to 1866 | 0 | 0 | 0 | 0 | 0 | 54,192 | 0 | 54,192 |

Portuguese and Brazilian ships are one column in the source, and so are Spanish and Uruguayan. All years: `tables/by_year_1701_1866.csv`.

## How to check it

Python 3 with openpyxl and Pillow, from this folder:

```sh
python3 -I build/count.py
python3 -I build/draw.py
sha256sum -c MANIFEST.sha256
```

The first reads the scholars' workbook (`build/source/est2010.xlsx`) and writes the tables. The second draws the card from the table. `tables/checks.txt` holds the second counts: the flags against the workbook's total, the yearly rows against its five-year rows, and both against the 25-year table on slavevoyages.org.

The papers, with address, day and sha256, are in `sources.tsv`. What the numbers do not show is in `LIMITS.md`.
