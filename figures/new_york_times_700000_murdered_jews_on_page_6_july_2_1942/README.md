# The New York Times put 700,000 murdered Jews on page 6

**On July 2, 1942, The New York Times printed a story about the murder of 700,000 Jews in Poland on page 6. Page 1 of that day had the governor of New York, who was giving his tennis shoes to the scrap rubber drive. Of 1,186 Times stories about the Holocaust from 1939 to 1945, six were on page 1 and clearly named Jews as the main victims, by the count of Professor Laurel Leff. In five other cases, from 1922 to 1975, the Times printed a calm word about a danger and the opposite came: on Hitler, Stalin, the atomic bomb, Castro and the Khmer Rouge.**

![The passage from page 6 and the story on page 1 of July 2, 1942; below, the headline "Hitler Tamed by Prison" of 1924, a sentence on a Moscow trial of 1937 and a headline on Cambodia of 1975, each beside the number of the dead](CARD.png)

## The six cases

| Case | What the Times printed | Kind | What came | Who counted |
|---|---|---|---|---|
| Hitler, November 21, 1922 | His anti-Semitism "was not so genuine or violent as it sounded" | News, what its sources said | Six million Jews murdered | U.S. Holocaust Memorial Museum |
| Hitler, November 10, 1923 | The failed putsch "definitely eliminates Hitler" | News, page 1, the reporter's own words | Chancellor in January 1933 | |
| Hitler, December 21, 1924 | "Hitler Tamed by Prison" | News, headline | | |
| Hitler, January 31, 1933 | His cabinet leaves him "no scope for gratification of any dictatorial ambition" | News | | |
| Stalin, January 25, 1937 | "how could I believe him guilty until I heard him say so? Stalin himself had confidence in Radek until the evidence and Radek's own confession made doubt impossible" | News, the reporter's own words | 681,692 people shot in 1937 and 1938 | Getty, Rittersporn and Zemskov, 1993 |
| The murder of the Jews, July 2, 1942 | 700,000 dead, on page 6 | News, true, and placed inside | Six million | U.S. Holocaust Memorial Museum |
| Atomic bombs, September 12, 1945 | "Blast, and Not Radiation, Took Toll" | News, page 1, headline | 15 to 20 percent of the deaths from radiation | U.S. Strategic Bombing Survey, 1946 |
| Castro, July 1959 | "This is not a Communist revolution in any sense of the word" | News, page 1, the reporter's own words | Castro called himself a Marxist-Leninist in December 1961; "thousands of opponents" imprisoned or executed | Congressional Research Service |
| | | | 1,570,798 green cards to people from Cuba, 1960 to 2022 | U.S. Department of Homeland Security |
| Cambodia, April 13, 1975 | "Indochina Without Americans: For Most, A Better Life" | News, headline | About 1.7 million dead, 21 percent of the population, 1975 to 1979 | Yale University |

Every quotation with its day and address: `tables/1_what_it_printed_and_what_came.tsv`. Every number: `tables/2_numbers.tsv`.

![Four dates from 1922 to 1933 with the Times's words on Hitler, and July 2, 1942](CARD_2.png)

## What it means in plain words

In five cases the Times told its readers, in its own voice or in the voice of its sources, that a danger was smaller than it was. In the sixth, the biggest, its facts were right and its judgment of their weight was not. Max Frankel, a former executive editor, wrote in the Times on November 14, 2001, that it was "the century's bitterest journalistic failure".

## What the Times put right, and where it told the truth

- **The murder of the Jews.** It printed 1,186 stories. It hid nothing; the fault is the place. Frankel's article of 2001 stands in the Times itself.
- **Hitler.** The article of 1922 also says: "The keynote of his propaganda in speaking and writing is violent anti-Semitism". On January 31, 1933, an article warned of "a perilous political adventure", as [a student paper by David Rabie](https://marcuse.faculty.history.ucsb.edu/classes/133p/papers/096RabieUSMediaHitler1933JanFeb.htm) at the University of California, Santa Barbara, quotes it.
- **Hiroshima.** The Times had reported radiation sickness a week before, on September 5, 1945. The story of September 12 was by another reporter, who had taken a job with the War Department in the spring of 1945, writing press releases on the bomb. The Times told its readers of that job on August 7, 1945.
- **Cuba.** The Times's other reporter in Havana described "a Communist pattern" on April 23, 1959, and the Times printed it.
- **Cambodia.** The reporter stayed when the city fell, against his paper's orders, and won a Pulitzer Prize for his reporting. He later wrote in the Times that he had been wrong.

## What speaks against a big reading

- **Six cases are chosen, not counted.** They say nothing about how often the Times was right, or how it compares with other papers.
- **Others were wrong, too.** Other American papers wrote Hitler off after 1923, and other correspondents believed the Moscow confessions.
- **Nobody in 1923 could know 1933.** A forecast that fails is not a lie.
- **The Times caused none of these deaths**, and nothing here says that a better place in the paper would have saved a life.

More in `LIMITS.md`.

## How to check

- `python3 build/count.py --check` makes both tables again and stops on one changed digit or word. With `KEY=FILE` it also looks up the quotations in a page that you saved yourself; the keys stand in `sources.tsv`.
- `python3 build/draw.py` draws both cards (needs Pillow).
- `sources/hitler_tamed_by_prison_1924.png` and `sources/new_popular_idol_1922.png` are cut from scans of the Times of 1924 and 1922, which are free of copyright in the United States. The first is enlarged twelve times from a small scan.

## Sources

`sources.tsv` has all 23 with address and day.
