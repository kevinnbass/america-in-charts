# Who gets the callback: scientists guessed twice the odds for men, the hiring tests said about even

**In hiring tests from 2009 to 2020, in jobs usually held by men and in mixed jobs, a man's odds of a callback were about 0.95 for every 1.00 of a woman's. 312 scientists, asked to guess beforehand, had said 2.05. In jobs usually held by women, a man's odds over all years were 0.75.**

![A man's odds of a callback for every 1.00 of a woman's, in men's jobs and mixed jobs, 2009 to 2020: 499 American adults guessed 3.03, 312 scientists guessed 2.05, the real hiring tests gave 0.95](CARD.png)

One study of 2023 pooled 85 hiring tests with 361,645 applications, sent from 1976 to 2020 in 26 countries and territories. Each test sent equally strong applications from men and from women to real employers and counted the callbacks.

| A man's odds of a callback for 1.00 of a woman's | Real tests | 312 scientists guessed | 499 American adults guessed |
|---|---|---|---|
| **Men's and mixed jobs, 2009-2020** | **0.95** | **2.05** | **3.03** |
| Men's and mixed jobs, 1998-2008 | 0.92 | 3.04 | 5.81 |
| Men's and mixed jobs, 1987-1997 | 1.67 | 4.79 | 13.03 |
| Men's and mixed jobs, 1976-1986 | 1.31 | 8.20 | 33.89 |
| Men's and mixed jobs, all years | 0.97 | 3.16 | 5.99 |
| Women's jobs, 2009-2020 | 0.79 | 0.50 | 0.33 |
| **Women's jobs, all years** | **0.75** | 0.36 | 0.22 |
| All jobs, all years | 0.91 | | |

The numbers for all years (real) and the guesses for 2009-2020 and for all years are printed in the study. The others are read off its Figure 7.

![A man's odds of a callback before 2009 and from 2009 to 2020: women's jobs 0.68 and 0.78, mixed jobs 0.99 and 0.92, men's jobs 1.11 and 1.02](CARD_2.png)

| | Before 2009 | 95% range | 2009-2020 | 95% range |
|---|---|---|---|---|
| Women's jobs | 0.68 | 0.55 to 0.84 | 0.78 | 0.70 to 0.86 |
| Mixed jobs | 0.99 | 0.85 to 1.16 | 0.92 | 0.85 to 1.00 |
| Men's jobs | 1.11 | 0.93 to 1.33 | 1.02 | 0.94 to 1.10 |
| All jobs | 0.90 | 0.80 to 1.01 | 0.91 | 0.86 to 0.96 |

Read off the study's Figure 5A.

## What it means in plain words
Odds aren't chances. Odds of 0.75 mean: where 25 in 100 women get a callback, 20 in 100 men do. Odds of 2.05 would mean 41 in 100 men. The share of 25 in 100 is our example, not a number of the study.

The study's own words: "we found no overall pattern of gender discrimination in hiring outcomes in favor of male applicants". And: "bias against male applicants for female-typed jobs has remained robust and stable over the years".

On April 9, 2013, a congresswoman had written in the Congressional Record: "Study after study shows that when companies are reviewing resumes, they are more likely to hire men, and more likely to offer those men a higher salary." These callback tests speak to the first half only, not to pay.

## What the other side says
- **Women's jobs pay less.** On average they do. A second pooled study of 2023 (57 tests) says so itself and warns against calling the two biases equal.
- **Women are still behind in men's jobs.** That second study puts women 3.0 callbacks in 100 applications behind in a job with no women, and men 5.1 behind in a job with only women. One Australian test with more than 12,000 applications found around 50% more callbacks for men in jobs mostly held by men, and over 40% fewer in jobs mostly held by women.

## What speaks against a big reading
- **The closing of women's gap leans on one old test.** Without one large test of 1978, the change over the years is no longer statistically certain.
- **The 0.91 for all jobs isn't firm.** With three control variables added, it is no longer certain that men were behind at all. "No edge for men" stands, "men behind" doesn't.
- **The scientists were right about the direction.** They guessed that the gap had shrunk and that women are preferred in women's jobs. There they guessed too much bias against men: 0.50, the tests gave 0.79.
- **Callbacks are a first step.** They aren't job offers, pay or promotion.
- **The world, not America.** A pooled study of 37 American tests (2025) finds no certain difference over all jobs, and women ahead in jobs mostly held by women, among White applicants but not among Black ones.

More in `LIMITS.md`.

## Sources
- Organizational Behavior and Human Decision Processes 179, 104280, "On the trajectory of discrimination", November 10, 2023 (open access, CC BY 4.0): https://cmadan.com/papers/SchaEtal2023OBHDP.pdf
- Science Advances, "Gender composition predicts gender bias", May 5, 2023: https://pmc.ncbi.nlm.nih.gov/articles/PMC11326032/
- Sociological Science 12, "Getting a Foot in the Door", January 9, 2025: https://sociologicalscience.com/article/176268.pdf
- Industrial Relations, "A large-scale field experiment on occupational gender segregation and hiring discrimination", June 29, 2022, abstract only: https://doi.org/10.1111/irel.12318
- Congressional Record, April 9, 2013, pp. E393-E394: https://www.govinfo.gov/content/pkg/CREC-2013-04-09/html/CREC-2013-04-09-pt1-PgE393-2.htm

Addresses, days and checksums: `sources.tsv`. Figures 5 and 7 in `sources/` are the study's own, by Michael Schaerer, Christilene du Plessis and others, under CC BY 4.0, unchanged.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: the study prints a log odds of 0.72 for the scientists (page 15), and e to the power 0.72 is 2.05. 25 women in 100 are odds of 1 to 3; three quarters of that are 1 to 4, which is 20 men in 100.
