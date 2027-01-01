# Washington put $942 million into programs for women in science

**From 1976 to 2025 the National Science Foundation put $942 million, in 2025 dollars, into its programs for women and on gender in science and engineering. A law of 1992 sets up grants for jobs "in which women make up 25 percent or less" of the workers. Men were 10.7% of elementary teachers in public schools in 2020-21 and earned 13.0% of the bachelor's degrees in registered nursing in 2021-22. That law doesn't count them.**

![Bars by fiscal year, 1976 to 2025: awards through the Foundation's programs for women in science, 942 million dollars in all, in 2025 dollars](CARD.png)

## The programs for women
| Program | Awards | Years of the awards | Dollars of the year | Dollars of 2025 |
|---|---:|---|---:|---:|
| ADVANCE | 425 | 2001 to 2024 | $352,807,225 | $493,065,984 |
| Research on Gender in Science and Engineering, and the programs for women and girls filed under its label | 461 | 1991 to 2017 | $180,024,862 | $305,172,272 |
| Faculty Awards for Women | 100 | 1991 to 1996 | $23,098,651 | $50,330,964 |
| Women in Science | 278 | 1976 to 1981 | $10,005,724 | $45,918,161 |
| Visiting Professorships for Women | 130 | 1982 to 1996 | $10,508,527 | $28,902,763 |
| Professional Opportunities for Women in Research | 153 | 1996 to 2002 | $9,469,093 | $18,479,583 |
| **All** | **1,547** | | **$585,914,082** | **$941,869,726** |

Every fiscal year: `tables/1_awards_by_fiscal_year.tsv`.

## The money for male teachers
Six awards of the same Foundation name recruiting or keeping male teachers. Together they are $5,403,016, or $6,327,826 in 2025 dollars. All six speak of Black or minority men.

| Organization | Date | Dollars of the year |
|---|---|---:|
| National Consortium for Educational Access | August 31, 1995 | $50,000 |
| Tennessee State University | August 15, 2013 | $1,189,490 |
| Ohio State University | March 7, 2022 | $516,478 |
| Florida State University | March 7, 2022 | $89,826 |
| Bowie State University | August 25, 2022 | $3,163,527 |
| George Mason University (the rest of the Florida State award) | June 4, 2024 | $393,695 |

The Education Department gave two more: $2,000,000 to Grambling State University in 2022 for its "Call Me MISTER" program, and $621,492 to Morehouse College in 2024 for "preparing and retaining excellent Black male educators" (by the newest record that award stands at $2,761,171 in all). For scale, the Labor Department gave out $6,000,000 on September 23, 2024, in nine grants under the law of 1992 for women in nontraditional jobs.

## The laws
![The sentence of the law of 1992 with the 25 percent line marked, and two bars: men are 11 percent of elementary teachers in public schools and earned 13 percent of the bachelor's degrees in registered nursing](CARD_2.png)

| Law | Whom it names |
|---|---|
| Science and Engineering Equal Opportunities Act, 1980, 42 U.S.C. 1885 | The policy is to encourage "men and women, equally"; substantial support is for "women, minorities, and persons with disabilities" |
| The same law, 42 U.S.C. 1885a | Twelve kinds of support for women in science and engineering, such as fellowships and visiting professorships. It authorizes the Foundation, it doesn't order the spending |
| Women in Apprenticeship and Nontraditional Occupations Act, 1992, 29 U.S.C. 2501 to 2509 | Women, in jobs where they are 25 percent or less |
| Perkins law on vocational education, 20 U.S.C. 2302 | Either sex, in fields where it is less than 25 percent |
| Nursing workforce diversity grants, 42 U.S.C. 296m | People "from disadvantaged backgrounds (including racial and ethnic minorities underrepresented among registered nurses)" |
| Teaching residencies, 20 U.S.C. 1022a | "individuals from underrepresented populations in the teaching profession", with no sex named |
| S. 5029, a bill of July 16, 2026 (the House bill is H.R. 9765) | People "underrepresented in the teaching profession, including men". Both bills were sent to committee the same day; the last status record is of July 29, 2026 |

## In plain words
When a field had few women, Congress wrote a law and the Foundation built programs that ran for decades. Men who might teach small children got single projects and a bill.

## What the other side says
- Women were kept out of science and engineering for a long time. The programs answer that history.
- The money for women went to universities, mostly to change how they hire and promote and to study why girls and women leave. Much of it never went to a single woman as a grant of her own.
- The Perkins law pays for men in fields where they are few, too, and men can count as "underrepresented" in the teaching residencies.
- Troops to Teachers, 10 U.S.C. 1154, helps soldiers and veterans become teachers. It names no sex.
- Few men in teaching may have to do with pay, standing and taste. So may few women in engineering.

## What speaks against a big reading
None of these papers shows that the money caused the rise of women in engineering, or that its absence caused the fall of men in teaching. Science is the Foundation's job and elementary teaching mostly isn't. $942 million over 50 fiscal years is a small part of its budget. `LIMITS.md` has the rest.

## Sources
- Awards: National Science Foundation, Award Search Web API: https://api.nsf.gov/services/v1/awards.json?fundProgramName=ADVANCE (also with the program names GENDER and WOMEN)
- Mission of ADVANCE: https://api.nsf.gov/services/v1/awards/0123666.json
- ADVANCE, last call for proposals, archived: https://www.nsf.gov/funding/opportunities/advance-organizational-change-gender-equity-stem
- Price index: https://www.minneapolisfed.org/about-us/monetary-policy/inflation-calculator/consumer-price-index-1913-
- Teachers: https://nces.ed.gov/programs/digest/d22/tables/dt22_209.22.asp
- Nursing degrees: https://nces.ed.gov/programs/digest/d23/tables/dt23_318.30.asp
- Grants of the Education and Labor Departments: USAspending.gov, award data for fiscal 2022 and 2024
- Laws and bills: govinfo.gov and law.cornell.edu, each address in `sources.tsv`

## Check it
```
python3 build/count.py --check
sha256sum -c MANIFEST.sha256
```
