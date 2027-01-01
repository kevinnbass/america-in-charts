# Washington funded 67% of U.S. research and development. Now companies fund 75%

In 1964 Washington paid for 67% of the country's research and development, and companies paid for 31%. In 2024 it was 75% for the companies and 19% for Washington. The lines crossed in 1980.

The companies did most of the work all along: 68% in 1964, 77% in 2024. In 1964 Washington paid for 56% of what they did. In 2023 it paid for less than 5%. After inflation, Washington paid 36% less for research and development at companies in 2024 than in 1964.

Across all U.S. research and development, Washington paid nearly twice as much in 2024 as in 1964, after inflation. Companies paid 16 times as much.

![Share of all U.S. research and development spending, every tenth year from 1964 to 2024: Washington 67, 52, 45, 36, 30, 25, 19 percent; companies 31, 45, 51, 59, 63, 67, 75 percent](CARD__v2.png)

[The table behind this chart](tables/7_who_pays_every_tenth_year.tsv) · [The chart in words](ALT__v2.txt) · [What this page does not show](LIMITS.md)

2024 is an estimate. With the newest company count Washington's 19% becomes 18%, and the companies stay at 75% ([below](#the-newest-numbers)).

**Every year from 1953 to 2024:**

![Who paid for U.S. research and development, 1953 to 2024: Washington 67 percent in 1964, then 19; companies 31 percent, then 75](CARD.png)

| Year | All research and development | Paid by companies | Paid by Washington | Done by companies | Done by universities | Done in Washington's labs and centers |
|---|---:|---:|---:|---:|---:|---:|
| 1953 | $5.2 billion | 44% | 54% | 70% | 5% | 22% |
| 1964 | $19.1 billion | 31% | 67% | 68% | 7% | 22% |
| 1979 | $55.4 billion | 47% | 49% | 67% | 10% | 20% |
| 1980 | $63.2 billion | 49% | 47% | 68% | 10% | 19% |
| 2000 | $267.9 billion | 69% | 25% | 75% | 11% | 11% |
| 2023 | $937.2 billion | 75% | 18% | 78% | 11% | 8% |
| 2024 | $993.4 billion | 75% | 19% | 77% | 11% | 8% |

Every year: `tables/1_who_pays_1953_2024.tsv` and `tables/2_who_does_it_1953_2024.tsv`. After inflation: `tables/5_after_inflation.tsv`. Other funders included universities, state and local governments and nonprofits. 2023 is preliminary and 2024 an estimate of the National Science Foundation.

- **Development** is work that turns knowledge into new or better products and processes. Development accounted for 79% of U.S. research and development spending at companies in 2023.
- **Basic research** seeks new knowledge "without any particular application or use in view".
- **Washington** is the federal government. Its centers are the federally funded research and development centers, run by companies, universities or nonprofits.

## Without development

| 2023 | Companies pay | Washington pays | Companies do | Universities do |
|---|---:|---:|---:|---:|
| Basic and applied research together | 50% | 33% | 50% | 30% |
| Basic research alone | 34% | 41% | 32% | 47% |

Without development, companies paid more than Washington from 1995 to 2001 and again in every year since 2014. In basic research Washington has paid more than the companies in every year since 1953. In 2023 Washington paid for 53% of the basic research done at U.S. universities. Every year: `tables/3_who_pays_without_development.tsv` and `tables/4_basic_research.tsv`.

## The newest numbers
Two later releases came out after the table used here.
- The company survey for 2024, of October 29, 2026, counted $765 billion of work in companies with 10 or more employees. Put in place of the estimate, it makes 75% for the companies and 18% for Washington. It also lowers the companies' part of basic research: 29% of the work in 2024, not 32%. See `tables/6_2024_with_the_newest_company_count.tsv`.
- The universities reported $124.4 billion for fiscal 2025, on November 24, 2026, after $117.7 billion in fiscal 2024. The main table ends with 2024.

## Does public money push private money out?
Enrico Moretti, Claudia Steinwender and John Van Reenen studied 26 industries in 26 countries from 1987 to 2009, and French firms from 1980 to 2015. They used swings in defense research money to separate cause from coincidence. The study estimates that 10% more public funding for research and development at companies brought 5% to 6% more private funding in the same industry the next year. For individual French firms, the estimated increase was 1.2%. It is an estimate about industries and firms, and it doesn't explain the American lines above.

## Sources
All were opened on December 30, 2026.
- Table 6, who pays, and table 7, the same for basic research, the two tables behind the first chart: https://ncses.nsf.gov/pubs/nsf26313/assets/data-tables/tables/nsf26313-tab006.xlsx and https://ncses.nsf.gov/pubs/nsf26313/assets/data-tables/tables/nsf26313-tab007.xlsx
- National Science Foundation, National Patterns of R&D Resources, 2023-24 data update, NSF 26-313, tables 1 to 8: https://ncses.nsf.gov/data-collections/national-patterns/2023-2024
- The same report as one file: https://ncses.nsf.gov/pubs/nsf26313/assets/nsf26313.pdf
- The foundation's summary, NSF 26-314: https://ncses.nsf.gov/pubs/nsf26314
- Company survey for 2024, NSF 27-301: https://ncses.nsf.gov/pubs/nsf27301
- Universities in fiscal 2025, NSF 27-310: https://ncses.nsf.gov/pubs/nsf27310
- Moretti, Steinwender and Van Reenen, Review of Economics and Statistics, 2025: https://eml.berkeley.edu/~moretti/military.pdf

Every address with its day and checksum: `sources.tsv`.

## How to check
```
python3 build/count.py --check
python3 build/count.py --papers FOLDER
python3 -IB build/draw_v2.py OUT.png
sha256sum -c MANIFEST.sha256
```

The first makes the seven tables again from the saved spreadsheets. It checks the digits and percentages in the opening paragraphs and title, the words "less than 5%" and "nearly twice" there, the rows of the first table and the digits and percentages in `ALT.txt` and `ALT__v2.txt`. It doesn't read the other sections. The second compares 1,944 numbers with the printed report and looks up seven typed from the company survey and three passages of the study; FOLDER holds the PDF files under the names in `sources.tsv`. `build/draw_v2.py` draws the first chart again and compares it with `CARD__v2.png`, pixel for pixel. `python3 build/draw.py` draws the chart of every year, `CARD.png`. Both need Pillow.

By hand: open table 6, take the row 1964, and divide the column "Federal, Total" by "All funding sources": 12,765 by 19,103.

## What speaks against a big reading
- Most of the companies' work is development. In basic research universities do the most and Washington pays the most.
- Washington pays more than in 1964. After inflation it paid $78 billion then and $148 billion in 2024, in 2017 dollars. The companies went from $36 billion to $592 billion.
- Measured against the economy Washington did shrink: 1.86% of GDP in 1964, 0.63% in 2024.
- 1964 is Washington's highest year. From 1953, the first year, the fall is from 54% to 19%.
- Dollars show who pays and who does the work. They don't show whose discoveries matter more.

More: [LIMITS.md](LIMITS.md).
