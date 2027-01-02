# New York City's teachers' pension fund made a mistake for about 20 years. 183 injured school aides get the bill

**The Teachers' Retirement System of the City of New York (TRS), the pension fund of the city's teachers and school aides, paid 183 retired aides too much for about 20 years. By its own account the error was the fund's. The correction takes their average pension from $22,882 a year, by the teachers' union's count, to $12,251: 46.5% less. On the fund's appeal form the reason is already printed in, "TRS CALCULATION ERROR", and page 1 says: "The correction of your retirement allowance cannot be appealed."**

![Two bars from zero, $22,882 a year before the cut and $12,251 after it, above two pieces of the fund's appeal form: question 1 with the printed answer TRS CALCULATION ERROR, and the sentence The correction of your retirement allowance cannot be appealed](CARD.png)

A school aide, in New York a paraprofessional, helps the teacher and often works with children with disabilities. All 183 left their jobs early because they were injured at work, some of them by students.

## The numbers

| What | Number | Whose number |
|---|---|---|
| Aides with the wrong pension | 183 | the fund's announcement, as reported |
| Average pension a year before the cut | $22,882 | the teachers' union |
| Average pension a year after it | $12,251 | the article of December 2, 2026, which names no source for it |
| Difference | $10,631, or 46.5% | worked out here |
| 183 times the difference, a month | $162,123 | worked out here |
| Cost of the mistake a month | about $155,000 | "some estimates", in the article of November 19, 2026 |
| The pension plan's net investment income, year to June 30, 2026 | $15,991,415,000 | the fund's audited statement, p. 10 |
| The same, a minute | $30,425 | worked out here, 365 days |
| Time for $155,000 | 5.1 minutes | worked out here |

$13.5 billion of it is "net appreciation in fair value of investments" (p. 22): what the investments rose by, for the most part a gain on paper. It is the pension plan alone, without the savings plan that the fund also runs, and without the payments of the city and the members. The plan held $93.8 billion on June 30, 2026.

## What the form says

Form RP55, "Pension Overpayment Recovery Appeal", in the version marked "ADR 2026" (accidental disability retirement).

| Page | Words |
|---|---|
| 1 | "This appeal is only for the recovery plan (i.e., 1% deducted from future payments)." |
| 1 | "The correction of your retirement allowance cannot be appealed." |
| 2, question 1 | "I did not know or could not reasonably have been expected to know that my TRS retirement benefits were overstated because:" |
| 2, printed in red under it | "TRS CALCULATION ERROR" |

The printed reason helps the aides: they don't have to write it themselves. The appeal is for the 1 percent, not for the cut. "Cannot be appealed" is about an appeal to the fund. A court is another way, and the teachers' union has taken it.

## What happened

| Day | What | Paper |
|---|---|---|
| 2002 | A state law raises the accident pension to two thirds of the final average pay "for certain members" | the fund's page on the laws of 2000 to 2009 (source 15) |
| June 18, 2026 | Letter of the fund to one of the aides: "We sincerely apologize for our error" | The City Reporter, August 6, 2026 |
| July 2026 | The cut comes with the July check. Aides who ask can have it put off, at first until the check of January 2027 | the retirees' group's page |
| November 17, 2026 | The teachers' union files its notice of claim | Chalkbeat and The City Reporter, November 19, 2026 |
| December 21, 2026 | The union sues. 39 of the 183 are plaintiffs, too | a former trustee's page; Chalkbeat and The City Reporter, December 22, 2026 |
| February 28, 2027 | The cut is put off until this day | a former trustee's page, December 26, 2026 |

The fund also planned to take back up to three years of overpayments, 1 percent from each check. By the page of the retirees' group, whoever files the form pays none of it.

## The union on both sides

| Person | In the union | In the fund |
|---|---|---|
| Thomas Brown | assistant treasurer (report to the Labor Department, signed January 9, 2026) | chair of the board (the fund's page, January 2, 2027) |
| Victoria Lee | treasurer (the same report) | member of the board (the same page) |

That the chair and the assistant treasurer are one person stands on the page of the union's ruling caucus of February 10, 2026. Three of the board's seats go to elected teacher members.

## The board's meetings in 2026

From January to October 2026 the board met eight times. The transcripts of the eight don't have the words paraprofessional, para, aide, overpayment, recoup, clawback or miscalculation. Five of the eight also had a part that was closed to the public, and the letters went out in June, so only the meetings of June, September and October came after them.

On November 19, 2026, the aides stood on the agenda as "Paraprofessional ADR Resolution". The transcript, page 5:

> The officer who reads the agenda: "Next on the executive director's report is the Paraprofessional ADR resolution."
>
> The chair: "And we -- we lay that over."

The whole scene belongs to it. By the article of December 2, 2026, the trustees had been expected to vote on a symbolic measure of support for the aides, and the vote didn't take place. It was two days after the union's notice of claim. At the same meeting three trustees went outside to talk with two of the aides. One fetched tissues, and the chair told them: "Keep the emails coming, don't stop". Before the meeting ended he thanked the others for "the ten minutes that we spent outside talking to our guests who came to visit" (transcript, page 18). The transcript doesn't give the text of the resolution.

## What the other side says

- **The fund:** "We are required by law to correct calculation errors including the amount of future retirement benefit payments for these retirees". It says the pensions were "calculated incorrectly due to statutory misinterpretation", and that it takes back three years at most, however long somebody was overpaid.
- **The law does give an aide less.** Section 605 of the Retirement and Social Security Law gives two thirds of the final average pay to a teacher who isn't covered by the workers' compensation law. An aide can get workers' compensation and is owed one third. A lawyer to whom many of the aides turned says that the law is clear on this, and calls what the fund does "very cruel".
- **Workers' compensation:** one aide says that she got it for the first year only. Another gets none.

## What speaks against a big reading

- The aides were paid more than the law gives them, by the reading of the fund and of the city's lawyers.
- The cut is put off for those who asked. How many asked, the papers don't say.
- The union's suit is open. The articles and pages named here, the newest of December 26, 2026, tell of no ruling.
- It is 183 people. The pension plan pays about 98,000 retirees and beneficiaries.
- More in `LIMITS.md`.

## Files and how to check

- `tables/`: the cut, the five minutes, the board's meetings, the two offices. `sources/`: the numbers, the quotations, the counts from the transcripts with the address and fingerprint of each, and two pieces of the form. `sources.tsv`: every source.
- `python3 build/count.py --check` counts again and stops on one changed digit. With `form=RP55.pdf` it compares the two pieces with the form that you saved yourself; with `transcripts=FOLDER` it counts the words again.
- `python3 build/draw.py` draws the card (needs Pillow). The form's pages are pictures of 815 by 1055 pixels inside the PDF; the card enlarges pieces of them, whitens the scan's grey noise and marks words in yellow.

## Sources

1. The fund, form RP55: https://www.trsnyc.org/memberportal/getmedia/e8b13bdd-d54c-4e23-a93a-e4990a428b73/RP55.pdf
2. Chalkbeat and The City Reporter, December 2, 2026: https://www.chalkbeat.org/newyork/2026/12/02/uft-teachers-union-fight-against-paraprofessional-pension-clawback/
3. The same, November 19, 2026: https://www.chalkbeat.org/newyork/2026/11/19/uft-united-federation-of-teachers-paraprofessional-pension-lawsuit/
4. The same, December 22, 2026: https://www.chalkbeat.org/newyork/2026/12/22/nyc-teachers-union-sues-over-paraprofessional-pension-rollback/
5. The City Reporter, August 6, 2026, as printed by the NYC Organization of Public Service Retirees: https://www.nycretirees.org/post/teachers-union-threatens-to-sue-over-inhumane-pension-clawback
6. The Chief, August 5, 2026, printed there too: https://www.nycretirees.org/post/teachers-pension-fund-slashes-benefits-demands-retired-aides-pay-back-thousands-very-cruel-actio
7. The fund's financial statements to June 30, 2026: https://comptroller.nyc.gov/wp-content/uploads/documents/2026-TRS-FS.pdf
8. New York Retirement and Social Security Law, section 605: https://newyork.public.law/laws/n.y._retirement_&_social_security_law_section_605
9. NYC Organization of Public Service Retirees, a group that fights for the aides: https://www.nycretirees.org/paras
10. A former trustee of the fund who ran for its board in 2026 against the candidate of the union's ruling caucus: https://davidkaznyc.substack.com/p/weekly-pension-recap-december-26
11. The fund's page on its board: https://www.trsnyc.org/memberportal/About-Us/ourRetirementBoard
12. The teachers' union's report to the U.S. Department of Labor for the year to July 31, 2025: https://olmsapps.dol.gov/query/orgReport.do?rptId=926526&rptForm=LM2Form
13. The union's ruling caucus, February 10, 2026: https://www.unitycaucus.org/p/unity-caucus-members-vote-unanimously
14. Transcript of the board's meeting of November 19, 2026: https://www.trsnyc.org/memberportal/getmedia/ee734d4c-0aec-45e4-b642-0a6dca0de915/boardMeetingMinutes111926.pdf
15. The fund's page on the laws of 2000 to 2009, with Chapter 215 of the Laws of 2002: https://trsnyc.org/memberportal/about-us/legislation/2024
