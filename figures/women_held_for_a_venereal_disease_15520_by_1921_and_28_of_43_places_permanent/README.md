# 15,520 women held for a venereal disease by 1921, and 28 of 43 places permanent

**From May 1918 to January 1, 1921, 15,520 women and girls with a venereal disease were held in 43 detention houses and reformatories that the United States government helped pay for, to protect soldiers and sailors. When the report on it was printed in 1922, 28 of the 43 were "now permanent".**

![The number 15,520 beside the report's own sentence: Twenty-eight are now permanent factors in the communities in which they are located](CARD.png)

The source is the government's own report: "Detention Houses and Reformatories as Protective Social Agencies in the Campaign of the United States Government Against Venereal Diseases", U.S. Interdepartmental Social Hygiene Board, June 1922.

| What | Number | Page |
|---|---|---|
| Women and girls with a venereal disease, held | **15,520** | 3, 31, 33 |
| Places that got federal money | 43 | 3 |
| of them "now permanent" | **28** | 3 |
| of them owing "their very existence to Federal help" | 16 | 3 |
| Average stay in a detention house | 70 days | 3, 31 |
| Average stay in a reformatory | 365 days | 3, 31 |
| Detention houses with guards, barbed wire, both, or police supervision | 17 of 32 | 74, 75 |
| Women treated in these 17 houses, of 13,664 in all 32 (71.7 percent) | 9,794 | 75 |
| Detention houses with "freedom under supervision" | 15 of 32 | 74, 75 |
| First offenders among all women and girls admitted | 3,586 | 69 |
| All admitted, sick or not | 18,063 as printed | 69 |
| Federal money, dollars of the time | $427,089.76 | 3, 29 |
| Federal share of the cost of keeping them | 15.1 percent | 31 |

## The emergency, and who used it

In February 1918 President Wilson set $250,000 aside from his "national security and defense fund" for the "custody and rehabilitation of girls and women" found to be "a menace to the health and morals of the men in training" (p. 24). The law of July 9, 1918, made a board with the Secretaries of War, the Navy and the Treasury on it, and gave $1,000,000 to help the States with "civilian persons whose detention, isolation, quarantine, or commitment to institutions" would protect the armed forces (p. 12).

The fighting ended on November 11, 1918. The count runs on to January 1, 1921.

## What the report called them

The summary on page 3 calls all 15,520 "infected prostitutes". The rest of the report doesn't bear that out:

- Page 68 tells of "a young married woman infected by her husband, who went voluntarily into quarantine". It lists her among "infections for which the victims were not responsible".
- Page 114 tells of a woman in Macon, Georgia, who asked to be admitted and stayed for a double course of treatment. She was "not in any sense a prostitute".
- Page 69 counts 3,586 first offenders.

**Of whom are the 3,586?** Of the women admitted. Page 46 says of the 3,028 in the detention houses that they are counted among all admissions, "whether diseased or not". Page 69 then prints percentages that fit only the sick ones, and calls the 3,586 "26 per cent of those admitted as sex offenders, infected with venereal disease". The report doesn't say how many of them are among the 15,520. Table 3 has each reading.

## What they got

![Page 9 of the report: an extraordinarily profitable business proposition, a financial return of at least 3,000 per cent](CARD_2.png)

Page 9 calls money for "adequate, modern, discriminating detention-home and reformatory programs" an "extraordinarily profitable business proposition" and puts the return at "at least 3,000 per cent". That is the report's estimate of hospital costs saved on soldiers and sailors. It rests on assumed numbers: three exposures a day for each woman and one infection in 15 exposures (pp. 4 to 7).

| What became of the 43 places (p. 3) | Places |
|---|---|
| now permanent | 28 |
| destroyed by fire | 5 |
| outlived their need | 4 |
| lacked local interest or money | 4 |
| absorbed | 1 |
| abandoned | 1 |

## What the other side says

- There was a war, and the diseases were real. The report prints 227,861 cases in the Army in 1918 (p. 7).
- There was no quick cure. Treatment took weeks or months, and 89.6 percent stayed until a doctor dismissed them as no longer infectious (p. 33).
- "Forcible detention was at no time an integral feature of the quarantine program" (p. 74). The same paragraph goes on to barbed-wire fences and guards "in certain localities".
- Many places gave schooling, work training and medical care, and the report's author saw them as protection for the women too.

## What speaks against a big reading

- **"Held" isn't "arrested".** Some women came by themselves, and some were serving a court sentence. The report has no total for either.
- **Washington paid a part.** States, counties and cities ran the places and paid 84.9 percent of the cost of keeping the women (p. 31).
- **Men were held, too.** Kansas had a quarantine camp for men on the grounds of its state penitentiary (In re McGee, Kansas Supreme Court, 1919). The 15,520 are women and girls.
- **"Permanent" isn't "unchanged".** Some of the 28 were reformatories that had stood before the war. Of the 28, 14 were places that the money had helped to start and 14 were older ones that it had helped to enlarge (page 70).
- **Many of the women had been before a court.** In 15 of the 32 detention houses a sentence had been pronounced, in 15 others the sentence was suspended until the doctor let the woman go (page 52). In all of them she was held until she was no longer infectious.
- **Courts set limits in places.** In 1921 a California court wrote that "a mere suspicion, unsupported by facts" is no ground for a quarantine (In re Arata).

More in `LIMITS.md`.

## Sources

- The report of 1922: https://archive.org/details/detentionhouses01storgoog
- Scott W. Stern, "The Long American Plan", Harvard Journal of Law and Gender, volume 38, 2015, on the same laws and what came after: https://journals.law.harvard.edu/jlg/wp-content/uploads/sites/88/2015/06/38.2-Stern-The-Long-American-Plan.pdf

## How to check

`sources/` has pictures of nine of the pages. `sources/numbers.tsv` and `sources/passages.tsv` say what stands on which page. `python3 build/count.py --check` adds the sums again and stops on a changed digit. `python3 build/draw.py` draws the cards (needs Pillow). By hand: 28 + 4 + 5 + 4 + 1 + 1 = 43 and 716 + 14,804 = 15,520.
