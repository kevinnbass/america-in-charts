# Federal rules let "nondairy" food contain a milk ingredient, and seven more label words

**A Minute Maid juice with "Pomegranate Blueberry" in capital letters on the front was 99.4% apple and grape. Half of one percent was pomegranate and blueberry. A federal rule from 1993 lets a drink carry the name of a juice that is only a small part of it, if the label calls that juice a flavor or gives its share. The same kind of rule exists for seven more words on food packages.**

![The FDA's own example of a nondairy creamer with sodium caseinate, a milk derivative, and four more label words with what the rules let them mean](CARD_2.png)

## Eight words on the label
| On the label | What the rule lets it mean | What the label must still say | Rule |
|---|---|---|---|
| **Pomegranate Blueberry** | a drink can be named after a juice that is only a small part of it | that the named juice is a flavor, or its share | 21 CFR 102.33(d) |
| **Nondairy** | a creamer can contain sodium caseinate, an ingredient made from milk | a note such as "a milk derivative" in the ingredient list | 21 CFR 101.4(d) |
| **Fresh** | a raw food can have been treated with radiation, up to 1 kilogray | a logo and "Treated with radiation" or "Treated by irradiation" | 21 CFR 101.95(c)(1)(iv) and 179.26(c) |
| **Ice cream** | coloring can be added without naming it | dyes that a safety rule says must be named, Yellow No. 5 for one | 21 CFR 135.110(g) and 101.22(k)(3) |
| **Wheat flour** | white flour, freed from bran | "whole wheat" is the name of the other one | 21 CFR 137.105(a) |
| **Natural flavor** | it can come from meat, seafood, eggs or dairy | salt, MSG and protein hydrolysates by name | 21 CFR 101.22(a)(3) |
| **Proprietary blend** | one total weight for all the herbs, no amount for each | each herb by name, the heaviest first | 21 CFR 101.36(c) |
| **Product of USA, before 2026** | meat from an animal born, raised and slaughtered abroad | nothing more in those words; since January 1, 2026 all four steps must be in the United States | 89 FR 19486; 9 CFR 412.3(a) |

The rules of the FDA are in title 21 of the Code of Federal Regulations, edition of April 1, 2026. Product of USA is a rule of the Agriculture Department. The exact words of each rule are in `tables/1_eight_words.tsv`.

## The juice
![Bars: apple and grape 99.4 percent, pomegranate 0.3, blueberry 0.2, raspberry 0.1, and the Supreme Court's description of the label](CARD.png)

| Juice | Share |
|---|---|
| apple and grape | 99.4% |
| pomegranate | 0.3% |
| blueberry | 0.2% |
| raspberry | 0.1% |

The numbers are in the Supreme Court's decision POM Wonderful LLC v. Coca-Cola Co. of June 12, 2014. Coca-Cola said that its label followed the FDA's rule. At the argument Justice Anthony Kennedy said: "Don't make me feel bad because I thought that this was pomegranate juice." There was laughter. The Court decided that a rival may sue over such a label even if the FDA regulates it. It didn't decide if the label misled anybody. In 2016 a jury sided with Coca-Cola.

## Ice cream
The rule sets a least weight. Milk is the Agriculture Department's table for whole plain milk in 2021, pounds divided by gallons.

| One gallon | Pounds |
|---|---|
| ice cream, at least | 4.5 |
| whole milk | 8.6 |

"Artificial color need not be declared in ice cream", says the rule, except where a safety rule for the dye demands it. Yellow No. 5 must be named. The FDA recommends naming all colors. The exception for butter, cheese and ice cream is in the law itself, 21 U.S.C. 343(k).

## Product of USA
Until the end of 2025, meat from an animal that was born, raised and slaughtered in another country could be sold as "Product of USA" if it was processed in the United States. The Agriculture Department had shoppers asked what the words meant. 16% picked that meaning.

| What the words mean | Picked by |
|---|---|
| only processed in the USA, the meaning at that time | 16% |
| born, raised, slaughtered and processed in the USA | 47% |

The new rule was published on March 18, 2024. Since January 1, 2026 the animal has to be born, raised, slaughtered and processed in the United States. The words are voluntary.

## What it means
In each case the rule gives a word a meaning that a shopper wouldn't guess. Often the small print explains it: the creamer has to say "a milk derivative", and irradiated food has to say so beside a logo. For the color in ice cream and the amount of each herb in a blend, the label can leave it out.

## What the other side says
- The facts are on the package. A caseinate must be followed by its source, and a juice label must say that the named juice is a flavor or give its share.
- Milk is an allergen that the law wants named in plain words.
- The FDA's rule says that food may be safely irradiated under its conditions.
- Ice cream needs some air for its texture, and the package gives the weight of a serving in grams.
- A jury didn't find that Coca-Cola's label had misled shoppers.

## What speaks against a big reading
- The rules allow these things. They don't say how many products do them.
- "Wheat flour" is flour from wheat. The rule has no trick in it, only a name that many people take for whole wheat.
- A maker may always say more than the rule asks.
- The eight words were chosen because they surprise. Many other label words are defined tightly: "no added sugar" also rules out added jam, jelly and concentrated fruit juice.

More in `LIMITS.md`.

## Sources
Every address, day and checksum is in `sources.tsv`. The rules themselves are in `sources/` as the Government Publishing Office prints them.

## How to check
`python3 build/count.py --check` reads the rules in `sources/` again, looks for each passage word for word, and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow).
