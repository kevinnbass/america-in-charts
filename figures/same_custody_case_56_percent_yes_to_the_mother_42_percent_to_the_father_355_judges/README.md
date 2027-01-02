# The same custody case: 56% of judges said yes to the mother, 42% to the father

**355 judges in the United States and Canada decided a made-up case in which a parent wants to move 200 miles away with the children for work. Half read that the mother was asking, half that the father was. 56% said yes to her and 42% said yes to him. In another test, with a made-up divorce, 3% of the judges gave the father more time with the children than the mother.**

![Two fields of 100 dots: 56% of the judges said yes when the mother asked, 42% said yes when the father asked](CARD.png)

## The parent who wants to move away

| Judges | Yes when the mother asked | Yes when the father asked | Difference in points |
|---|---|---|---|
| All judges | 56% | 42% | 14 |
| Judges who were not family court specialists | 70% | 48% | 22 |
| Family court judges | 30% | 26% | 4 |
| Male judges | 61% | 43% | 18 |
| Female judges | 51% | 43% | 8 |

The children are four and six years old and live mainly with the parent who wants to move. The other parent has them three weekends a month, sees them several times a week and objects. Jeffrey J. Rachlinski and Andrew J. Wistrich published the test in the San Diego Law Review in 2021. They wrote elsewhere that judges "were more apt to grant a request from a mother to alter child custody arrangements than when the identical request came from a father".

## The divorce
![One hundred dots, three of them colored: 3% of the judges gave the father more time, 97% gave the mother more or split it evenly](CARD_2.png)

| What | Number |
|---|---|
| Judges who decided the case | 372 |
| Gave the father more time than the mother | 3% |
| Gave the mother more time or split it evenly | 97% |
| Extra time for the mother, on average | about half a day a week |
| The same among 504 laypeople in the whole study | 0.15 of a day |

Mother and father both work full time, and both seek primary custody of their two children. Andrea L. Miller published the study in Social Psychological and Personality Science in 2018. The judges came from one State, whose court system isn't named. A group representing trial court judges had asked for the study, and the State's supreme court paid for it.

## What it means in plain words
In both tests the facts were made up by the researchers, so nobody can say that the real mother was simply the better parent. In the first one only the parent's sex was different, and the answers differed by 14 points.

## What the other side says
- Family court judges came close to equal in the first test, 30% and 26%. That difference was not statistically significant.
- In the second test it went the other way: judges with more expertise in family law tended to be more biased than those with less experience in family court.
- Old ideas about the sexes hurt women as well. Miller's study also had a case of a worker who was denied a promotion after six weeks of leave for an adopted baby. The more a judge believed in traditional roles, the more likely the judge was to rule against the woman.

## What speaks against a big reading
These are made-up cases on paper, not rulings about real families. The 97% in the divorce case holds both the judges who favored the mother and the judges who split the time evenly, and the two press releases don't say how many did which. More in [LIMITS.md](LIMITS.md).

## Sources
Addresses, days and checksums stand in [sources.tsv](sources.tsv), and the sentences that carry each number in [sources/passages.tsv](sources/passages.tsv).

## How to check
`python3 build/count.py --check` takes the numbers out of the sentences again and compares them with the tables and this page. `python3 build/draw.py` draws both cards (needs Pillow).
