# By a federal hiring rule of 1979, a job can be short of women, never of men

**A federal hiring rule of 1979 calls a kind of job short of a group when the group's share there is lower than its share of all American workers. The groups it names are women and minorities. In 2025 women held 43.3% of the administrative jobs in the federal government and were 47.0% of American workers: short, by the rule's test. Men held 38.0% of the clerical jobs and were 53.0% of American workers. The rule has no word for that.**

![The definition in the rule with the words "women or members of a minority group" marked, and the number 38: men held 38 of 100 clerical federal jobs in 2025](CARD.png)

## The sentence

5 CFR 720.202(a), in the rule book since April 1979:

> "Underrepresentation means a situation in which the number of women or members of a minority group within a category of civil service employment constitutes a lower percentage of the total number of employees within the employment category than the percentage women or the minority constitutes within the civilian labor force of the United States, in accordance with § 720.205 (c) and (d)."

A man is in the definition only as a member of a minority group. "Women" includes all women: "The term, "women," includes nonminority as well as minority women."

## The test, in 2025

Women were 47.0% and men 53.0% of the civilian labor force, the people who work or look for work. Permanent federal jobs without the Postal Service, September 30, 2025:

| Kind of federal job | Women | Men | Below their share of the labor force | Does the definition count it? |
|---|---|---|---|---|
| Professional | 52.0% | 48.0% | below the share of men | no word for it |
| Administrative | 43.3% | 56.7% | short of women | yes |
| Technical | 53.7% | 46.3% | below the share of men | no word for it |
| Clerical | 62.0% | 38.0% | below the share of men | no word for it |
| Other white-collar | 18.7% | 81.3% | short of women | yes |
| Blue-collar | 12.9% | 87.1% | short of women | yes |

The shares of women are printed in the report. The men's shares are 100 minus them, and the last two columns apply the definition to them. In 2024 each kind of job fell on the same side (`tables/2_kinds_of_jobs_2024.tsv`).

![Women held 43% of administrative federal jobs and were 47% of American workers; men held 38% of clerical federal jobs and were 53% of American workers](CARD_2.png)

By pay grade it looks alike. In the tables of the Equal Employment Opportunity Commission (EEOC) for fiscal 2021, women held 45.3% of the permanent jobs from grade 11 up, and men held 42.1% of those in grades 1 to 10 (`tables/3_grades_and_agencies_2021.tsv`).

## Who wrote what

- **Congress, 1978.** The law under the rule, 5 U.S.C. 7201, orders a "minority recruitment program". Its definition names members of a minority group and not women.
- **The EEOC**, the commission that polices job discrimination, wrote the guidelines for the program and covered women in them.
- **The Office of Personnel Management, 1979.** Commenters objected that including women was "an overly expansive interpretation of the statute, which specifically applies only to minorities". The office answered: "Since those guidelines covered women, so do OPM regulations."
- **The table of 1977 printed with the rule** shows women below their share of the labor force in grades 9 and up, and white men below theirs in grades 1 to 8. Its note: "Comparable data for white men shown below are for reference."

## What the rule orders

Agencies must run "a continuing program for the recruitment of minorities and women", keep an up-to-date plan with a yearly finding for each group, and widen the search where a group is short. It is about recruiting. It sets no quota, and it must be read consistent with title VII of the Civil Rights Act of 1964, which forbids discrimination by sex against anyone.

## What speaks against a big reading

- **There was a reason in 1979.** Women were below their share in every grade from 9 up, and the appendix cites a finding of Congress of 1972 that women and minorities were shut out of the higher posts.
- **Men are still the majority of federal workers:** 54.3% in 2025, a little above their 53.0% of the labor force.
- **The widest gaps are women's.** Women held 12.9% of blue-collar jobs and 18.7% of the "other white-collar" jobs.
- **Administrative jobs are the biggest group,** 38.4% of all federal jobs, and men are above their share there.
- **The definition is unchanged, but its use is not what it was.** The program's report of March 2026 says agencies were told not to use statistics on sex or "the broader concept of 'underrepresentation'" in hiring decisions, and that the personnel office "stands ready to work with Congress to sunset this program". More in `LIMITS.md`.

## Sources

1. 5 CFR part 720, text in force on December 30, 2026: https://www.ecfr.gov/current/title-5/chapter-I/subchapter-B/part-720
2. The rule as first printed, 44 FR 22029, April 13, 1979: https://www.govinfo.gov/content/pkg/FR-1979-04-13/pdf/FR-1979-04-13.pdf
3. 5 U.S.C. 7201: https://www.law.cornell.edu/uscode/text/5/7201
4. Office of Personnel Management, FY25 FEORP Annual Report, March 2026: https://www.opm.gov/about-us/reports-publications/agency-reports/fy25-federal-equal-opportunity-recruitment-program-feorp-annual-report.pdf
5. The same for fiscal 2024, December 2025: https://www.opm.gov/about-us/reports-publications/agency-reports/fy2024-federal-equal-opportunity-recruitment-program.pdf
6. Rule of July 31, 2026, 91 FR 48234: https://www.govinfo.gov/content/pkg/FR-2026-07-31/html/2026-15586.htm
7. EEOC, workforce tables for fiscal 2021: https://www.eeoc.gov/sites/default/files/2024-12/FY%202021%20Annual%20Report%20Workforce%20Tables%202023Dec12.xlsx

Every address, day and checksum: `sources.tsv`.

## How to check

`python3 build/count.py --check` counts again from the rows in `sources/` and stops on a changed number (Python alone). `python3 build/draw.py` draws the cards (needs Pillow). By hand: pages 7, 8, 12 and 16 of the report for fiscal 2025, and section 720.202(a) of the rule.
