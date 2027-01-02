# Fauci's diary of January 31, 2020, and his White House answer of April 17, 2020

**On January 31, 2020, scientists told Anthony Fauci on the phone that a piece of the new virus "could not have occurred naturally". He wrote it in his diary. 77 days later, on April 17, 2020, a reporter asked him at the White House if the virus "possibly came out of a laboratory in China". He cited a study that pointed to an animal, and said: "I don't have the authors right now, but we can make that available to you." Four of its five authors had been on a conference call with him on February 1. His answer mentions neither the call nor what he had been told on January 31. Two days later he sent a reporter the paper.**

Anthony Fauci was the director of the National Institute of Allergy and Infectious Diseases and a member of the White House Coronavirus Task Force.

![Above, the line of January 31, 2020, from Anthony Fauci's diary; below, his words at the White House on April 17, 2020](CARD.png)

![Five figures for the five authors of the study: four had been on the call with him on February 1, 2020, one had not](CARD_2.png)

## Every number

| What | Number | Where |
|---|---:|---|
| Days from the phone call to the White House answer | 77 | diary, PDF p. 13; transcript of April 17, 2020 |
| Authors of the study | 5 | House report, PDF p. 42 |
| Authors who had been on the call of February 1, 2020 | 4 | House report, PDF p. 69: one author "was not on the February 1 Conference Call" |
| Days from the answer to the paper sent to a reporter | 2 | House report, PDF p. 92: April 19, 2020 |

## The words, in order of time

**January 31, 2020, diary, PDF p. 13.**

> "The people on the phone felt that the mutations around the furine cleavage site of the spike protein could not have occurred naturally since it would require an evolutionary 'jump that they found nowhere in bat isolates."

> "They bring up the possibility that this could have been deliberately inserted and either accidentally released or deliberately released by a crazy person in the lab, the former being the most likely."

"The former" is the accident, against a release on purpose, in case something had been inserted. It doesn't say that a lab was more likely than nature.

**February 1, 2020, diary, PDF p. 14.** A conference call, with a list of those who took part. Two of the scientists held that the virus was natural; "the rest felt that deliberate insertion was possible".

**March 17, 2020.** The study is published. The House report quotes its finding, PDF p. 43: "we do not believe that any type of laboratory-based scenario is plausible."

**April 17, 2020, the White House.**

> **A reporter:** "Could you address these suggestions or concerns that this virus was somehow manmade, possibly came out of a laboratory in China?"
>
> **Anthony Fauci:** "There was a study recently that we can make available to you, where a group of highly qualified evolutionary virologists looked at the sequences there and the sequences in bats as they evolve. And the mutations that it took to get to the point where it is now is totally consistent with a jump of a species from an animal to a human."
>
> "So, I mean, the paper will be available — I don't have the authors right now, but we can make that available to you."

**April 19, 2020.** A reporter asks for the paper and is sent it the same evening (House report, PDF p. 92).

**May 26, 2021, diary, PDF pp. 751 and 752.** After a Senate hearing he writes that senators had asked "questions with a hint of the conspiracy theory that somehow the Chinese let the virus escape from a lab and possibly the NIH inadvertently contributed to this by funding the lab to do research on coronavirus". The same entry says that he is "calling for a thorough investigation".

## What it means

The country asked the question that scientists had brought to him in January. It got a study. It didn't get the phone call, the doubt or the conference call with four of the authors. That he should have said so is an opinion.

## What the other side says

- **The scientists changed their minds.** In his diary on June 7, 2021 (PDF p. 767), Fauci writes that some of them looked "more carefully" in the weeks after the call and were convinced that it was natural.
- **He had said that the lab was a possibility.** In the same entry he writes that he had been "talking about it openly back then".
- **He did hand over the paper.** The House report shows the request and quotes his reply of the same evening, which lists the study (PDF p. 92).
- **It wasn't his call.** He told the House committee that another scientist organized it: "it wasn't my call who was in and on" (House report, PDF p. 52). In the diary of January 31 he writes that he suggested getting "a larger group" together, and on June 7, 2021, that "I called together by phone a group".

## What speaks against a big reading

- **Possible isn't likely.** The scientists raised a possibility, and scientists may change their minds.
- **His own memory of the February 1 call changed.** In 2020 he wrote that two held it to be natural and the rest thought insertion possible. In June 2021 he wrote "about half" and "the other half".
- **A group of experts met within days.** On February 6, 2020, he writes that it "decided that there was no clear evidence of malfeasance, but it should be looked into" (diary, PDF p. 17).
- **He called for an investigation in May 2021.** His diary says what for: "merely to put to rest the extraordinary amount of speculation and conspiracy theories" (PDF p. 751).
- **The origin isn't settled.** Nothing here decides it.

More in `LIMITS.md`.

## Files and how to check

- `tables/what_was_said_and_when.tsv`: 16 short passages with day, page and address. `tables/numbers.tsv`: the four numbers.
- `sources/passages.tsv` and `sources/authors_of_the_study.tsv`: what the tables are made from. `sources/diary_pdf_p13_three_lines.png`: the three lines on the card, cut out of the released page.
- `python3 build/count.py --check` makes the tables again and stops on a change. With `diary=FILE house=FILE briefing=FILE` it also looks up each passage in the text of the papers that you saved yourself.
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. Office of Senator Rand Paul, "Tony's Diary Package", July 24, 2026, PDF pp. 13, 14, 17, 751, 752 and 767: https://www.paul.senate.gov/2026-07-24_tonys-diary-package/
2. U.S. House Select Subcommittee on the Coronavirus Pandemic, "After Action Review of the COVID-19 Pandemic: The Lessons Learned and a Path Forward", December 4, 2024, PDF pp. 42, 43, 52, 69 and 92: https://oversight.house.gov/wp-content/uploads/2024/12/2024.12.04-SSCP-FINAL-REPORT-ANS.pdf
3. The White House, "Members of the Coronavirus Task Force in Press Briefing", April 17, 2020: https://trumpwhitehouse.archives.gov/briefings-statements/remarks-president-trump-vice-president-pence-members-coronavirus-task-force-press-briefing-april-17-2020/
