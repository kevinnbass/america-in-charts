# Women were 11 percent of the applicants and got 32 percent of the first offers in electrical engineering, 2002 to 2004

**In 2002, Congress ordered a study of how universities treat women in science. The report, dated 2010, found that in all six fields it surveyed, women got a bigger share of the first job offers than of the applications. In electrical engineering it was 11 percent of the applicants and 32 percent of the first offers, in mathematics 20 and 32.**

![Six fields, women's share of the applicants and of the first offers for jobs as new professors. Electrical engineering 11 and 32 percent, civil engineering 16 and 32, mathematics 20 and 32, chemistry 18 and 29, biology 26 and 34, physics 12 and 20](CARD.png)

Jobs for new professors (tenure-track), women's share in percent:

| Field | New PhDs, 1999-2003 | Applicants | Interviews | First offers | First offers counted one by one |
|---|---|---|---|---|---|
| Electrical engineering | 12 | **11** | 19 | **32** | 23 of 73 (31.5) |
| Civil engineering | 18 | **16** | 30 | **32** | 24 of 72 (33.3) |
| Mathematics | 25 | **20** | 28 | **32** | 29 of 94 (30.9) |
| Chemistry | 32 | **18** | 25 | **29** | 37 of 119 (31.1) |
| Biology | 45 | **26** | 28 | **34** | 35 of 104 (33.7) |
| Physics | 14 | **12** | 19 | **20** | 21 of 121 (17.4) |
| All six | | about 17 | | 29 | 169 of 583 (29.0) |

The first four columns of numbers are the report's Table S-2. The last column is counted from its Table 3-6.

## What it means in plain words
The shares of applicants, interviews and offers are averages over job openings. If each first offer had been drawn from a hat with that job's applications in it, women would have got about 17 of every 100. They got 29.

## Who ordered it, and why
On October 3, 2002, the Senate's science subcommittee held the third of three hearings on women in science. Its chairman, Ron Wyden, a Democrat from Oregon, spoke of "systematic discrimination" and said: "It is time the Congress quantified and qualified the realities facing women in the sciences." He announced an amendment. Section 18(b) of the National Science Foundation Authorization Act of 2002, signed by President George W. Bush on December 19, 2002, told the foundation to arrange for a study by the National Academy of Sciences on gender differences in the careers of science and engineering faculty, hiring first on the list.

![The chairman's words of 2002 beside the finding of 2010](CARD_2.png)

The Academies' research council sent a questionnaire to 492 departments at 89 research universities. 417 answered. It asked about hiring in the academic years 2002-03 and 2003-04.

## What the report concluded
"If women apply for positions at research-intensive institutions, they have better-than-expected chances of being interviewed and receiving offers compared to male job candidates." (p. 68)

## What the White House took from it
In April 2012, the White House Council on Women and Girls published "Keeping America's Women Moving Forward". It cites the study once (p. 35, note 79), for the importance of mentors. The hiring result isn't in it. The same report says that women earned 41 percent of the PhDs in science and related fields and held 29 percent of the tenure-track jobs.

## What the other side says
- Only the strongest women may have applied. The report itself names this reason and says that the higher rates of success "do not imply favoritism" (p. 54).
- It also says that the findings suggest many departments were making an effort to raise the number of women on their faculties (p. 68).
- Women applied less often than their share of the PhDs, above all in chemistry and biology.

## What speaks against a big reading
- **These are shares, not a test with equal files.** The survey didn't measure how good the applicants were.
- **The data are from 2002 to 2004,** from big research universities and six fields only.
- **Men still got most of the offers,** 71 percent, because they sent most of the applications.
- **No woman was interviewed for 28 percent of the jobs.** With applicants like these, the report would have expected more.
- **Physics depends on the count.** The report prints 20 percent of first offers; its own list of offers gives 17.4. That is above the applicants (12) but not above the interviews (19).

A review of 2023 that gathered the research from 2000 to 2020 came to the same direction for hiring: women on the tenure track "are advantaged over men in a fourth domain (hiring)". It found bias against women in teaching ratings and salaries.

More in `LIMITS.md`.

## Sources
- The study: National Research Council, "Gender Differences at Critical Transitions in the Careers of Science, Engineering, and Mathematics Faculty", 2010. Copy used: https://spot.colorado.edu/~tooley/Gender%20Differences%20at%20Critical%20Transitions%20in%20the%20Careers%20of%20Science,%20Engineering,%20and%20Mathematics%20Faculty.pdf ; the publisher's page: https://nap.nationalacademies.org/catalog/12062
- The hearing, "Title IX and Science", October 3, 2002: https://www.govinfo.gov/content/pkg/CHRG-107shrg92452/html/CHRG-107shrg92452.htm
- The law, Public Law 107-368: https://www.govinfo.gov/content/pkg/PLAW-107publ368/html/PLAW-107publ368.htm
- The White House report, April 2012: https://www.govinfo.gov/content/pkg/GOVPUB-PREX-PURL-gpo21492/pdf/GOVPUB-PREX-PURL-gpo21492.pdf
- The review of 2023, "Exploring Gender Bias in Six Key Domains of Academic Science": https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10394402/fullTextXML

Addresses, days and checksums: `sources.tsv`. Exact words with pages: `sources/quotations.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. With the documents saved as text, `python3 build/count.py --check report=report.txt hearing=hearing.htm law=law.htm whitehouse=whitehouse.txt` also finds each quotation in them. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open the report at p. 7, Table S-2.
