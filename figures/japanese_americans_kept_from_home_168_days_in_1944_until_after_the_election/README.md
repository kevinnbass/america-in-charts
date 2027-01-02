# Japanese Americans were kept from going home for 168 more days, until after the election of 1944

**On May 26, 1944, President Roosevelt's Cabinet discussed canceling the order that kept Japanese Americans from the West Coast. The Attorney General noted that the departments of War, the Interior and Justice had all agreed that it "could be done without danger to defense considerations", but "doubted the wisdom of doing it at this time before the election". On November 10, 1944, at the first Cabinet meeting after the election, it was decided to lift the order. That was 168 days later. It was lifted on December 17, 1944. In between, on July 29, 61,002 people were in the camps other than Tule Lake.**

![The Attorney General's sentence of May 26, 1944, with "without danger" and "before the election" marked, and below it November 10, 1944, 168 days later](CARD.png)

## Day by day

| Day | What happened | Days since May 26 | Where |
|---|---|---:|---|
| February 19, 1942 | President Roosevelt signs Executive Order 9066, on which the removal from the West Coast rests | | Summary, p. 2 |
| May 26, 1944 | The Cabinet discusses letting Japanese Americans go home | 0 | Chapter 8, p. 228 |
| June 12, 1944 | The President writes that it should be handled gradually, "for the sake of internal quiet" | 17 | p. 229 |
| July 3, 1944 | The commanding general on the West Coast writes that "there is no longer a military necessity for the mass exclusion" | 38 | p. 229 |
| July 29, 1944 | 61,002 people are in the camps other than Tule Lake | 64 | Ex parte Endo, p. 296, note 19 |
| November 10, 1944 | First Cabinet meeting after the election: it is decided to lift the exclusion | 168 | pp. 232-233 |
| December 17, 1944 | Public Proclamation Number 21 takes back the mass exclusion orders | 205 | p. 235 |

From the decision to the proclamation it took another 37 days, so 205 days passed between the May meeting and the end of the order.

## The numbers

| Number | What | Where |
|---:|---|---|
| 95,000 | people, two thirds of them citizens, whom the Attorney General wanted back in normal American life, as he wrote to the President at the end of 1943 ("about 95,000") | Chapter 8, p. 228 |
| 61,002 | people in the camps other than Tule Lake on July 29, 1944 | Ex parte Endo, p. 296, note 19 |
| 28,911 | people on indefinite leave from the camps on that day | the same note |
| 18,684 | people in the group held at Tule Lake on that day, with their minor children | the same note |
| 35,000 | of 110,000 removed people had moved to other parts of the country by December 1944 | Chapter 8, p. 234 |

![Three bars for July 29, 1944: 61,002 people in the camps other than Tule Lake, 28,911 on leave, 18,684 at Tule Lake](CARD_2.png)

## What it means

The emergency was the war with Japan. Families on the West Coast were taken from their homes under it and held in camps that "were surrounded by barbed wire and guarded by military police". By May 1944 the departments of War, the Interior and Justice had agreed that the families could go home. The order stayed in force until the voting was over.

Others in the government said so at the time:

- The Secretary of the Interior, whose department ran the camps, wrote to the President in June 1944: "[T]he continued retention of these innocent people in the relocation centers would be a blot upon the history of this country."
- The Under Secretary of State wrote to the President: "The question appears to be largely a political one, the reaction in California".
- The Assistant Secretary of War wrote at the end of October 1944 that among those who would decide "there is a disposition not to crowd action too closely upon the heels of the election."

Congress later set up a commission to go through the papers. It wrote in 1982: "The inescapable conclusion from this factual pattern is that the delay was motivated by political considerations."

## What the other side says

- **The President gave another reason in writing.** On June 12, 1944, he wrote: "I think the whole problem, for the sake of internal quiet, should be handled gradually". He wanted to find out how many families the West Coast would accept and to spread the others over the country. He didn't write that the election was his reason.
- **People cleared as loyal could leave the camps.** They could join the Army, go to college or take a job away from the West Coast. What was closed to them was home.
- **The general still wanted some individuals kept out.** His letter of July 3 goes on: "There is still a definite necessity for the exclusion of certain individuals."

## What speaks against a big reading

- **The sentence on the election is one man's note of one meeting.** The commission had it from the Attorney General's papers.
- **The election wasn't the only thing that pressed in November.** The commission writes that coming decisions of the Supreme Court were "spectres harrying the decision makers".
- **A yes in May would not have emptied the camps in May.** After the decision of November it took 37 days to the proclamation, and all the camps but Tule Lake were closed by January 1946.
- **"Motivated by political considerations" is the commission's judgment**, drawn from the order of events and the letters.

More in `LIMITS.md`.

## Sources

1. Commission on Wartime Relocation and Internment of Civilians, Personal Justice Denied, December 1982, summary: https://www.archives.gov/files/research/japanese-americans/justice-denied/summary.pdf
2. The same, chapter 8, "Ending the Exclusion": https://www.archives.gov/files/research/japanese-americans/justice-denied/chapter-8.pdf
3. Supreme Court of the United States, Ex parte Endo, 323 U.S. 283, December 18, 1944: https://tile.loc.gov/storage-services/service/ll/usrep/usrep323/usrep323283/usrep323283.pdf

## How to check

- `sources/passages.tsv` has the passages that every quotation and number comes from, with the page. They were read from the pictures of the pages, because the machine text of the scans is poor.
- `python3 build/count.py --check` counts the days again, compares every table, number and quotation with the passages and fails on one changed digit.
- `python3 build/count.py --check chapter_8=FILE summary=FILE endo=FILE` also compares copies that you saved yourself with the fingerprints in `sources.tsv`.
- `python3 build/draw.py` draws both cards (needs Pillow).
