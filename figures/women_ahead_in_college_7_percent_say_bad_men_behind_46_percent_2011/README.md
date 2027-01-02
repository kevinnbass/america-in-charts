# Women ahead in college: 7% called it bad. Men behind: 46% did

**In March 2011 the Pew Research Center told one group of Americans that women were more likely than men to get a college degree: 52% called that good for society and 7% bad. It told a second group that men were less likely than women to get one: 12% called that good and 46% bad.**

![Two questions with the same meaning. Women are more likely than men to get a college degree: 52% good, 7% bad. Men are less likely than women to get one: 12% good, 46% bad](CARD.png)

The two questions, word for word:

1. Asked March 15-22, 2011, of 1,374 people: "As you may know, women are more likely than men these days to get a college degree. Overall, do you think this is a good thing for our society, a bad thing, or doesn't it make much difference?"
2. Asked March 23-29, 2011, of 768 other people: "As you may know, men are less likely than women these days to get a college degree. Overall, do you think this is a good thing for our society, a bad thing, or doesn't it make much difference?"

Percent of those asked:

| Who was asked | Women ahead: good | Women ahead: bad | Women ahead: no difference | Men behind: good | Men behind: bad | Men behind: no difference |
|---|---|---|---|---|---|---|
| All | 52 | **7** | 39 | 12 | **46** | 38 |
| Men | 50 | **5** | 45 | 14 | **43** | 39 |
| Women | 55 | **9** | 34 | 10 | **50** | 37 |
| White | 54 | **6** | 38 | 7 | **49** | 41 |
| Black | 42 | **16** | 40 | 16 | **55** | 27 |
| Hispanic | 59 | **4** | 35 | 26 | **33** | 33 |

The rest didn't know or didn't answer. The report prints ages for the first question only: `tables/2_every_printed_answer.tsv`.

## What it means
If women are more likely than men to get a degree, men are less likely than women to get one. It is one gap. Pew writes that "the two questions have the same meaning".

Told from the women's side, about one person in 14 called it bad. Told from the men's side, almost half did.

The report's own explanation is the wording: people may be more likely to see a positive trend as a good thing and a negative trend as a bad thing.

## Was it only the women who answered that way?
![Share who called it bad. Men: 5% when women were ahead, 43% when men were behind. Women: 9% and 50%](CARD_2.png)

No. Among men, 5% called it bad the first way and 43% the second. Among women it was 9% and 50%. Pew: "Men and women generally hold similar views about these gender trends, regardless of how the question is phrased."

## The gap behind the question
In 2010, 36% of American women aged 25 to 29 had a bachelor's degree, and 28% of the men. Women passed men in 1992 (same report, pages 1 and 2).

## What the other side says
Good news sounds good and bad news sounds bad, whoever it is about. The report says much the same. It doesn't test the same pair of questions with the sexes the other way around.

## What speaks against a big reading
- Nobody changed his mind. These were two groups of people, a week apart.
- It doesn't show that Americans don't care about men. When the question was about men, 46% called the gap bad and 12% good.
- "Bad" was never a majority, and about four in ten saw no difference either way: 39% and 38%.
- It is one poll from March 2011.

More in `LIMITS.md`.

## Sources
- **The report:** Pew Research Center, "Women See Value and Benefits of College; Men Lag on Both Fronts, Survey Finds", August 17, 2011, pages 7 to 9: https://www.pewresearch.org/wp-content/uploads/sites/3/2011/08/Gender-and-higher-ed-FNL-RPT.pdf
- **The same part as a web page:** https://www.pewresearch.org/social-trends/2011/08/17/iii-public-reactions-to-changing-gender-patterns/

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` compares the tables and this page with the rows and passages in `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: the answers stand in the charts on pages 7 and 8 of the report, the questions in note 3 on page 8.
