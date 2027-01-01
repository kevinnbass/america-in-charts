# In France, a private paternity test can bring a year in prison or a fine of 15,000 euros

**In France a paternity test is allowed only when a judge orders it in a court case. Whoever makes one outside the law risks up to one year in prison or a fine of 15,000 euros (Penal Code, article 226-28). Whoever just orders one risks a fine of up to 3,750 euros (article 226-28-1). The consent of everybody tested doesn't change that.**

![French Penal Code, article 226-28, in French and English: one year in prison or a fine of 15,000 euros; 3,750 euros for the father who just orders a test](CARD.png)

## The numbers

| What | Number | Who says so |
|---|---|---|
| The most for making the test outside the law | one year in prison or 15,000 euros | Penal Code, article 226-28 |
| The most for asking for one | 3,750 euros | Penal Code, article 226-28-1, and Service-Public |
| Years of bringing up the child after which the legal parentage can't be contested | more than 5 | Service-Public |
| Secret tests from France in a year, at least | 10,000 | a court expert in 2007, quoted by the Conseil d'État in 2009 |
| Tests ordered by judges in a year, about | 1,500 | Conseil d'État, 2009 |
| Secret tests for each one ordered by a judge | 6.7 | our arithmetic |
| Convictions for all banned genetic tests together, 2020 to 2024 | fewer than 5 | Justice Ministry, as quoted by a law firm from a parliamentary report |

**"Or", not "and".** Service-Public lists the prison term and the fine under each other, and the data protection office writes "and". The article itself says "ou", "or".

## When a judge can order one

Service-Public names the aims: to establish or contest legal parentage, to get or end support, or to identify a dead person in a police inquiry. A man who is already the legal father and only wants to know therefore has to contest his own fatherhood. He needs a lawyer. He doesn't need evidence first, and the judge can refuse the test only for a legitimate reason.

If he has taken part in bringing up the child for more than five years, the page says: "Vous ne pouvez pas contester" ("You can't contest"). Only the public prosecutor still can, in cases such as fraud.

## Why the rule exists

- **1994.** The rule comes from the bioethics laws of July 1994. The Senate's report on the bill, page 27, quotes the reason: the technique can lead to abuses "préjudiciables à la paix des familles", "harmful to the peace of families", by calling parentage into question outside the procedures set by law.
- **2011.** The fine for the person who asks for a test was added.
- **2013.** A senator asked if mutual written consent could be enough, as in neighboring countries. The Justice Ministry answered that no change was planned. It gave four reasons: free consent and no pressure; privacy; reliable laboratories; and no tests "qui ne répondraient qu'à un souci de convenance ou de curiosité personnelle", "that would only answer a wish for convenience or personal curiosity", without regard for the child's best interests.

## Customs

France's biomedicine agency wrote in 2024 that a test ordered online and sent by mail "peut être interceptée à la douane", "can be intercepted at customs". It gives no count of stopped kits. The same sentence prints an old fine of 1,500 euros and turns the article's number around.

## Other countries

| Country | Without consent | With consent |
|---|---|---|
| France | banned | banned without a judge |
| Germany | banned since February 2010 | allowed. Father, mother and child can each demand the consent of the other two, and the family court replaces a consent that is refused. It pauses the case where the truth would harm a minor child unbearably |
| United Kingdom | an offense, up to three years in prison | allowed |
| Switzerland | an offense | allowed. For a small child somebody other than the father has to consent, as a rule the mother |
| United States | "la liberté est totale", "freedom is total", in the words of the French agency | allowed |

The agency also lists Belgium, Italy and Spain among the countries where paternity tests are allowed.

![Germany's family court has to replace a consent that was not given; France's Justice Ministry speaks of convenience or personal curiosity](CARD_2.png)

## What it means

Other countries punish the secret. France also bans the open test that everybody agrees to. The question "Is this my child?" can be put only as a lawsuit, and after five years of fatherhood not even that way.

## What the other side says

A father can go to a judge, and the judge can refuse the test only for a legitimate reason. The rule protects the child, who didn't ask to have a parent taken away, and it protects everybody's genetic data. French law doesn't rest parentage on biology alone: whoever brought up the child as a parent counts, too.

## What speaks against a big reading

- **Almost nobody is punished.** A law firm quotes the Justice Ministry's count from a report of the National Assembly: fewer than five convictions from 2020 to 2024, for all banned genetic tests together. The national ethics committee wrote in December 2026 that the penalty for the customer "n'est en pratique pas appliquée", "isn't applied in practice".
- **The customer faces a fine, not prison.** The prison term is for making the test. In 2009 the Conseil d'État thought that article 226-28 could in principle reach the customer as well; since 2011 the customer has an article of their own.
- **The rule isn't made against men.** It covers mothers and grown children just the same.
- **Britain's penalty for a secret test is higher than France's.**
- **The 10,000 is one expert's estimate from 2007.** The Conseil d'État itself calls a number "délicat", a delicate matter.

More in `LIMITS.md`.

## Sources

1. Service-Public, paternity tests: https://www.service-public.gouv.fr/particuliers/vosdroits/F14042
2. Penal Code, article 226-28, as reprinted by Kohen Avocats: https://kohenavocats.com/code-penal-article-226-28/ ; official address: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000042919801
3. Agence de la biomédecine, July 2024, pages 53 and 54: https://www.agence-biomedecine.fr/IMG/pdf/20240704_rapportencadrementinternational_mise0jour2024_vdef.pdf
4. Service-Public, contesting parentage: https://www.service-public.gouv.fr/particuliers/vosdroits/F36527/0
5. French Senate, report no. 230, January 12, 1994, page 27: https://www.senat.fr/rap/1993-1994/i1993_1994_0230.pdf
6. French Senate, written question no. 06644: https://www.senat.fr/questions/base/2013/qSEQ130506644.html
7. Conseil d'État, April 9, 2009, pages 83 to 85: https://www.vie-publique.fr/files/rapport/pdf/094000288.pdf
8. German Genetic Diagnosis Act, section 17: https://www.gesetze-im-internet.de/gendg/__17.html
9. German Civil Code, section 1598a: https://www.gesetze-im-internet.de/bgb/__1598a.html

The other addresses stand in `sources.tsv`.

## How to check

- `sources/passages.tsv` has the 22 quotations with their English; the translations are ours.
- `python3 build/count.py --check` makes the three tables again and stops on a changed digit. With `test=FILE` or another key of `sources.tsv` it looks up each quotation in a text that you saved yourself.
- `python3 build/draw.py` draws both cards (needs Pillow).
