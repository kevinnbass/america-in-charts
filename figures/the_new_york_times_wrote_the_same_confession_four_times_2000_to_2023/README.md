# The New York Times wrote the same confession four times: 2000, 2004, 2020, 2023

**In four notes of its own over 23 years, The New York Times wrote that it "could have pushed harder", had been "taken in", "should have pressed harder to verify" and had "relied too heavily" on a claim. The claims came from the FBI's case at Los Alamos, a defector from Iraq, a man from Canada and Hamas.**

![Time line from 2000 to 2023 with four sentences out of the newspaper's notes and whom it had believed each time](CARD.png)

| Note | Case | Whom it had believed | Words of the note |
|---|---|---|---|
| September 26, 2000 | Wen Ho Lee, scientist at Los Alamos | The FBI's case | "we could have pushed harder to uncover weaknesses in the F.B.I. case against Dr. Lee." |
| May 26, 2004 | The story of December 20, 2001 on secret weapons sites in Iraq | A defector from Iraq | "it looks as if we, along with the administration, were taken in. And until now we have not reported that to our readers." |
| December 18, 2020 | The podcast "Caliphate" of 2018 | A man from Canada | "The Times should have pressed harder to verify" his claims. Its journalists "were too credulous" |
| October 23, 2023 | The explosion at a hospital in Gaza City | Hamas | The early coverage "relied too heavily on claims by Hamas" and "left readers with an incorrect impression about what was known and how credible the account was" |

## How long it took

![Bars with the days from each story to the note: 570, 888, 953 and 6](CARD_2.png)

| Case | Printed | Note | Days |
|---|---|---|---|
| Los Alamos | March 6, 1999 | September 26, 2000 | 570 |
| Defector from Iraq | December 20, 2001 | May 26, 2004 | 888 |
| "Caliphate" | May 10, 2018 | December 18, 2020 | 953 |
| Hospital in Gaza | October 17, 2023 | October 23, 2023 | 6 |

## What happened in each case

- **Los Alamos.** On March 6, 1999, the Times wrote about the investigation and a Chinese American scientist without his name. On March 9 it named Dr. Lee. The government charged him with 59 counts of mishandling computer files and dropped 58. He pleaded guilty to one. On September 13, 2000, the judge said that he had been "led astray" by the government "through its Department of Justice, by its Federal Bureau of Investigation" and by the United States Attorney. He apologized for "the unfair manner you were held in custody".
- **Iraq.** On September 12, 2002, the day of President Bush's speech to the United Nations, the White House put out a report on Iraq. Its part on weapons opens with the defector, who "said he had visited twenty secret facilities for chemical, biological and nuclear weapons". Footnote 1 names the Times article of December 20, 2001.
- **"Caliphate".** The man told of killing for the Islamic State. On May 11, 2018, members of Canada's Parliament asked the government about him. The podcast won a Peabody Award. In September 2020 the police charged him with a hoax. In December 2020 the Times returned the award.
- **Gaza.** On October 17, 2023, the alert said "Israeli Strike Kills Hundreds in Hospital, Palestinians say". The Times changed the headline within two hours. Six days later it wrote its note.

## What it means

The people it believed are very different. The fault that the newspaper names is close to the same: it took a claim and pushed too little.

## What the other side says

- The Times wrote and printed all four notes itself.
- In 2000 it also wrote "we remain proud" of its work on the story, and it rejected the charge of a witch hunt.
- In 2023 it had named Palestinian officials as the source of the claim from the start.
- The podcast had told its listeners of doubts about the man's account, above all in its sixth episode, as NPR wrote.
- The Peabody Awards praised "the professional manner in which the Times has handled this matter".

## What speaks against a big reading

These are four chosen notes. They don't show how often the Times is wrong, and they say nothing about other newspapers. Other news organizations also passed on the claims about the hospital. More in `LIMITS.md`.

## Sources

All addresses, days and checksums: `sources.tsv`. The passages used: `sources/passages.tsv`.

## How to check

`python3 build/count.py --check` counts the days again and stops on any changed digit. `python3 build/draw.py` draws both cards (needs Pillow). By hand: open an address in `sources.tsv` and search for the words in `sources/passages.tsv`. The Senate report and its pages are scanned images, so read pages 40, 41, 50 and 51 by eye.
