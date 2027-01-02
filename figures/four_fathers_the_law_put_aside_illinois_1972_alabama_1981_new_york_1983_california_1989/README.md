# Four fathers the law put aside: Illinois 1972, Alabama 1981, New York 1983, California 1989

**In 1979 a New York judge approved a girl's adoption by her stepfather five weeks after another man had sued to be named her father. The judge knew of the suit. The man wasn't on a State list of men who claim a child, so the law didn't require that anybody tell him, and in 1983 the U.S. Supreme Court upheld that by 6 to 3. In three more rulings from 1972 to 1989, the law put a father aside, no matter how good a father he was.**

![Six printed lines of the Supreme Court's ruling of 1983: By mailing a postcard to the putative father registry, he could have guaranteed that he would receive notice. Below, 5 weeks and 6 to 3](CARD.png)

## The four rulings
| Ruling | State | What the father had done | What the law said | Vote | Outcome |
|---|---|---|---|---|---|
| April 3, 1972 | Illinois | lived with the children's mother intermittently for 18 years, until she died | the children of unwed fathers become wards of the State upon the death of the mother | 5 to 2, two took no part | struck down |
| March 27, 1981 | Alabama | was found as fit as the mother by the divorce judge | small children go to the mother, unless the father proves that she is unfit | 7 to 1, one not sitting | struck down |
| June 27, 1983 | New York | had sued to be named the girl's father, and the judge knew | notice of an adoption goes to seven groups of men, one of them those on a State list | 6 to 3 | upheld |
| June 15, 1989 | California | was the girl's father with a probability of 98.07 percent by blood test, and had lived with her at times | the mother's husband is the father, and only he or the mother can use a blood test against that | 5 to 4 | upheld |

![Time line of the four rulings with what each father had done, what the law said and how the court voted](CARD_2.png)

## New York, day by day
| Day | What happened | Days before the adoption |
|---|---|---|
| November 9, 1976 | the girl is born | 848 |
| December 21, 1978 | the mother and her husband ask for the adoption | 76 |
| January 30, 1979 | the man asks another court to name him the father, for an order of support and for visits | 36 |
| February 26, 1979 | the adoption judge learns of it from the mother's lawyer and then halts the man's case | 9 |
| March 3, 1979 | the man learns of the adoption case for the first time, from a notice in his own case | 4 |
| March 7, 1979 | his lawyer calls to say that he will ask for a delay. The judge has signed earlier that day | 0 |

## What it means in plain words
- In New York a mother always got notice. A man who said he was the father got it only if he was in one of seven groups. Filing with the State's list was the one that he could bring about alone, by mail.
- In California the law didn't ask whose child it was. It asked whom the mother was married to.
- In Illinois the word "parents" in the law took in the unmarried mother and left out the unmarried father.
- In Alabama the father had been married. With two fit parents, the rule decided for the mother.

## What the other side says
- **New York.** The Court wrote that the man had never supported the girl, never lived with her and never offered to marry her mother. It held that a blood tie alone doesn't give a man full protection, and that a clear list keeps adoptions quick and final and protects the privacy of mothers.
- **His answer**, as the dissent tells it: the mother hid where she was, he found her through a detective agency, she refused his money and threatened him with arrest. The dissent says that he was never afforded an opportunity to present his case.
- **California.** The husband was on the birth certificate, was raising the girl and wanted to. The trial judge also found that visits weren't in her best interests at that time. Justice Stevens, the fifth vote, held that the man had had a fair chance to ask for visits.
- **Illinois.** The dissent pointed out that the father had placed two of the children with another couple after the mother's death and had not asked for legal responsibility himself.
- **Alabama.** The dissent wanted to keep the mother's preference as one factor among others.

## What speaks against a big reading
- Two of the four rules were struck down, in 1972 and in 1981.
- These are four rulings picked for what they show. They aren't a count of fathers.
- In the early common law it was the father who had nearly all the rights. The Alabama ruling tells that history.

More in `LIMITS.md`.

## Sources
Every address, day and checksum: `sources.tsv`. The passages used, word for word: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` counts the votes judge by judge, the days, the boys' ages and the States again and stops on any changed digit. Add `new_york=FILE` and so on to look up every passage in the text of a ruling that you saved yourself. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow).
