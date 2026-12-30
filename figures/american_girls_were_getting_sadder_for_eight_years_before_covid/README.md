# American girls were getting sadder for eight years before Covid

In 2011, 36% of American high school girls told the CDC's survey that they had felt so sad or hopeless, almost every day for two weeks or more, that they stopped some of their usual activities. The share went up in every survey after that, to 47% in 2019 and 57% in 2021, so about half of the rise came before Covid. In 2025 it was down to 43%, still above every survey from 1999 to 2011.

![Percent of American high school students who felt sad or hopeless for two weeks or more, every second year from 1999 to 2025. Girls: 36% in 1999 and 2011, 47% in 2019, 57% in 2021, 43% in 2025. Boys: 21% in 1999 and 2011, 29% in 2021, 24% in 2025. A dashed line marks Covid in 2020.](CARD.png)

## The numbers

- [1_us_by_sex_1999_2025.tsv](proof/tables/1_us_by_sex_1999_2025.tsv): the two lines of the card: girls, boys and all students in every survey, with the 95% range and the number of students
- [2_states_girls.tsv](proof/tables/2_states_girls.tsv): girls in every state that has a number, every survey from 1999 to 2025
- [3_grades.tsv](proof/tables/3_grades.tsv): girls and boys by grade, every survey from 1999 to 2025
- [4_suicide_girls_15_19.tsv](proof/tables/4_suicide_girls_15_19.tsv): deaths by suicide per 100,000 girls aged 15 to 19, 1950 to 2024

## What this page does not show

- It has turned. The share of girls fell from 57% in 2021 to 53% in 2023 and 43% in 2025.
- The largest single step is the one across Covid: 10 points from 2019 to 2021. The four surveys before it, 2013 to 2019, added 10.7 points together.
- These are samples. The 95% range for girls is 34.1% to 37.8% in 2011, 44.4% to 48.9% in 2019, 54.6% to 58.5% in 2021 and 40.1% to 46.8% in 2025. The steps from 2013 to 2015 and from 2015 to 2017 are within the margin of error, and 2025 is not clearly apart from 2017 (41%).
- It is what students say about the past 12 months, not a diagnosis. The survey covers grades 9 to 12 in public and private schools; girls who aren't in school aren't in it.
- Boys rose before Covid, too, but later: 21% in 2017, 27% in 2019, 29% in 2021.
- Each state's number rests on a sample of that state: in 2021, from 202 girls (Alabama) to 17,375 (Maryland). 39 states have a number for girls in both 2011 and 2021; eight others in the CDC's file lack one of the two years or both.
- The suicide rate of girls aged 15 to 19 has not climbed since 2017: 5.4 per 100,000 in 2017, 5.0 in 2019, 4.7 in 2023, 5.4 in 2024. Before 1980 the CDC's table has only 1950, 1960 and 1970.
- The survey and the death rates cover different girls: high school students in one, all girls aged 15 to 19 in the other.
- The numbers don't say why the share rose. The CDC's report on the 2023 survey points to research on academic stress, cultural expectations, social media use and violence, and says that its own data can't show cause and effect.

The same as a file: [LIMITS.md](LIMITS.md)

## Sources

- CDC, Youth Online, high school results, question "Felt sad or hopeless", by sex, grade and state: https://youthonline.cdc.gov/
- National Center for Health Statistics, death rates for suicide, 1950 to 2018: https://data.cdc.gov/d/9j2v-jamp
- National Center for Health Statistics, DQS death rates for suicide, 2018 to 2024, updated June 16, 2026: https://data.cdc.gov/d/w26f-tf3h
- CDC, high school survey file, 1991 to 2017, for a second count: https://data.cdc.gov/d/svam-8dhg
- CDC, survey file on mental health, 2019 to 2023, for a second count: https://data.cdc.gov/d/nu3s-3dwd
- CDC, report on the 2023 survey: who is asked, and the question in full: https://pmc.ncbi.nlm.nih.gov/articles/PMC11559681/

The saved files that the programs read lie in `proof/`; the full address, the day and the sha256 of each stand in [sources.tsv](sources.tsv).

## How to check it

```
python3 proof/make.py --check
sha256sum -c MANIFEST.sha256
```

The check counts every printed number again from the saved files, some a second way, with controls that must fail. `proof/make.py` without `--check` makes tables and card anew (Python 3 with Pillow).
