# Jennifer lost to John with 127 professors in 2012 and won with 1,293 in the repeat

**In 2012, 127 professors rated a student applicant lower when the application said Jennifer instead of John. In 2015, 363 professors put an equal woman first for a professor's job, 67% to 33%. In November 2016, a White House report on bias in science jobs cited the 2012 test three times and didn't mention the 2015 one. When the 2012 test was run again with 1,293 professors (results of November 2024), Jennifer came out ahead.**

![Three tests side by side. 2012: Jennifer offered 26,508 dollars, John 30,238. 2015: the woman ranked first by 67 percent, the man by 33. 2024: Jennifer offered 35,550 dollars, John 34,150](CARD.png)

| Test | Professors | What was asked | Woman | Man | Woman against man |
|---|---|---|---|---|---|
| 2012 | 127 | Pay offered, student lab manager | $26,508 | $30,238 | **12% less** |
| 2015, main test | 363 (339 counted) | Ranked first, assistant professor | 67.3% | 32.7% | **2 to 1** |
| Repeat, 2024 | 1,293 | Pay offered, student lab manager | $35,550 | $34,150 | **4% more** |
| Repeat, 2024 | 1,293 | Hireable, scale of 1 to 7 | 4.84 | 4.39 | 0.45 points higher |
| Repeat, 2024 | 1,293 | Competent, scale of 1 to 7 | 5.14 | 4.81 | 0.33 points higher |
| Repeat, 2024 | 1,293 | Mentoring, scale of 1 to 7 | 5.23 | 4.97 | 0.26 points higher |

The dollars of 2012 and 2024 aren't compared with each other, only the woman with the man inside each test.

## What it means in plain words
The 2012 test and its repeat showed each professor one application for a student's lab job. Only the name and the pronouns changed. The 2015 test showed professors short-listed candidates for a job as assistant professor, a woman and a man of equal strength and a slightly weaker third one, and asked for a ranking.

The White House report came from the Office of Science and Technology Policy and the Office of Personnel Management and is dated November 29, 2016. The 2015 test had been out since April 13, 2015, in the same journal as the 2012 test, and was supported by a grant of the National Institutes of Health. Four officials are named under "Report prepared by". One is a co-author of the 2012 test, and the report's notes print the co-authors' names.

![The report's finding on hiring beside the finding of the 2015 test that the report doesn't mention](CARD_2.png)

On September 26, 2019, the House passed H.R. 2528, introduced by the Democratic chairwoman and the senior Republican of its science committee. Section 5 told each federal science agency to carry out the report's advice on implicit bias.

## The repeat, round by round

| Round | Professors | Asked | Took part | Jennifer hireable | John hireable |
|---|---|---|---|---|---|
| 1, natural sciences, paid | 555 | 5,963 | 9.3% | 4.84 | 4.42 |
| 2, engineering, computing, math, unpaid | 481 | 11,496 | 4.2% | 4.80 | 4.34 |
| 3, engineering, computing, math, paid | 257 | 3,200 | 8.0% | 4.91 | 4.42 |

## How often each is cited
Since 2016, the 2012 test has been cited 3,612 times and the 2015 test 501 times, 7.2 to 1 (OpenAlex, January 2, 2027). A second index, OpenCitations, has 2,516 and 373 for all years. The authors of the 2015 test counted 2,152 and 310 for 2015 to 2020 in Google Scholar.

## What speaks against a big reading
- **The jobs differ.** A student's lab job in 2012, a professor's job in 2015. Both results can be true.
- **Few professors answered the repeat,** 6% of those asked. In 2012 it was 23%, in the surveys of the 2015 test 34%.
- **The gaps in the repeat are smaller** than in 2012. Its authors call the gap in hiring clear and those in competence, mentoring and pay ambiguous by their own yardstick.
- **Other tests found bias against women,** among them one of 1999 with 238 psychologists.
- **The report does name findings that go the other way:** women favored in nursing and rated higher for verbal skills, and no gap in grants at three agencies. None of them is about hiring scientists.

More in `LIMITS.md`.

## Sources
- The 2012 test, "Science faculty's subtle gender biases favor male students", Proceedings of the National Academy of Sciences, September 17, 2012: https://www.pnas.org/doi/10.1073/pnas.1211286109 ; full text: https://www.xavier.edu/women-in-stemp/women-in-stemp/pnas-article
- The 2015 test, "National hiring experiments reveal 2:1 faculty preference for women on STEM tenure track", the same journal, April 13, 2015: https://nsf-gov-resources.nsf.gov/attachments/134059/public/PNAS-2015-Williams-1418878112.pdf
- The report, "Reducing the Impact of Bias in the STEM Workforce", November 29, 2016: https://obamawhitehouse.archives.gov/sites/default/files/microsites/ostp/ostp-opm_bias_mitigation_report_20161129_final.pdf
- The repeat, "Are STEM Faculty Biased Against Female Applicants?", November 12, 2024, accepted by the journal Meta-Psychology on April 9, 2025: https://sites.rutgers.edu/lee-jussim/wp-content/uploads/sites/135/2025/04/Gender-bias-by-STEM-faculty-Honeycutt-et-al.-pre-print-11-12-24-with-acceptance-note.pdf
- The House bill, Congressional Record, September 26, 2019: https://www.govinfo.gov/content/pkg/CREC-2019-09-26/html/CREC-2019-09-26-pt1-PgH8005-2.htm
- The citation count of 2015 to 2020, a review of 2023: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10394402/fullTextXML

Addresses, days and checksums: `sources.tsv`. Exact words with pages: `sources/quotations.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. With the report saved as text (`pdftotext -layout report.pdf report.txt`), `python3 build/count.py --check report=report.txt` also counts the two titles in it: 3 and 0. `python3 build/draw.py` draws the cards (needs Pillow). By hand: 26,508 / 30,238 = 0.877 and 35,550 / 34,150 = 1.041.
