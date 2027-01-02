# Facebook tied 2,000 apps to misuse of people's data and told people about two

**In March 2018 Facebook promised: "We will tell people affected by apps that have misused their data." A judge in New Mexico found on October 21, 2026 that Facebook's own investigation had identified "at least 2,000 unique apps associated with data misuse that should have triggered a user notification", and that Facebook "only notified users of two apps". Meta, as the company is now called, has said it will appeal.**

![2,000 equal marks, one for each app tied to misuse; two are red, the apps whose users were told](CARD.png)

| What | Number | Where in the judgment |
|---|---|---|
| Apps tied to data misuse, at least | 2,000 | finding 33, page 9 |
| Apps whose users were told | 2 | finding 32, page 8 |

## What the 2,000 are

| Group in finding 33 | Apps |
|---|---|
| took the data of users' friends in bulk during the phase-out of that access | 234 |
| still had access to friends' data after the cutoff of May 2015 | 671 |
| collected data without a valid privacy policy | 358 |
| investigators "appeared to suspect" them of data misuse "but did not act upon" it | 1,549 |
| the four groups added up | 2,812 |
| different ("unique") apps in all | at least 2,000 |

The four groups add up to more than 2,000. The judgment doesn't explain the difference. It says "at least" and "unique", so one app may stand in more than one group.

## What happened, in order

| When | What | Source |
|---|---|---|
| March 2018 | The abuse of Facebook users' data in the Cambridge Analytica affair becomes public. | findings 26, conclusion 15 |
| March 21, 2018 | Facebook: "We will tell people affected by apps that have misused their data." And: "if we remove an app for misusing data, we will tell everyone who used it." | Facebook, 2018 |
| March 2018 to March 2021 | The App Developer Investigation, ADI for short, runs. | finding 27 |
| during the investigation | Facebook narrows its internal meaning of misuse "so that Facebook would not have to notify as many people due to the operational burden of doing so". Only a proven "sale" or "sharing" of data counts. The decision "was never communicated to users". | finding 32, conclusion 15 |
| September 2019 | Facebook's own internal legal assessment: the company is "not in a position to say that it had fulfilled its public commitment concerning the ADI". | finding 36 |
| September 20, 2019 | Facebook's public update: tens of thousands of apps suspended, "by no means finished". | Facebook, 2019 |
| March 2021 | Facebook shuts the ADI down "without publicly announcing to consumers that the investigation had ended". | finding 36 |

![A Facebook representative testified: "as far as the public is concerned, nobody else remembers the ADI." Below it the same words in the judgment, finding 36](CARD_2.png)

## What it means
Facebook had promised to tell people when an app had misused their data. By the judge's findings, at least 2,000 apps should have led to such a message, and the company narrowed the meaning of the word instead. An app could break Facebook's own rules on data, and the people whose data it had would not hear of it.

## What the other side says
- **Meta has said it will appeal.** The findings can still change. It argued that the state had failed to prove misleading statements about privacy.
- **Facebook did act on apps.** In September 2019 it said that the investigation had addressed millions of apps and suspended tens of thousands, tied to about 400 developers.
- **A suspension is no proof of misuse.** Facebook said it was "not necessarily an indication that these apps were posing a threat to people": many were still being tested, and many developers had simply not answered.
- **Facebook said that it had confirmed no more.** "We have not confirmed other instances of misuse to date other than those we have already notified the public about, but our investigation is not yet complete." By the judge's findings, what counted as misuse had been narrowed; the judgment doesn't give the day of that decision.

## What speaks against a big reading
- **Most of the apps in the list were only suspected.** 1,549 of them are apps that investigators "appeared to suspect". So it is "tied to misuse", not "misused".
- **Two apps are not two people.** The judgment doesn't name the two and doesn't say how many people were told. In August 2018 Facebook said that it would notify the roughly 4 million users of one app, myPersonality.
- **It is one trial court.** More in `LIMITS.md`.

## Sources
1. First Judicial District Court, Santa Fe County, New Mexico, Findings of Fact, Conclusions of Law and Judgment, State of New Mexico v. Meta Platforms, No. D-101-CV-2021-00132, October 21, 2026: https://nmcourts.gov/wp-content/uploads/2026/10/Findings-and-Conclusions-21-Oct-26-D101CV202100132.pdf
2. Facebook, "Cracking Down on Platform Abuse", March 21, 2018: https://about.fb.com/news/2018/03/cracking-down-on-platform-abuse/
3. Facebook, "An Update on Our App Investigation", August 22, 2018: https://about.fb.com/news/2018/08/update-on-app-investigation/
4. Facebook, "An Update on Our App Developer Investigation", September 20, 2019: https://about.fb.com/news/2019/09/an-update-on-our-app-developer-investigation/
5. Fortune and The Associated Press, October 21, 2026, on the plan to appeal and the company's arguments: https://fortune.com/2026/10/21/new-mexico-took-on-meta-alone-and-won-a-25-billion-judgment-over-facebooks-privacy-violations/

## How to check
- By hand: open the judgment and read findings 32 and 33 (pages 8 and 9) and 36 (page 10). It is a scan, so a word search doesn't work. The passages stand as pictures in `sources/`.
- `python3 build/count.py --check` takes the numbers out of `sources/passages.tsv` again and stops on one changed digit.
- `python3 build/draw.py` draws the cards (needs Pillow) and counts the marks in the finished picture.
