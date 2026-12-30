# Federal law orders eight health offices for women and none for men

Men in the United States die five years younger than women: 76.8 years against 81.8 in 2025. The U.S. Code orders eight offices for women's health. It orders none for men. One law allows an office, for American Indian men, and it says "may."

![Top: years that women outlive men, 2.0 in 1900, 7.8 in 1979, 5.0 in 2025. Bottom: health offices that federal law orders, eight for women since 2021, none for men](CARD.png)

| Year | Men | Women | Gap in years |
|---|---:|---:|---:|
| 1900 | 46.3 | 48.3 | 2.0 |
| 1979 | 70.0 | 77.8 | 7.8 |
| 2010 | 76.2 | 81.0 | 4.8 |
| 2021 | 73.5 | 79.3 | 5.8 |
| 2024 | 76.5 | 81.4 | 4.9 |
| 2025 | 76.8 | 81.8 | 5.0 |

Life expectancy at birth. Every year: `tables/1_life_expectancy_1900_2025.tsv`.

## The offices in the law

| Law of | Office | Section | The law's words | Seen at work in 2026? |
|---|---|---|---|---|
| 1992 | Indian Health Service, Office of Indian Women's Health | 25 U.S.C. 1621v(b) | "shall establish" | not settled |
| 1993 | National Institutes of Health, Office of Research on Women's Health | 42 U.S.C. 287d | "There is established" | yes: at least $106,480,000 for 2026, and named in the order of October 19, 2026 |
| 2010 | Health Department, Office on Women's Health | 42 U.S.C. 237a | "There is established" | yes: a study of its own on April 24, 2026 |
| 2010 | Centers for Disease Control and Prevention, Office of Women's Health | 42 U.S.C. 242s | "There is established" | not settled |
| 2010 | Agency for Healthcare Research and Quality, Office of Women's Health and Gender-Based Research | 42 U.S.C. 299b-24a | "There is established" | not settled |
| 2010 | Health Resources and Services Administration, Office of Women's Health | 42 U.S.C. 914 | "shall establish" | not settled |
| 2010 | Food and Drug Administration, Office of Women's Health | 21 U.S.C. 399b | "There is established" | yes: its page was current on December 29, 2026 |
| 2021 | Veterans Affairs, Office of Women's Health | 38 U.S.C. 7310 | "shall establish and operate" | its page is up, last updated September 12, 2025 |
| 2010 | Indian Health Service, Office of Indian Men's Health | 25 U.S.C. 1621v(a) | "may establish" | not settled |

We searched all 60,496 sections of the Code as of December 17, 2026 for offices of women's or men's health. These nine are all there are. All eight women's sections are still in force.

## The bills

Since 2000 members of Congress have filed 17 bills that order an Office of Men's Health in the Health Department. None became law. One had a hearing, in a House subcommittee on June 27, 2001. The newest is S. 5113 of July 23, 2026. All 17: `tables/3_bills_for_an_office_of_mens_health.tsv`.

## What speaks against a big reading
- The gap shrank while the women's offices were founded: 7.8 years in 1979, 6.8 in 1992, 4.8 in 2010. Nothing here shows that an office lengthens or shortens a life.
- An office in the law isn't an office with staff. In May 2025 Health Secretary Kennedy counted nine women's health offices in his department and said he wanted to consolidate them.
- Women's offices had a reason. The law of 1993 that made the NIH office also ordered that women be included in clinical research (42 U.S.C. 289a-2).
- The Indian Health Service law of 2010 does name a men's health office. We count it as allowed, not ordered.
- Biology has a part. Among nuns and monks in Bavaria the women's edge was at most one year, counted from young adulthood.

More: [LIMITS.md](LIMITS.md).

## Sources
- The U.S. Code as of December 17, 2026: https://uscode.house.gov/download/releasepoints/us/pl/119/162not155/xml_uscAll@119-162not155.zip
- Life expectancy 1900 to 2018: https://data.cdc.gov/resource/w9j2-ggv5.csv
- Life expectancy 2019 to 2024: CDC life tables, https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Publications/NVSR/
- Life expectancy 2025, from two reports on the CDC's Data Brief 581: https://www.fox5ny.com/news/living-longer-us-life-expectancy-hit-another-record-high-last-year
- Nuns and monks: https://ideas.repec.org/a/bla/popdev/v29y2003i4p647-676.html
- The order of October 19, 2026: https://www.govinfo.gov/content/pkg/FR-2026-10-22/pdf/2026-21666.pdf
- Money for the NIH office in 2026, Public Law 119-75: https://www.govinfo.gov/content/pkg/PLAW-119publ75/html/PLAW-119publ75.htm
- Kennedy in the Senate, May 2025: https://www.marshall.senate.gov/newsroom/press-releases/secretary-kennedy-to-senator-marshall-during-help-committee-hearing-were-going-to-make-hhs-accountable-to-the-american-people/

All addresses with days and checksums: `sources.tsv`.

## How to check
```
python3 build/count.py --check
python3 build/count.py --papers FOLDER
sha256sum -c MANIFEST.sha256
```
The first makes the tables again and tests the numbers on this page. The second counts again from the raw files, the whole Code among them. `python3 build/draw.py` draws the card (needs Pillow).

By hand: open 25 U.S.C. 1621v and read (a)(1) and (b).
