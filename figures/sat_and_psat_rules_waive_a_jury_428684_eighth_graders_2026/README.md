# The rules of the SAT, and of the PSAT for eighth graders, waive a jury trial

**To take the SAT, a student accepts rules in which "each party expressly waives any right to a jury trial in any lawsuit arising from or related to these Rules". The rules of the PSAT 8/9 have the same sentence. 428,684 eighth graders took the PSAT 8/9 in the 2025-26 school year. As far as the law allows, both sets of rules cap what College Board can owe a student at the test fee or $100, whichever is more.**

![Section 11 of the SAT Testing Rules, revised September 29, 2026, with the words "waives any right to a jury trial" marked, and the cap of $100 or the test fee from section 12](CARD.png)

## What the rules say

| Test | Rules of | The jury sentence of section 11 | Arbitration in place of "a judge or jury" | The most it can owe, or the fee if that is more |
|---|---|---|---|---|
| PSAT 8/9 | November 2, 2026 | yes | yes | $100 |
| PSAT 10 | November 2, 2026 | yes | yes | $100 |
| PSAT/NMSQT | September 9, 2026 | yes | yes | $100 |
| SAT, weekend | September 29, 2026 | yes | yes | $100 |
| SAT School Day | November 2, 2026 | yes | yes | $100 |
| ACT (another organization) | June 9, 2026 | own wording | yes | $250 |

The five College Board rules each call themselves "a legal contract between you and College Board".

- **Section 10** sends disputes to "binding arbitration or small claims court". A student who challenges a cancelled score can have one question decided: whether College Board acted in good faith and followed its own procedures.
- **Section 11** covers what is left for a court, in New York County, and waives the jury there. It binds both sides.
- **Section 12** is the cap. It holds "except to the extent finally determined to be prohibited by law".

## How many students

![Students who took each College Board test: PSAT 8/9 1,088,444, of them 428,684 eighth graders; PSAT 10 377,809; PSAT/NMSQT 2,986,867; SAT 1,954,833 in the class of 2026](CARD_2.png)

| Test | Students | Period |
|---|---|---|
| SAT | 1,954,833 | class of 2026, at least once in high school |
| PSAT/NMSQT | 2,986,867 | 2025-26 |
| PSAT 10 | 377,809 | 2025-26 |
| PSAT 8/9 | 1,088,444 | 2025-26 |
| of them eighth graders | 428,684 | 2025-26 |
| of them ninth graders | 641,345 | 2025-26 |
| of them without a grade given | 18,415 | 2025-26 |

College Board's report names nine states where the SAT is offered to all eleventh graders as the state's accountability test: Colorado, Connecticut, Delaware, Indiana, Michigan, New Hampshire, New Mexico, Rhode Island and West Virginia.

## Too young to sit on a jury

Federal law lets nobody under 18 serve on a federal jury (title 28, section 1865(b)(1)).

A minor can still sign a contract. In New York, as in the common law generally, the minor can later back out of it. That right has limits, as the next case shows.

## The case of 2020

Doe v. The College Board, 19 Civ. 6660, federal court in Manhattan.

1. College Board cancelled the scores of a group of students who took the SAT of May 4, 2019, most of them in Egypt and other countries of the Middle East. It said that it had found cheat sheets with answer keys and matching answers.
2. The students sued. They argued, among other things, that they were minors when they registered.
3. On February 24, 2020, the judge sent the case to arbitration. The students had not answered College Board's motion. The judge wrote that New York law gives minors "the right to disaffirm a contract", but that the students could not sue under the contract and drop its arbitration clause.
4. The students missed two deadlines to start the arbitration. They wrote that they could not travel to New York and named the costs. The judge noted that a video hearing had been an option.
5. On June 15, 2020, the case was dismissed with prejudice. The court did not decide whether the students had cheated.

## When College Board makes the mistake

On March 8 and 9, 2025, its app handed in the SAT of 10,086 students before their time was up (8,855 abroad, 1,231 in the United States), "due to an incorrectly configured security setting". College Board apologized and promised them a refund, a voucher for a free test and, where there was one, a makeup date. The rules for that weekend had the same jury sentence and the same cap.

## What speaks against a big reading

- **Small claims court stays open**, for either side.
- **Both sides give up the jury**, College Board too.
- **Such clauses are common** in consumer contracts, and courts enforce many of them. The judge of 2020 found this one valid.
- **The cap ends where the law forbids it.**
- **In 2025 College Board gave more than the cap asks:** the fee back and a free test.
- **A minor may be able to back out of a contract.** Section 11 doesn't change that law.

More in `LIMITS.md`.

## Sources

1. SAT Testing Rules: https://satsuite.collegeboard.org/testing-rules/sat
2. SAT School Day, PSAT/NMSQT, PSAT 10 and PSAT 8/9 Testing Rules: https://satsuite.collegeboard.org/testing-rules
3. 2026 SAT Suite of Assessments Annual Report, Total Group: https://reports.collegeboard.org/media/pdf/2026-total-group-sat-suite-of-assessments-annual-report-ada.pdf
4. ACT Examinee Terms and Conditions 2026-2027: https://www.act.org/the-act/terms
5. Title 28, section 1865: https://www.law.cornell.edu/uscode/text/28/1865
6. Doe v. The College Board, February 24, 2020: https://www.courtlistener.com/opinion/9854416/doe-1-v-the-college-board/ and June 15, 2020: https://www.courtlistener.com/opinion/9857055/doe-1-v-the-college-board/
7. College Board on the SAT of March 8 and 9, 2025: https://newsroom.collegeboard.org/what-happened-march-8-9-weekend-sat-and-what-college-board-doing-about-it

Every address, day and checksum: `sources.tsv`.

## How to check

- By hand: open the rules of a test, go to section 11 and read the last sentence.
- `python3 build/count.py --check` makes the tables again and stops on a change. With `sat=FILE` or `report=FILE` it also looks up each passage and number in a text that you saved yourself.
- `python3 build/draw.py` draws the cards (needs Pillow).
