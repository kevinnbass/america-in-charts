# Killed by a partner: 1,304 men in 1976, 329 in 2005

**In 1976, 1,304 men and 1,587 women in the United States were killed by a spouse, an ex-spouse, a boyfriend or a girlfriend. In 2005 it was 329 men and 1,181 women. The men's number fell by 75 percent, the women's by 26 percent. Several studies link help for battered women to fewer men killed. The largest of them, in 48 cities, found a mixed picture, and none of them proves the cause.**

![Men and women killed by a partner in the United States every year from 1976 to 2005: men from 1,304 to 329, women from 1,587 to 1,181](CARD.png)

| Killed by a partner | 1976 | 2005 | Change |
|---|---|---|---|
| Men | 1,304 | 329 | **-74.8%** |
| Women | 1,587 | 1,181 | **-25.6%** |
| Black men | 820 | 138 | -83.2% |
| White men | 467 | 183 | -60.8% |
| Black women | 709 | 337 | -52.5% |
| White women | 840 | 789 | -6.1% |
| *All other murders of men* | 12,867 | 12,793 | -0.6% |

Every year stands in `tables/1_killed_by_a_partner_1976_2005.tsv`. All other murders of men include those in which nobody knows who did it. In between they went down to 11,324 (1999) and up to 18,536 (1991).

## What it means in plain words
In 1976 five men died this way for every six women. In 2005 it was fewer than two men for every six women. From 1976 to 1996, hotlines and legal help for battered women spread through the big cities.

The idea behind the studies: many women who killed a partner had been beaten by him before and saw no other way out. Give her another way out, the idea goes, and he is safer too.

![The sentence of three criminologists from 2003 on two early studies, with "keeping men from being killed by their partners" marked](CARD_2.png)

## Who says what

| Study | What was compared | What it says on men killed |
|---|---|---|
| Browne and Williams, 1987 and 1989 | American states, 1976 to 1984 | More help and better laws for abused women went with fewer partners killed by women. It was not so for killings by men |
| Dugan, Nagin and Rosenfeld, 1999 (as told in their 2003 article) | 29 big cities | Legal help went with fewer married men killed, and not with fewer women |
| Dugan, Nagin and Rosenfeld, 2003 | 48 big cities, 1976 to 1996 | Mixed. Higher welfare payments and some arrest rules went with fewer men killed. Some rules for protection orders and some work of prosecutors went with more. Hotlines and legal help: no robust link for men either way |
| Wells and DeLeon-Granados, 2002 (National Institute of Justice, 2005) | 58 California counties, 1987 to 2000 | In urban counties shelters went with fewer Black men killed. In rural counties there was no link for men |
| Stevenson and Wolfers, 2003 | States before and after easier divorce | "no discernible effects for men murdered" |
| James Alan Fox, 2019 | FBI reports over 42 years | His study names divorce laws, less shame, restraining orders and shelters as reasons why fewer women killed partners. "The irony is that the beneficiaries were men" |

The robust results of the 48-city study on help, laws and welfare stand in `sources/study_of_48_cities_table_3_policy_rows.tsv`: 13 went with fewer killings and 8 with more. For men alone it is 7 and 3.

## What speaks against a big reading
- **The largest study is mixed.** Its authors write: "The investigation produced mixed support for the hypothesis."
- **Fewer marriages explain part of it.** "In communities with lower marriage rates, fewer men are killed by their wives." After a split by race that held only for Black men.
- **Easier divorce shows nothing for husbands** in the study that tested it.
- **For women, leaving can be the most dangerous time.** The 2003 article warns that a little help that doesn't truly separate the two can be worse than none.
- **Women are still in more danger.** In 2025, 41.3 percent of murdered women and 6.9 percent of murdered men were killed by a partner. In 2024 it was 37.5 and 6.9 percent.
- **The newest count doesn't continue the line.** See `LIMITS.md`.

## Sources
- Bureau of Justice Statistics, Homicide Trends in the United States: https://bjs.ojp.gov/content/pub/pdf/htius.pdf
- Bureau of Justice Statistics, Homicide Victimization in the United States, 2025: https://bjs.ojp.gov/document/hvus25.pdf and 2024: https://bjs.ojp.gov/document/hvus24.pdf
- Dugan, Nagin and Rosenfeld, Law & Society Review 37, 2003: https://ccjs.umd.edu/sites/ccjs.umd.edu/files/pubs/compliant-Exposure%20Reduction%20or%20Retaliation%20The%20Effects%20of%20Domestic%20Violence%20Resources%20on%20Intimate%20Partner%20Homicide.pdf
- Browne and Williams, Law & Society Review 23, 1989, abstract: https://www.cambridge.org/core/journals/law-and-society-review/article/abs/exploring-the-effect-of-resource-availability-and-the-likelihood-of-femaleperpetrated-homicides/8E9436BB928DD2AD8D596EDE557C0CED
- National Institute of Justice, The Decline of Intimate Partner Homicide, 2005: https://nij.ojp.gov/topics/articles/decline-intimate-partner-homicide
- Northeastern University on the study by Fox and Fridel, 2019: https://news.northeastern.edu/?p=90769

The others, with days and checksums: `sources.tsv`. The exact sentences: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: 329 / 1,304 = 0.252 and 1,181 / 1,587 = 0.744.
