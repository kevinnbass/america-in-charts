# Misconduct was found. Washington declined 82 times and made 2 findings.

The Office of Research Integrity (ORI) oversees misconduct cases in research paid for by the NIH and other federal health agencies. In 2025 it closed 2 cases with a finding of its own. It closed 82 as "decline to pursue": cases in which, by its own definition, "an institution found that research misconduct occurred" and the office made no separate finding.

![The federal Office of Research Integrity, 2006 to 2025: findings of misconduct in black, 14 in 2006 and 2 in 2025, and in red the cases it declined after an institution had found misconduct, 6 in 2006 and 82 in 2025](CARD.png)

| Year | Federal findings | Declined after an institution's finding |
|---|---:|---:|
| 2006 | 14 | 6 |
| 2010 | 9 | 13 |
| 2015 | 14 | 12 |
| 2020 | 10 | 26 |
| 2021 | 3 | 26 |
| 2022 (fiscal) | 9 | 22 |
| 2023 (fiscal) | 11 | 13 |
| 2024 | 6 | 43 |
| 2025 | 2 | 82 |
| All 20 years | 196 | 389 |

Every year: `tables/outcomes_2006_2025.tsv`. An earlier study by the office covers 1993 to 1997: 76 findings, and 10 cases where it did not follow an institution's finding. Findings alone, 1993 to 2005: `tables/findings_1993_2005.tsv`.

## It once planned to publish such cases
The office proposed a rule that "would allow ORI to publish notice of institutional research misconduct proceedings that did not result in ORI findings". Many commenters urged it to drop that part. They "cited regulatory overreach, breaches of confidentiality, and inconsistency with other agencies' policies". The final rule of [September 17, 2024](https://www.govinfo.gov/content/pkg/FR-2024-09-17/html/2024-20814.htm) says: "ORI removed 93.410(b) from the final rule, ensuring institutions have discretion in this area."

## So how much published science is fake?
Nobody has counted it. These are the counts there are.

| Count | Result | What it is |
|---|---|---|
| Cancer papers, 1999 to 2024, read by a program (BMJ, 2026) | 261,245 of 2,647,471, or 9.87% | Title and abstract read like those of retracted paper-mill papers. Not proven |
| The same, first author in the United States | 10,511, or 2% | the same |
| The same, first author in China | 177,907 of 497,672, or 36% | the same |
| 20,621 biomedical papers, 1995 to 2014, looked at by eye (mBio, 2016) | 3.8% | Problem images, at least half of them with signs of deliberate manipulation |
| Scientists who admit in surveys to have faked or changed data once (PLoS ONE, 2009) | 1.97% | Pooled from several surveys |
| Biomedical papers published in 2022, the worst year, and since retracted | 49 in 10,000 | For every reason, not only fraud |

Retractions by year and reason, 69,536 of them: `tables/retractions_by_year.tsv`. Papers and later retractions by year of publication: `tables/pubmed_articles_and_retractions.tsv`.

Money: a study of 2014 put NIH funding behind papers retracted for misconduct at about $58 million for 1992 to 2012, under 1% of the NIH budget. The office's 2020 report says its 11 findings of that year touched over $75 million in federal funds, a preliminary estimate.

## How to check
```
python3 build/build.py --check
sha256sum -c MANIFEST.sha256
```

It reads the reports again, adds every year up against the office's own totals and looks for the quotations. `--retractions FILE` also recounts the retraction table. `python3 build/build.py` draws the cards (needs Pillow).

To see it yourself, open the [annual report for 2025](https://ori.hhs.gov/sites/default/files/2026-08/2025%20ORI%20Annual%20Report_final.pdf), page 4: 82 under "Decline to Pursue", 2 under "Findings of Research Misconduct", and note 3 with the office's reasons.

## What speaks against a big reading
- Declining isn't letting go. By the office's own note it declines when a separate federal finding was not warranted or when the institution's own measures were enough. How many of the 82 fall under which reason it doesn't say.
- 2025 was a year of many closings, 177 in all, and some of the cases had been opened years before.
- Nobody knows from these numbers how much published science is fake.

More: [LIMITS.md](LIMITS.md). Addresses: [sources.tsv](sources.tsv).
