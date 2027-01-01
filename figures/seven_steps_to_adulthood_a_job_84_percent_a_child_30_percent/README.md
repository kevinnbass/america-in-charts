# In America, a job makes you an adult. A child doesn't.

**In 2002, 84.4% of Americans called a full-time job extremely or quite important for a young person to become an adult. 30.5% said that about having a child.**

![Seven steps to adulthood and the share of Americans who called each one extremely or quite important in 2002](CARD.png)

The General Social Survey asked: "People differ in their ideas about what it takes for a young person to become an adult these days. How important is it for them to be..."

| Step, in the survey's words | Extremely or quite important, 2002 | Not important, 2002 | Not important, 2012 |
|---|---|---|---|
| Completed their formal schooling | 90.4% | 3.0% | 5.2% |
| Employed full-time | 84.4% | 4.5% | 5.4% |
| Capable of supporting a family financially | 82.9% | 6.2% | 9.7% |
| Financially independent from their parents/guardians | 81.0% | 3.1% | 3.5% |
| No longer living in their parents' household | 57.7% | 17.6% | 18.5% |
| Get married | 34.3% | 44.6% | 54.6% |
| Have a child | 30.5% | 47.2% | 55.1% |

"Not important" joins "not too important" and "not at all important". The 2002 columns are our weighted count of the public file (1,346 to 1,377 people a step). The 2012 column is printed by the Census Bureau, in Table 1 of its report of April 2017.

## Standing in society, 2022
"Having children increases people's social standing in society." Of 1,080 people, 26.9% agreed, 40.1% neither agreed nor disagreed and 33.0% disagreed. In 2012, of 1,248 people, it was 32.4%, 30.6% and 37.0%.

![27 percent agree, 40 percent neither, 33 percent disagree](CARD_2.png)

## A fulfilling life, 2023
The Pew Research Center asked what is important for people to live a fulfilling life. 71% of adults called a job or career they enjoy extremely or very important, 26% said that about having children and 23% about being married. 42% called having children not too or not at all important. Among parents it was 31%, among adults without children 18%.

## Sources
- Pew Research Center, "What makes for a fulfilling life?", September 14, 2023: https://www.pewresearch.org/social-trends/2023/09/14/what-makes-for-a-fulfilling-life/
- NORC at the University of Chicago, General Social Survey 1972-2024, release 3a, July 2026.
- NORC, questionnaire of 2002, version 4, section H, question 1, and codebook of 2022, page 526, for the wording.
- U.S. Census Bureau, "The Changing Economics and Demographics of Young Adulthood: 1975-2016", report P20-579, April 2017, pages 3, 4 and 17.

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). `build/read_survey_file.py` takes the answers out of the survey's public file again (needs numpy).

What speaks against a big reading: `LIMITS.md`.
