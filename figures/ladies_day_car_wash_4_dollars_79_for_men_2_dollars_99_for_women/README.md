# California car washes charged men up to $4.79 and women $2.99 on "Ladies' Day", until a court ruled against it in 1985

**In the spring of 1979, a man asked several car washes in Orange County, California, for the "Ladies' Day" price, and they refused. He testified that one cashier told him: "[n]o, I don't see you wearing a skirt." On October 17, 1985, all seven justices of California's highest court sided with him. Prices that depend on a customer's sex break the state's civil rights law.**

![The widest price gap in the ruling, 2.99 dollars for women and 4.79 dollars for men, and a cashier's words, I don't see you wearing a skirt](CARD.png)

## The prices in the ruling

| Where | Men paid | Women paid | Women paid less by |
|---|---|---|---|
| Car washes, smallest gap | $3.75 | $3.60 | 4 percent |
| Car washes, widest gap | $4.79 | $2.99 | 38 percent |
| Nightclub, "Ladies' Night" | $2 | free | 100 percent |

The prices at the car washes are in footnote 2 of the ruling, the price at the nightclub's door on page 27.

## What happened

- **1979.** The man was 18. He asked at the car washes, and he also asked a nightclub for the free admission that he had heard offered to "girls" on the radio. At another car wash, he testified, the cashier "screamed" at him: "[n]o, are you a lady?"
- **The trial.** He went to trial against seven car washes and the nightclub. The trial court ruled against him on every point.
- **1985.** The Supreme Court of California reversed that: "Absent a compelling social policy supporting sex-based price differentials, such discounts violate the Act." Five justices stood behind the opinion, one agreed with the result and one with the judgment only.

## "Ladies' Night"

![The nightclub's price at the door, free for women and 2 dollars for men, and the court's words, for the benefit of the nightclub](CARD_2.png)

The club argued that its discount made up for the lower incomes of women. The court answered that Ladies' Night there "is not for the benefit of women, but for the benefit of the nightclub." The club's own people had testified that it was the night with the greatest revenue.

## What it means

The law says that businesses owe their customers equal treatment "no matter what their sex". The court read it as written, for a man as well. A bargain is still allowed. It has to be one that anybody can get: the court names a coupon, a cheaper day for all, or even "a certain color shirt".

## What other courts said

| State | Year | Who decided | What it was about | Result |
|---|---|---|---|---|
| Washington | 1981 | Supreme Court | half-price tickets for women on "ladies' night" in Seattle | allowed |
| Pennsylvania | 1984 | Commonwealth Court | a bar that took a $1 cover charge from men and let a woman in free | breaks the state's law |
| California | 1985 | Supreme Court | "Ladies' Day" at car washes and "Ladies' Night" at a nightclub | breaks the state's law |
| California | 2007 | Supreme Court | a club that charged men more at the door | customers can sue without having asked for the lower price |

This is no full list of states.

## What the other side says

- **Nobody was hurt.** The trial court found that "Ladies Day" was "not calculated to make men feel unwelcome". The higher court answered that the law asks for equal treatment, whatever the intent.
- **It brings people together.** The nightclub said that Ladies' Night helps men and women meet. The court called that "a far cry" from the reasons that have justified exceptions.
- **It will end all discounts.** The court listed the many that stay legal.
- **Washington State's highest court saw it the other way** in 1981: it found no discrimination against men as a class and no damage to the man who sued.

## What speaks against a big reading

- **The sums were small**, from 15 cents to $1.80 at the car washes.
- **The cashier's words are testimony.** They come from the man who sued, as the court quotes him.
- **It is the law of one state.** Other states decide for themselves.

More in `LIMITS.md`.

## Sources

1. Supreme Court of California, 40 Cal.3d 24, October 17, 1985: https://scocal.stanford.edu/opinion/koire-v-metro-car-wash-28485/
2. Supreme Court of California, 41 Cal.4th 160, May 31, 2007: https://www.courtlistener.com/opinion/2622140/angelucci-v-century-supper-club/
3. Supreme Court of Washington, 96 Wn.2d 338, 1981: https://www.courtlistener.com/opinion/1188541/maclean-v-first-northwest-industries-of-america-inc/
4. Commonwealth Court of Pennsylvania, 80 Pa. Commonwealth Ct. 453, February 27, 1984: https://www.courtlistener.com/opinion/6497037/commonwealth-v-dobrinoff/

Checksums: `sources.tsv`.

## How to check

`python3 build/count.py --check` works out the percentages and the count of justices again and stops on a changed number. With `ruling=FILE` it also looks up every quotation in a copy of the ruling that you saved yourself. `python3 build/count.py` writes the tables, `python3 build/draw.py` draws the cards (needs Pillow).
