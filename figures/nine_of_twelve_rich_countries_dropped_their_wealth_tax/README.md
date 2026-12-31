# Nine of twelve rich countries have dropped their yearly tax on wealth

In 1990 twelve members of the OECD taxed people's net wealth every year. By 2026 nine of them had dropped the tax. Norway, Spain and Switzerland still have it.

In 2025 the tax brought Spain 0.4% of all its taxes, Norway 1.6% and Switzerland 4.2%.

![Lines for twelve countries from 1990 to 2026: nine end between 1994 and 2018, three run on](CARD.png)

| Country | Dropped it in | What happened since |
|---|---:|---|
| Austria | 1994 | |
| Denmark | 1997 | |
| Germany | 1997 | The constitutional court ruled in 1995 that it treated assets unequally. The law still stands and isn't collected. |
| Netherlands | 2001 | Replaced by an income tax on an assumed return on wealth |
| Finland | 2006 | |
| Iceland | 2006 | Back for the years 2010 to 2014 |
| Luxembourg | 2006 | Companies still pay one |
| Sweden | 2007 | |
| France | 2018 | Replaced by a tax on real estate from 1.3 million euros |
| Norway | still has it | |
| Spain | still has it | Cut to zero in 2008, back in 2011 |
| Switzerland | still has it | Charged by the cantons and towns |

The number in each year: `tables/2_count_by_year_1990_2026.tsv`.

## What it brought in

| Country | Year | Share of all taxes |
|---|---:|---:|
| Spain | 2025 | 0.4% |
| Norway | 2025 | 1.6% |
| Switzerland | 2025 | 4.2% |
| France, last year of the tax | 2017 | 0.5% |

Taxes include social security contributions. For Spain the share counts its wealth tax and its solidarity tax on large fortunes. The OECD's category 4210 also holds Spain's tax on empty homes, which isn't a tax on net wealth. All years since 1965: `tables/3_share_of_all_taxes_1965_2025.tsv`. There the column Spain is the whole category, and the last column is the two wealth taxes alone.

## Why they dropped it
The OECD lists three groups of reasons that governments gave (2018, page 17): the harm to the economy and the risk that capital leaves; narrow tax bases, avoidance and evasion, so that the tax often failed to redistribute; and concerns about high costs next to the limited revenue. In Germany the Federal Constitutional Court ruled on June 22, 1995, that real estate, valued at prices of 1964 or 1974, and other wealth, valued at current prices, couldn't be taxed at the same rate. The old law could run only to December 31, 1996, and no new one followed.

## Did the rich leave?
France counted. From 2011 to 2016 about 950 households subject to the wealth tax left in an average year, and about 370 came back. In 2016, 351,152 households were subject to the tax. The count says nothing about why somebody moved. The OECD calls the evidence that governments collected on this "anecdotal and difficult to interpret".

## Who paid in France
In 2017 the tax started at 1.3 million euros, the highest threshold for a single person in the OECD's table, and its top rate was 1.5%. A cap held a household's wealth tax and income taxes together to a share of its income. For the top 370 French tax households by wealth adjusted for family size, the estimated wealth tax in 2016 came to 0.1% or less of their total wealth.

## Sources
- The count, the years, the reasons, the starting points: OECD, The Role and Design of Net Wealth Taxes in the OECD, April 12, 2018, pages 11, 12, 15, 16, 17, 66, 76, 78, 80 and 81: https://doi.org/10.1787/9789264290303-en
- Europe in 2026: Tax Foundation, August 4, 2026: https://taxfoundation.org/data/all/eu/wealth-taxes-europe/
- The money: OECD Revenue Statistics, category 4210, 1965 to 2025: https://sdmx.oecd.org/public/rest/data/OECD.CTP.TPS,DSD_REV_OECD@DF_REV_ALL,/...T_4210+T_4200+T_4220+T_4000+T_4510+_T....A?startPeriod=1965&dimensionAtObservation=AllDimensions&format=csvfilewithlabels
- The four shares above, in a short file with Spain's "Wealth tax" and "Temporary Solidarity Tax on Large Fortunes" as rows of their own: https://sdmx.oecd.org/public/rest/data/OECD.CTP.TPS,DSD_REV_OECD@DF_REV_ALL,/ESP+NOR+CHE+FRA..S13.T_4210+_T...A?startPeriod=2017&format=csvfilewithlabels
- Germany: Federal Constitutional Court, 2 BvL 37/91, June 22, 1995 (in German): https://www.servat.unibe.ch/dfr/bv093121.html
- France: France Stratégie, final report on the reforms of capital taxes, October 2023, pages 10, 13, 116, 117, 198 and 293 (in French): https://www.strategie.gouv.fr/files/files/Publications/Rapport/fs-2023-rapport-isf-quatrieme_rapport_complet_17octobre_2.pdf
- The reasons weighed by an OECD economist: S. Perret, Why did other wealth taxes fail and is this time different?, October 30, 2020: https://www.wealthandpolicy.com/wp/EP6_PoliticsAndDesign.pdf
- Colombia: PwC, July 21, 2026. The tax applies if net wealth on January 1 exceeds the threshold: https://taxsummaries.pwc.com/colombia/individual/other-taxes

All addresses with days and checksums: `sources.tsv`.

## How to check
```
python3 build/count.py --check
python3 build/count.py --papers FOLDER
sha256sum -c MANIFEST.sha256
```

The first makes the tables again from `sources/` and compares them with the saved ones. It tests the repeal years, the list of 2026 and the main figures on France, Germany and the Netherlands against the saved passages, and that the parts of Spain's category add up. On this page it tests the title, the two paragraphs under it (each percentage with its country), the years in the first table and the shares in the second. In `ALT.txt` it tests each country with its year. The check covers this and no more. The second takes a folder with the original files, named as in `sources.tsv`, cuts the same rows and passages again and works out the shares a second way. `python3 build/draw.py` draws the card (needs Pillow).

By hand: open page 16 of the OECD report and read the paragraph above figure 1.1.

## What speaks against a big reading
- Spain brought its tax back in 2011. Since the tax year 2022 it also has a second one on fortunes from 3 million euros, from which the first is subtracted.
- Colombia, an OECD member today, has the tax, too. It wasn't a member in 1990 and isn't counted here.
- The Netherlands and France put other taxes in its place. The OECD says the Dutch one worked like a wealth tax of 1.2% from 2001 to 2016.
- These taxes started far below a billion. Plans in the United States in 2020 started at 32 and 50 million dollars. The economist of the OECD writes that a much higher start would lessen some of the problems, and that tax offices see more of the money held abroad than they used to.
- The same paper finds little evidence that the tax drove people out of their countries or cut saving, and strong evidence that it was avoided and evaded.
- In France polls found a steady majority for the tax.

More: [LIMITS.md](LIMITS.md).
