# The New York Times was sure of itself, and wrong: eight cases, 1898 to 2021

The gravest cases (Hitler, Stalin, July 2, 1942, the atomic bomb, Castro and Cambodia) have a page of their own: [The New York Times put 700,000 murdered Jews on page 6](../new_york_times_700000_murdered_jews_on_page_6_july_2_1942).

**From canals built by Martians (1911) to "virtually no danger" from the fallout of atomic bombs (1957): eight things that the New York Times printed, and who settled that they were wrong.**

![Eight cases with the year, what the New York Times printed and what was true](CARD.png)

| Year | What the Times printed | What was true | Who settled it |
|---|---|---|---|
| 1898 | The number 15,000 on an issue that followed number 14,499 | It was 14,500. The number stayed 500 too high for almost 102 years | The Times itself, on January 1, 2000: from 51,753 back to 51,254 |
| 1911 | "Martians Build Two Immense Canals in Two Years", each a thousand miles long | There were no canals and no Martians | Astronomers, as a talk at the Library of Congress tells it |
| 1924 | "Hitler Tamed by Prison". "It is believed he will retire to private life and return to Austria" | Chancellor in January 1933. By the law of July 14, 1933, the Nazi party was the only legal one | History; U.S. Holocaust Memorial Museum |
| 1945 | "Tests on New Mexico Range Confirm That Blast, and Not Radiation, Took Toll" | Radiation sickness: 15 to 20 percent of the deaths | U.S. Strategic Bombing Survey, June 30, 1946 |
| 1957 | "There is virtually no danger from radioactive fall-out", in an article for tourists | 31,175 claims approved by August 24, 2026 for people downwind of the tests who got cancer | Congress, by the law of 1990, widened in 2025 |
| 1964 | 38 citizens watched a murder in Queens for more than half an hour | "no evidence for the presence of 38 witnesses" | American Psychologist, 2007; the Times itself in 2016 |
| 1992 | A dictionary of grunge slang | A woman at a record company made it up on the phone | The woman herself |
| 2021 | Nearly 900,000 American children hospitalized with Covid since the pandemic began | More than 63,000, from August 2020 to October 2021 | The Times's own correction |

## What it means
The eight are of one kind: a number, a headline or a forecast that was printed without doubt and didn't hold. Three are harmless. Five are about a murder, sick children, a dictator and the atomic bomb.

## The summer of 1957
![The Times's sentence on fallout, the strength of the bombs, 15 kilotons at Hiroshima and 74 in Nevada on July 5, 1957, and the 31,175 approved claims](CARD_2.png)

In the same summer as the article, on July 5, 1957, the test called Hood was the strongest ever set off in the open air at the Nevada site: 74 kilotons. The bomb dropped on Hiroshima had 15.

| People downwind, August 24, 2026 | Claims |
|---|---|
| Approved | 31,175 |
| Denied | 5,329 |
| Pending | 21,891 |
| In all | 58,395 |

The sentence was written for visitors who came to look. The claims are from people who lived or worked downwind, or their families.

## What the other side says
- The story about Mars passed on what a famous astronomer, Percival Lowell, had announced. Other papers believed him, too.
- The story about Hitler gave the view of the authorities in Bavaria. In 1922 the Times had written that prominent Jewish citizens were said to have sought safety from him in the highlands.
- The headline of 1945 stood over an article that passed on the words of a general. Most of the dead did die of burns, blast and falling debris.
- On September 5, 1945, another reporter of the Times had described people at Hiroshima dying with the signs of radiation sickness.
- The Times corrected the issue number, the 38 witnesses and the number of children itself. An editor of the Times said of the slang that the paper had known it wasn't serious, as the woman tells it.

## What speaks against a big reading
Eight picked cases are no measure of how often the New York Times is wrong, and they are no comparison with other newspapers. More in `LIMITS.md`.

## Sources
The words of the Times stand here as other papers quote them, except for 1911, which is in the public domain. Every address, day and checksum: `sources.tsv`. Every passage: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` takes the numbers out of the passages again and stops on any changed digit. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open an address in `sources.tsv` and search the page for the words in `sources/passages.tsv`.
