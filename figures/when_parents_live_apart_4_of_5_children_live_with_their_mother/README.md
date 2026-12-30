# When parents live apart, 4 of 5 children live with their mother

In 2026 the Census Bureau counted 18.5 million American children with one parent at home. 81% of them had their mother there, 19% their father.

In 1970 it was 91% and 9%. In no year since 1960 did fathers reach 20%.

![Children with one parent at home, by parent, 1960 to 2026: 91 percent with the mother in 1970, 81 percent in 2026](CARD.png)

| Year | With mother only, thousands | With father only, thousands | Mother's share | Father's share |
|---|---:|---:|---:|---:|
| 1960 | 5,105 | 724 | 88% | 12% |
| 1970 | 7,452 | 748 | 91% | 9% |
| 1993 | 15,586 | 2,286 | 87% | 13% |
| 2000 | 16,162 | 3,058 | 84% | 16% |
| 2010 | 17,283 | 2,572 | 87% | 13% |
| 2026 | 15,050 | 3,450 | 81% | 19% |

Every year: `tables/1_children_by_parent_1960_2026.tsv`.

## A second count: the parents
Every second year the Census Bureau counts parents who have children under 21 at home while the other parent lives elsewhere. Mothers were 84% of them in 1993 and 78% in 2022. Fathers rose from 2.2 million to 3.0 million (`tables/2_custodial_parents_1993_2022.tsv`).

## Who decides
| Record | Number |
|---|---|
| About 1,000 divorcing families in California, filed 1984 and 1985 | 15 to 20 were decided by a judge |
| 392 custody cases in Nebraska, drawn at random, closed 2002 to 2012 | 90.3% settled before trial |
| Who filed them | mothers 69%, fathers 29% |
| What the 380 complaints with a request asked for | mother alone 66%, father alone 16%, joint 14%, other 4% |
| 372 judges with a made-up custody case | gave the mother about half a day more a week |

## Sources
- Children by parent, 1960 to 2026: Census Bureau, table CH-1, November 2026: https://www2.census.gov/programs-surveys/demo/tables/families/time-series/children/ch1.xls
- The parent's marital status: tables CH-5 and CH-6 to 2014, then table C3 for 2015 to 2023: https://www2.census.gov/programs-surveys/demo/tables/families/2023/cps-2023/tabc3-all.xls
- Parents who have the children, 1993 to 2022: Census Bureau, report P60-285, August 2025, appendix table 1: https://www2.census.gov/library/publications/2025/demo/p60-285.pdf
- Shared custody after divorce: Meyer, Carlson and Alam, Demographic Research 46, article 38, 2022: https://www.demographic-research.org/volumes/vol46/38/46-38.pdf
- Judges in California: interview with Robert Mnookin, Association of Family and Conciliation Courts, March 2017: https://www.afccnet.org/Portals/0/eNews/2017_March.pdf
- Nebraska: Custody Court File Research Study, December 31, 2013, pages 22, 24 and 36: https://supremecourt.nebraska.gov/sites/default/files/2002-2012-custody-court-file-research-study.pdf
- The experiment with judges: University of Illinois, April 19, 2018: https://news.illinois.edu/study-judges-as-susceptible-to-gender-bias-as-laypeople-and-sometimes-more-so/
- Law degrees: Digest table 324.40, https://nces.ed.gov/programs/digest/d22/tables/dt22_324.40.asp and the IPEDS file for 2024, https://nces.ed.gov/ipeds/datacenter/data/C2024_A.zip

All addresses with days and checksums: `sources.tsv`.

## How to check
```
python3 build/count.py --check
python3 build/count.py --papers FOLDER
sha256sum -c MANIFEST.sha256
```
The first tests the numbers on this page. The second makes the tables again from the sources, saved in FOLDER under the names in `sources.tsv` (needs xlrd and pdftotext). `python3 build/draw.py` draws the card (needs Pillow).

By hand: open table CH-1 and divide "Mother only" by "One parent, total" in the rows 1970 (revised) and 2026.

## What speaks against a big reading
- The father's share has doubled since 1970.
- Shared custody has grown. It followed 13% of divorces before 1985 and 34% of those from 2010 to 2014. In Wisconsin it was 12% of the divorces filed in 1989 and 50% of those filed in 2010. The Census table puts each child in one home only.
- Most of these children don't come from a divorce. Of the custodial mothers in 2022, 43% had never married and 26% were divorced.
- Few cases go to a judge, and most requests were for the mother. That doesn't show what fathers wanted: some may not have asked because they expected to lose.
- The experiment used an invented case. It shows a lean, not how many real cases it changed.

More: [LIMITS.md](LIMITS.md).
