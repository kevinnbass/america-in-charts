# Biden's White House and the word "malaise": in 0 of his doctor's 16 letters

**In July 2022 Joe Biden had COVID. By Anthony Fauci's diary of July 23, 2022, Biden's doctor told him that the White House's COVID coordinator was "really trying to manipulate" what the doctor said about the President's health. The coordinator didn't like the word "malaise", which was Biden's own word for how he felt, and was afraid that it would remind people of Jimmy Carter. The doctor's 16 public letters on that illness, July 21 to August 7, 2022, don't have the word. Two other things that the White House didn't want mentioned, a temperature of 99.4 degrees and muscle aches, are in his letters.**

![Words cut out of Anthony Fauci's diary of July 23, 2022, on the word malaise, and the count: 0 of 16 public letters have it](CARD.png)

## What the diary says

Fauci was Biden's chief medical adviser. He writes what the doctor told him on the phone that morning (PDF p. 985; the two names are replaced by their offices here):

> "[The doctor] told me that [the coordinator] is really trying to manipulate what [the doctor] says regarding the health of the president and [the doctor] is starting to get very aggravated by this."

> "In addition, [the coordinator] did not like the use of the word "malaise" which was the exact word the president used to describe how he felt. [The coordinator] was afraid that that word would bring up recall of president Jimmy Carter and the negative response that the country had to his describing "malaise" in the country."

> "[The doctor] pushed back and said that he would not sign off on anything if they force him to hold back on what the true symptoms are."

Carter's televised speech of July 15, 1979 came to be known as the "malaise" speech. The word isn't in it.

## Three points, and what the public letters have

| Point | What the diary says | In the letters |
|---|---|---|
| A temperature of 99.4 degrees | The coordinator "did not want [the doctor] to mention" it, "because then that would be a topic for the news discussion" | July 22: "a temperature yesterday evening to 99.4°F" |
| The word "malaise" | The coordinator "did not like the use of the word" | none of 16 |
| Muscle aches | "They insisted that he not add that." | July 23: "body aches"; July 24: "body aches have diminished considerably" |

## The 16 letters

![The doctor's 16 letters day by day, with the words on how the President was](CARD_2.png)

| Day | Words on how the President was |
|---|---|
| July 21 | "mild symptoms, mostly rhinorrhea (or 'runny nose') and fatigue" |
| July 22 | "temperature ... to 99.4°F ... ('runny nose') and fatigue" |
| July 23 | "sore throat, rhinorrhea, loose cough and body aches" |
| July 24 | "His predominant symptom now is sore throat." |
| July 25 | "only notes some residual nasal congestion and minimal hoarseness" |
| July 26 | "feels well enough to resume his physical exercise regimen" |
| July 27 | "steadily improving, and are almost completely resolved" |
| July 30 | "continues to feel quite well" |
| July 31 | "continues to feel well" |
| August 1 | "continues to feel well as he starts his week" |
| August 2 | "continues to feel well, though ... a bit of a return of a loose cough" |
| August 3 | "continues to feel well ... still experiencing an occasional cough" |
| August 4 | "feels very well today" |
| August 5 | "continues to feel very well" |
| August 6 | "continues to feel very well" |
| August 7 | "negative for a second consecutive day" |

The longer passages: `tables/1_sixteen_letters_day_by_day.tsv`. The letter after that of July 27 is of July 30; the President had tested negative, and the test was positive again on July 30.

## What the White House told reporters

On July 22, 2022, a reporter asked: "why are we not hearing from [the doctor] on this?" The press secretary pointed to his two letters: "That is hearing directly from him. We're not playing telephone here." The press secretary had read the 99.4 degrees aloud at the start of that briefing. The call in the diary was the next morning.

On July 21 the coordinator had given reporters a word of the President's: "His words, he's feeling 'fine.'" On July 22 the coordinator said that the President "was feeling tired, and he just didn't feel as great yesterday". The diary doesn't say on which day Biden used the word "malaise".

## What speaks against a big reading

- **It's one side, at second hand.** The diary has what the doctor told Fauci. The coordinator's side isn't in it.
- **Two of the three things came out.** The public read about the 99.4 degrees and the aches.
- **The letters of July 21 and 22 say "fatigue".** "Malaise" is a general feeling of being unwell. A reader of the letters knew that the President was tired and had a cough and a runny nose.
- **The diary doesn't say that the word was struck out of a letter,** or that the doctor had wanted to write it in one. It says that the coordinator didn't like its use.
- **The illness was mild.** The letters say so, and so does the diary.
- **Fauci had a quarrel of his own.** On July 21 and 22 he complains in the diary that the coordinator was given the big television shows. In the same diary he calls it "a good White House" whose concern "about message control is ill advised".

## The doctor in 2025

On July 9, 2025, a House committee asked the doctor under oath: "were you ever told to lie about the President's health?" He declined to answer, on his lawyer's advice, and named the privacy between doctor and patient and his right under the Fifth Amendment (report of the committee's Republican majority, printed pp. 3 and 4). Declining isn't an admission, and it proves nothing about July 2022.

More in `LIMITS.md`.

## Sources

- Office of Senator Rand Paul, "Tony's Diary Package", July 24, 2026: https://www.paul.senate.gov/2026-07-24_tonys-diary-package/
- The doctor's 16 letters and the briefings of July 21, 22 and 25, 2022, on the archived White House website: addresses in `sources.tsv`
- JSTOR Daily, "Jimmy Carter and the Meaning of Malaise", February 10, 2021: https://daily.jstor.org/jimmy-carter-and-the-meaning-of-malaise
- PBS, American Experience, transcript of Carter's speech of July 15, 1979: https://www.pbs.org/wgbh/americanexperience/features/carter-crisis/
- House Committee on Oversight and Government Reform, majority staff, report of October 28, 2025: address in `sources.tsv`

## How to check

- Open page 985 of the diary, and the 16 letters, one page each, at the addresses in `tables/1_sixteen_letters_day_by_day.tsv`.
- `python3 build/count.py --check` makes the tables again and stops on a change.
- `python3 build/cut.py DIARY.pdf` cuts the words of the card out of the diary again (poppler and Pillow). `python3 build/draw.py` draws both cards (Pillow).
