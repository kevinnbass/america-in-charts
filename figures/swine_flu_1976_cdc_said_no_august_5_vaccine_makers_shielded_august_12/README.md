# It wasn't swine flu. The vaccine makers got their shield anyway.

**On August 5, 1976, the CDC said that the deaths after an American Legion convention in Philadelphia weren't swine flu. On August 12, seven days later, President Ford signed a law on the swine flu shot. People who were hurt by the shot couldn't sue the company that made it. They could sue the federal government instead.**

![Time line of August 1 to 12, 1976, every day drawn: news of the deaths on August 1, the CDC's no on August 5, the vote in both houses on August 10, the signature on August 12](CARD.png)

## The twelve days

| Day | What happened | Where it stands |
|---|---|---|
| August 1 | The press begins reporting a new disease in Pennsylvania. Its victims had been at an American Legion convention | study, p. 51 |
| August 2 | A bill that sends all claims from the swine flu program to the federal government goes to Congress | study, pp. 52 and 115 |
| August 3 | The health secretary tells a House subcommittee that there is a "possibility" that it is swine flu. The subcommittee then votes 6 to 4 for the bill | study, p. 115 |
| August 4 | no event of this table | |
| **August 5** | **The CDC announces its lab reports: it isn't swine flu.** The House Commerce Committee doesn't act on the bill | study, pp. 51, 52 and 115 |
| August 6 | President Ford urges passage before TV cameras. The Senate sends its bill straight to the floor | study, pp. 52 and 115 |
| August 7 to 9 | no event of this table. Staff members work on the bill, insurers prepare their coverage | study, pp. 52 and 115 |
| August 10 | The Senate passes the bill by voice vote, the House three to one | study, pp. 52, 53 and 116; the law's own history |
| August 11 | no event of this table | |
| **August 12** | **President Ford signs the bill** | study, p. 53; the law |

## What it means in plain words

In 1976 the government wanted every American to get a shot against swine flu. The four companies that made the vaccine wanted the government to carry most of the cost of lawsuits. Their insurers refused to cover the shot. A first bill got little sympathy in Congress in June. By the end of July, the study says, "all around the world there had not been a single case of swine flu for six months."

Then the deaths in Philadelphia were in the news, and for four days swine flu seemed possible. The new bill moved. When the CDC said no, the House committee "chose to sit on the bill". President Ford went before the TV cameras on August 6. His own reading copy has:

> "I am greatly relieved that these tragic deaths were not the result of swine flu. But let us remember one thing: they could have been. The threat of swine flu outbreak this year is still very genuine."

![President Ford's reading copy of August 6, 1976, with underlining by hand: I am greatly relieved that these tragic deaths were not the result of swine flu](CARD_2.png)

On page 2 it goes on:

> "I was keenly disappointed to learn last evening that the news from the doctors in Pennsylvania has led to another slowdown in the Congress."

Four days later both houses passed the bill, and most members of the House had no copy of it.

![Three quotations on the House debate of August 10, 1976: a federal appeals court, Congressman Moss and Congressman Eckhardt](CARD_3.png)

**What the law did.** All claims go "directly against the United States". That remedy "shall be exclusive of any other civil action" against the makers and the people who gave the shots. A federal court put it this way: the law "abolishes the cause of action against the vaccine manufacturer".

**What the insurers got.** They now covered the makers for what was left, and their premiums came to $8.5 million, in dollars of that time.

**What came of it.** More than 40 million civilians got the shot between October 1 and December 16, 1976. The swine flu epidemic never came. The program was stopped when cases of a rare paralysis, Guillain-Barre syndrome, turned up among people who had been vaccinated. In the lawsuits the government accepted that the vaccine can cause that disease "in some instances".

## What the other side says

- **The injured weren't left without a court.** They could sue the United States, on any ground on which they could have sued the maker. In the cases of Guillain-Barre syndrome the government agreed that nobody had to prove a fault, only that the vaccine was the cause.
- **A careless maker wasn't free.** The government could take back what it had paid if a maker had been negligent or had broken its contract.
- **The law barred the makers from a profit on the swine flu vaccine.**
- **Without the law there would have been no shots.** The makers wouldn't go on without insurance, and the insurers saw no way to put a price on millions of possible claims. The law says that the protection was "necessary".
- **The insurers' worry turned out to be right**, the appeals court wrote in 1980: many claims came.
- **"It wasn't party politics; President Ford wanted to protect the public health."** That is the study's own view.

## What speaks against a big reading

- **The fear was real, and so was the disease.** Legionnaires' disease killed people, and for four days swine flu was a possible cause.
- **Not every doubt was gone on August 5.** The CDC's director told a Senate subcommittee that day that it was "almost certainly" not swine flu. Some senators still worried about a link, and the subcommittee approved the bill.
- **"By then legislation was well on its way to enactment"**, the study writes of August 5. That the bill "might still be pending save for Legionnaire's Disease" is the judgment of its two authors, not a measured fact.
- **The paralysis was rare.** The risk was put at about 1 in 105,000, and the risk of death at 1 in 2 million. Of 1,098 reported cases, 532 had had the shot first. That isn't 532 people paralyzed by the shot: the disease also strikes people who had no shot, and most patients recover.
- **The woman in the Colorado case lost.** The court found that the vaccine hadn't caused her illness, which came seven months after it.
- **This is one law on one vaccine in 1976.** It says nothing about any other vaccine, and it is no advice for or against one.

More in `LIMITS.md`.

## Files and how to check

- `tables/twelve_days.tsv`: every day from August 1 to 12, with the place of each event in each source.
- `sources/events.tsv`, `sources/quotations.tsv`: what the table and the cards are made from, 18 short quotations with their pages.
- `sources/public_law_94_380.pdf`: the whole law. The findings of Congress stand on page 1114, the exclusive remedy on page 1116.
- `python3 build/count.py --check` makes the table again and stops on a change. With `study=FILE` it also looks up each quotation in the plain text of the study.
- `python3 build/draw.py` draws the cards (needs Pillow).

## Sources

1. Richard E. Neustadt and Harvey V. Fineberg, "The Swine Flu Affair: Decision-Making on a Slippery Disease", U.S. Department of Health, Education, and Welfare, 1978. The health secretary of 1977, Joseph Califano, had asked for it: https://archive.org/details/NCBIBookshelfTheSwineFluAffair1978
2. Public Law 94-380, August 12, 1976, 90 Stat. 1113: https://www.govinfo.gov/content/pkg/STATUTE-90/pdf/STATUTE-90-Pg1113.pdf
3. U.S. Court of Appeals for the D.C. Circuit, Hunt v. United States, October 29, 1980: https://www.courtlistener.com/opinion/384941/
4. U.S. District Court for the District of Colorado, In re Swine Flu Immunization Products Liability Litigation, 495 F. Supp. 1188, July 31, 1980: https://www.courtlistener.com/opinion/2007702/
5. Gerald R. Ford, "Statement by the President on Swine Flu", reading copy, August 6, 1976, Gerald R. Ford Presidential Library, Box 37: https://www.fordlibrarymuseum.gov/sites/default/files/pdf_documents/library/document/0122/1253000.pdf
