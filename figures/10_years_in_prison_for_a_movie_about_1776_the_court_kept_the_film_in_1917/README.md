# Ten years in prison for a movie about 1776

**In 1917 the United States government seized "The Spirit of '76", a movie about the American Revolution, because it showed British soldiers killing women and children while Britain was America's ally. The judge who kept it wrote: "History is history, and fact is fact. There is no doubt about that." The man who made it, Robert Goldstein, was sentenced to ten years in prison. The sentence was later cut to three.**

![The judge's sentence on history and the emergency, word for word, and under it "10 years in prison, later cut to three"](CARD.png)

## What happened

| When | What | Where it stands |
|---|---|---|
| Before the war with Germany | Goldstein works for a year and a half on a movie about the Revolution | Chafee, pp. 60-61 |
| 1917 | Officials see it in a private showing, without the killing scenes. "In consequence no open objection" is raised | 252 F. at 947 |
| The same day | He puts the scenes back and shows them to the public in the evening, he says "to excite the audience" | 252 F. at 947 |
| 1917 | The government seizes the movie | Chafee, pp. 60-61 |
| November 30, 1917 | Judge Bledsoe in Southern California refuses to give it back | 252 F. 946 |
| Afterward | Goldstein is convicted of attempting to cause insubordination in the armed forces and sentenced to ten years | Chafee, pp. 60-61 |
| May 26, 1919 | The appeals court upholds the conviction | 258 F. 908 |
| By 1920 | The sentence is cut to three years | Chafee, pp. 60-61 |

## The numbers

| Number | What | Where |
|---:|---|---|
| 10 | years in prison, the sentence | Chafee, pp. 60-61 |
| 3 | years, what it was later cut to | Chafee, pp. 60-61 |
| 5,000 | dollars, the fine in Chafee's list of cases | Chafee, Appendix II |
| over 100,000 | dollars, the loss when the business went bankrupt | Chafee, pp. 60-61 |
| 877 | people reported convicted under the Espionage Acts of 1917 and 1918, with 285 cases still pending on June 30, 1919 | Chafee, Appendix II |
| 1,956 | cases begun in the two years to mid-1919 (988 and 968) | Chafee, Appendix II |

## What was in the movie

Paul Revere's ride and the signing of the Declaration of Independence were in it. So was the Wyoming Valley massacre. The judge describes it: "A British soldier is pictured impaling on a bayonet a baby lying in its cradle and then whirling it around his head so impaled." He goes on with "the shooting of harmless women" and the dragging off of "young American girls".

## What the officials' own papers say

- **The judge on the facts:** America had fought Britain, and "whatever occurred there is written upon the page of history and will have to stand".
- **The judge on the emergency:** America faced "the greatest emergency we have ever been confronted with at any time in our history".
- **The judge on the other scenes:** he was "in no mood" to give back even the parts that had "not met with special objection". He called scenes like Paul Revere's ride "harmless, in one sense, highly inspiring, in another sense".
- **The charge:** the second count said that Goldstein used the movie "in the aid of the German Government".
- **The appeals court on truth:** "The question of the truth or falseness of the thing done" is "not the essence of the inquiry". In time of peace, it wrote, such a picture "might arouse but ordinary interest".

![Two passages from the appeals court's ruling of 1919, on truth and on time of peace](CARD_2.png)

## What it means

The emergency was a war with Germany. The law made for it was used against a movie about a war with Britain that had ended more than a century before. The judge didn't dispute that war. He wrote that this was "no time" to show it.

## What the other side says

- **He had hidden the scenes from the officials.** The judge wrote that Goldstein knew that they "had been severely criticized and were inhibited", and that he put them in right after the preview. Chafee answers that the officials had no right to censor the movie in advance.
- **The question of money.** The conviction was also defended on the ground that he had tried to get money for the movie "by appeal to the anti-British sentiments of German-Americans". Chafee answers that this was before America entered the war, and that it "should have no bearing whatever even if true".
- **America was drafting an army to fight beside the British.** The appeals court thought it "reasonable to say" that such a movie would raise hatred of the ally and encourage disloyalty.
- **The judge didn't destroy the movie.** It was to be held until "under changed conditions, it may properly be presented".

## What speaks against a big reading

- **He wasn't sentenced for Paul Revere.** The case was about the killing scenes and what they were meant to do.
- **A jury's verdict stood behind the sentence.** The appeals court didn't have the evidence before it and accepted the verdict.
- **The scenes may not be true history.** The judge writes that they were "purporting to illustrate" the massacre, and neither ruling says that they were accurate.
- **The sentence was cut by seven years.**

More in `LIMITS.md`.

## Sources

1. United States v. Motion Picture Film "The Spirit of '76", 252 F. 946, U.S. District Court, Southern District of California, November 30, 1917: https://www.courtlistener.com/opinion/8824236/united-states-v-motion-picture-film-the-spirit-of-76/
2. Goldstein v. United States, 258 F. 908, U.S. Court of Appeals for the Ninth Circuit, May 26, 1919: https://www.courtlistener.com/opinion/8827548/goldstein-v-united-states/
3. Zechariah Chafee, Jr., Freedom of Speech, 1920: https://www.gutenberg.org/cache/epub/77769/pg77769.txt

## How to check

- `sources/passages.tsv` has every passage quoted here, with its place. In the book, search for "Robert Goldstein" and for "877".
- `python3 build/count.py --check` tests the tables, numbers and main quotations and fails on one changed digit.
- `python3 build/count.py --check ruling_1917=FILE ruling_1919=FILE chafee_1920=FILE` also compares the passages with texts that you saved yourself.
- `python3 build/draw.py` draws both cards (needs Pillow).
