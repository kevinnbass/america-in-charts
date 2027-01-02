# The Times corrected a false story, then defended it in court

**In March 2023 The New York Times put a freshman on the University of Alabama's basketball team in a car at a deadly shooting. He wasn't there. The paper corrected the article in June 2023, days after he sued. In court it went on to argue that the article was "substantially true", because he was "involved". On May 28, 2026, a federal judge wrote that the statements about him "were false" and let the case go to trial. In August 2026 a jury found that the paper had defamed him and awarded $9.25 million. The court has since cut that sum under Alabama law.**

A 23-year-old mother was killed that night.

![A time line from the story of March 2023 to the verdict of August 2026, with two passages cut from the judge's order: the article was "substantially true" as a matter of law, and: were false, and this lawsuit followed](CARD.png)

## The time line

| Day | What happened | Days since the story | Source |
|---|---|---|---|
| January 15, 2023 | The shooting in Tuscaloosa, Alabama | -59 | Order of 2026, page 1 |
| March 15, 2023 | The Times publishes the story | 0 | Order of 2025, page 2 |
| March 17, 2023 | The Times says that it stands by the story | 2 | Order of 2025, page 3 |
| May 30, 2023 | He sues | 76 | Order of 2025, page 4 |
| June 2, 2023 | He gives the Times an interview; the paper then acknowledges the error and corrects the article | 79 | Order of 2025, pages 3 and 4; The Volokh Conspiracy |
| May 28, 2026 | The judge denies the Times a ruling without a trial | 1,170 | Order of 2026, page 19 |
| August 20, 2026 | The jury finds defamation and awards $9.25 million | 1,254 | Associated Press |

## The words

| Who | What it is about | The words | Source |
|---|---|---|---|
| The judge | The statements that put him in the car and at the scene | "were false, and this lawsuit followed." | Order of 2026, page 2 |
| The Times, as the judge gives its argument | Why no trial was needed | "the article was 'substantially true' as a matter of law" | Order of 2026, page 13 |
| The judge | The answer | "The court disagrees." | Order of 2026, page 13 |
| The judge | Where he was | "was not at the scene of the shooting when it occurred" | Order of 2026, page 16 |
| The Times, its own story on the verdict, August 20, 2026 | How rare such a loss is | "had not lost a defamation lawsuit brought in the United States over one of its articles in more than 50 years" | The New York Times, "New York Times Loses Defamation Lawsuit in Alabama"; also in the Associated Press |
| The Times, its spokesman after the verdict | What the error was | "an honest mistake" | Associated Press |

![The Times's own sentence on the verdict, that it had not lost a defamation lawsuit in the United States over one of its articles in more than 50 years, above the sum of $9.25 million](CARD_2.png)

## What it means

A correction tells the readers that a story was wrong. A defense of "substantially true" tells a court that the story was right in what matters. The Times did both with the same article.

The argument went like this. The article's first sentence said that members of the team were "involved" in the shooting. By the paper's reading only that sentence counted, and he was "involved". The judge wrote that a reasonable jury could find that he was not.

At the trial the argument changed. By the paper's own report of August 20, 2026, its lawyers argued that the article was not defamatory because it "did not convey" that he had been involved in the shooting, even if it wrongly put him at the scene. The order has the other argument on pages 13 and 17. The two answer different questions, whether a story is true and whether it harms a name, and a defendant may use both.

## How the story came to print

- For his presence the article cited one person, unnamed, who was familiar with the investigation.
- By the university's account in court, the reporter reached out to it "only four hours before publishing the article".
- His father and the university's athletic director denied it after the story ran. The paper added the denials, went over its reporting and changed nothing else until he sued.

## What the other side says

- **The Times:** It corrected the article within days of the lawsuit and said that it regretted the error. After the verdict its spokesman called the error "an honest mistake" and the verdict and the sum contrary to law and not supported by the evidence.
- **On the university:** Witnesses for the Times testified that the university's staff gave no useful information, and that this prevented or delayed accurate reporting. A student manager, who was the real passenger, testified that an official told him on March 14 or 15, 2023, before or as the story ran, to answer the press with "no comment", and that everybody in the room understood that he had been the passenger.

## What speaks against a big reading

- **He had been in that car earlier the same night.** He rode in it from the Strip, a street of bars, to a restaurant. When the driver left the restaurant, he didn't get in, and a student manager did.
- **He was near.** On the way back to his dorm he and two friends drove past the street to which the car had gone. They were two or three blocks away when the shots fell.
- **He didn't give the paper a full interview until June 2, 2023.** The university had told him not to answer the press on the shooting.
- **The sum has been cut, and nothing is final.** Alabama caps punitive damages at three times the compensatory damages. Motions to throw out the verdict and to lower the sum further were open in November 2026. An appeal is possible.
- **It is one case.** By the paper's own count it is the first such loss in the United States in more than 50 years.

More in `LIMITS.md`.

## Files and how to check

- `tables/time_line.tsv` and `tables/side_by_side.tsv`: every day and every quotation, with page and address.
- `sources.tsv`: the sources. `sources/dates.tsv` and `sources/quotations.tsv`: what the tables are made from. `sources/order_page_2_were_false.png` and `sources/order_page_13_substantially_true.png`: the two passages cut from the order.
- `python3 build/count.py --check` makes the tables again and stops on a change. With `order2026=FILE.txt` and so on it looks up each quotation in a text that you saved yourself.
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. U.S. District Court, Northern District of Alabama, 7:23-cv-00692, document 172, May 28, 2026: https://www.govinfo.gov/content/pkg/USCOURTS-alnd-7_23-cv-00692/pdf/USCOURTS-alnd-7_23-cv-00692-2.pdf
2. The same case, document 149, October 7, 2025: https://www.govinfo.gov/content/pkg/USCOURTS-alnd-7_23-cv-00692/pdf/USCOURTS-alnd-7_23-cv-00692-1.pdf
3. Associated Press, printed by WAKA 8, August 21, 2026: https://www.waka.com/2026/08/21/jury-awards-former-alabama-basketball-player-9-25-million-in-verdict-against-the-new-york-times/
4. The Volokh Conspiracy, June 8, 2023, with the correction: https://reason.com/volokh/2023/06/08/libel-lawsuit-prompts-correction/
5. The Savory Tort, November 2026, on the cap, the cut and the open motions: https://www.thesavorytort.com/2026/11/ala-defamation-verdict-evidences.html
6. The New York Times, "New York Times Loses Defamation Lawsuit in Alabama", August 20, 2026: https://www.nytimes.com/2026/08/20/business/media/new-york-times-defamation-lawsuit-alabama.html
