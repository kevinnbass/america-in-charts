# A city ordered a man to stop before about 12 guests could pray at his house

**On January 19, 2021, an Orthodox Jew in University Heights, a suburb of Cleveland, invited around twelve people to pray at his house on the Sabbath. Two days later the city's letter demanded that he "immediately cease and desist". He canceled the prayer that night, paid $400 to ask for a permit, and sat through an online hearing of more than three hours. The next day one of the city's own planning commissioners wrote that he didn't know why anyone would need a permit to have 10 friends over to pray. On February 18, 2022, 393 days after its letter, the city offered him a paper saying that regular private prayer with invited guests needs no permit. The Supreme Court heard the case, No. 25-965, on December 9, 2026.**

![The passage on page 12 of the city's brief: a planning commissioner did not know why anyone would need a special use permit to invite 10 friends to pray with them, or how this would be different than his having friends over regularly for parties. Below it: about 12 people invited to pray, more than 3 hours of hearing about it](CARD.png)

![A line of 2,150 days drawn to scale: day 0, he invites them; day 2, the city's letter; day 3, $400 to ask for a permit; day 44, the hearing; day 395, the offered paper; day 2,150, the Supreme Court](CARD_2.png)

## The days

| Day | Date | What happened | Where |
|---|---|---|---|
| 0 | January 19, 2021 | He emails an invitation to around twelve people | Court of Appeals, page 2 |
| 2 | January 21, 2021 | The city's letter: cease and desist. That night he cancels the prayer | Joint Appendix, pages 190 and 199 |
| 3 | January 22, 2021 | He applies for a permit. The fee is $400 | Joint Appendix, pages 13 and 201 |
| 44 | March 4, 2021 | The hearing, "well over three hours" in the mayor's words. The commission postpones a decision | Joint Appendix, page 337 |
| 45 | March 5, 2021 | A commissioner writes the sentence on the first card | Joint Appendix, page 282; city's brief, page 12 |
| by 49 | March 9, 2021 | A second commissioner's view stands in the same thread: what he described "does not require a special use permit" | Joint Appendix, page 277 |
| 63 | March 23, 2021 | He withdraws the application. The mayor says that the city's order "remains in effect" and that "congregating" there without a permit "is a violation of city law" | Joint Appendix, pages 337 to 339 |
| 395 | February 18, 2022 | The city offers him the paper | City's brief, page 15 |
| | September 2022 | He sues | City's brief, page 17 |
| 1,015 | October 31, 2023 | The mayor testifies under oath | Joint Appendix, pages 319 to 325 |
| | November 13, 2025 | A federal appeals court rules against him: he had sued too early | Court of Appeals, pages 2 to 6 |
| | July 2026 | He sells the house and has left the city | City's brief, page 24 |
| 2,150 | December 9, 2026 | The Supreme Court hears the case | Transcript |

## The words

- **The city's letter:** "The City hereby notifies you that the use of the Premises as a place of religious assembly and/or in operation of a shul or synagogue is prohibited."
- **The man, the next morning:** he wanted a permit "to have friends come over to pray at my house".
- **The mayor to residents, March 23, 2021:** "Let there be no confusion, congregating" at his house or any other in such a zone "without a special-use permit is a violation of city law." The mayor went on to speak of "activities consistent with" a house of assembly, and said: "If you observe such activities, and I hope you do not, but if you do, you may report them to the city".
- **The mayor under oath,** asked whether he had considered telling the man that a small group needed no permit: "No, I don't -- no, I did not." He agreed that ten or so people could pray there without one, and called a small prayer gathering "not the city's business at that point".
- **The city's lawyer in the Supreme Court,** on the sentence that no one needs a permit to pray in America: "Duh."
- **A justice:** "if 'Duh,' then how do you defend your client's actions in this case?"

All of them, with page and address, are in `tables/quotations.tsv`.

## What it means

The city's zoning rules ask for a permit for a "house of worship" in a street of houses. The fight is over when a living room becomes one. A man with about twelve guests got an order first. The sentence that a small group needs no permit came later: from two commissioners in emails to each other, from the city in the paper of 2022, and from the mayor under oath in 2023.

It isn't about one faith. Muslim, Hindu and Quaker groups filed a brief together on his side, and so did Catholic bishops and the Church of Jesus Christ of Latter-day Saints.

## What the other side says

- **It looked like the opening of a synagogue.** The invitation announced an "inauguration", introduced "our Rabbi", spoke of a "shul", a word that can mean a synagogue or a small prayer group, and asked people to "spread the word". The mayor testified: "We sent a cease-and-desist letter because we believed he was opening a synagogue in his home."
- **The letter was about houses of worship.** The city says that it never told him that a small prayer group needed a permit, and that no rule of the city barred one. The mayor's words of March 23, 2021, stand above.
- **Nothing was decided.** He withdrew the application before the commission ruled. Two courts held that he had sued too early.
- **The city gives such permits.** Its brief names several house synagogues that got one and says that the record shows no refusal.

## What speaks against a big reading

- **It is one case in one city.** It shows nothing about how often this happens.
- **The commissioner on the card saw two sides.** In the same email he wrote that a group with a name and a hired prayer leader "may be qualitatively different", and that the man's actions pointed "toward a real house of prayer".
- **He was not fined for praying.** The letter spoke of possible citations.
- **The neighbor who wrote to the mayor belonged to a synagogue himself** and complained about unlicensed ones.
- **The paper of 2022 was an offer in a dispute.** The man's lawyers call it a settlement offer that kept several restrictions on group prayer.
- **The Supreme Court's question is narrow:** whether he could sue before the city had made a final decision.

More in `LIMITS.md`.

## Files and how to check

- `tables/time_line.tsv` and `tables/quotations.tsv`: the days and the quotations. `sources.tsv`: the papers, with address and sha256. `sources/`: what the tables are made from, and the lines of the city's brief that are on the card.
- `python3 build/count.py --check` makes the tables again, counts the days and stops on a change. With `papers=FILE.txt city=FILE.txt hearing=FILE.txt` it looks up each quotation in texts that you saved yourself.
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. U.S. Court of Appeals for the Sixth Circuit, No. 24-3876, November 13, 2025: https://www.opn.ca6.uscourts.gov/opinions.pdf/25a0310p-06.pdf
2. Supreme Court, No. 25-965, Joint Appendix, August 31, 2026: https://www.supremecourt.gov/DocketPDF/25/25-965/422570/20260831153915103_Grand%20Merits%20Joint%20Appendix.pdf
3. The city's brief, October 23, 2026: https://www.supremecourt.gov/DocketPDF/25/25-965/430462/20261023112121645_Grand%20Brief%20of%20Respondents.pdf
4. The man's brief, August 31, 2026: https://www.supremecourt.gov/DocketPDF/25/25-965/422565/20260831153238712_Grand%20Merits%20Opening%20Brief.pdf
5. The man's reply, November 23, 2026, page 24: https://www.supremecourt.gov/DocketPDF/25/25-965/433640/20261123143710254_Grand%20Merits%20Reply.pdf
6. Transcript of the hearing, December 9, 2026, pages 64 and 65: https://www.supremecourt.gov/oral_arguments/argument_transcripts/2026/25-965_4315.pdf
7. Brief of Muslim, Hindu and Quaker groups, September 8, 2026: https://www.supremecourt.gov/DocketPDF/25/25-965/423446/20260908165049741_25-965%20Amicus%20Brief.pdf
8. The docket: https://www.supremecourt.gov/docket/docketfiles/html/public/25-965.html
