# Washington put encryption on its weapons list in 1993. In 2024 it told senior officials to use it

**On July 22, 1993, the State Department printed its list of weapons that need a license to leave the country. Missiles are on page 39287, tanks on page 39288 and encryption software on page 39290. Breaking the rule on purpose could mean up to 10 years in prison. In January 2000 the government gave up most of the control. On December 18, 2024, the government's cybersecurity agency told senior officials: "Use only end-to-end encrypted communications."**

![The State Department's list of July 22, 1993: the headings for missiles and for tanks, and the passage on encryption software, with its key words marked; under it, 10 years in prison](CARD.png)

Encryption is math that turns a message into something only the holder of the right key can read.

## What happened, in order

| Day | What | The paper's words |
|---|---|---|
| January 24, 1991 | A Senate bill, S. 266, states a wish of Congress: makers and networks shall make sure that the government can "obtain the plain text contents" | "when appropriately authorized by law" |
| June 1991 | Philip Zimmermann gives away Pretty Good Privacy, a program for private email | "I did it because I wanted cryptography to be made available to the American public before it became illegal to use it." |
| June 30, 1992 | Daniel Bernstein, a graduate student at Berkeley, asks if he may publish his program abroad | "for discussion by the worldwide academic community" |
| August 20, 1992 | The State Department answers | "designated as a defense article" |
| March 26, 1993 | An official, on the phone, about putting such a thing in a public library | "it could be considered a violation of the Arms Export Control Act" |
| April 16, 1993 | The White House announces the Clipper chip, a lock for phones | "the two keys will be deposited separately in two 'key-escrow' data bases" |
| July 22, 1993 | The weapons list is printed anew, with encryption | "software with the capability of maintaining secrecy or confidentiality of information" |
| 1994 | The State Department lets a book with encryption code go, and not a disk with the same code | the disk "is designated as a defense article" |
| August 20, 1994 | Matt Blaze shows a way around the government's access on a test card of the Clipper family | "about 42 minutes" |
| January 11, 1996 | Prosecutors close the case against Zimmermann | "No further comment will be made" on the reasons |
| March 22, 1996 | A judge in Washington, D.C., rules for the government on the disk | |
| April 15, 1996 | A judge in California rules for Bernstein | "source code is speech" |
| November 15, 1996 | President Clinton moves most encryption from the weapons list to the Commerce Department. A license is still needed | |
| January 28, 1997 | A Berkeley student breaks a message locked with a 40-bit key, the encryption that companies were free to export | "three and a half hours" |
| July 9, 1997 | The FBI's director warns the Senate | "Uncrackable encryption will allow drug lords, spies, terrorists and even violent gangs to communicate about their crimes and their conspiracies with impunity." |
| January 14, 2000 | The Commerce Department opens exports to people and companies in nearly all countries | "any encryption commodity or software" |
| March 3, 2015 | Scans find the weak encryption of the 1990s on 36.7 percent of 14 million secure websites, those of the White House and the National Security Agency among them | "They include U.S. government sites" |
| December 18, 2024 | The cybersecurity agency advises senior officials | "Use only end-to-end encrypted communications." |
| January 15, 2025 | The Commerce Department prints a license rule for the numbers inside the most powerful AI models. Open models are left out | "for now" |
| May 13, 2025 | The department announces the end of that rule | |
| November 24, 2025 | The cybersecurity agency repeats its advice | "Only use end-to-end encrypted communications." |

## The numbers

| What | Number |
|---|---|
| Longest prison sentence for a willful breach, from 1985 | 10 years |
| The same since 2010 | 20 years |
| Lines of code in each of the two parts of Bernstein's program that lock and unlock | 15 |
| Lines of code on the T-shirt | 3 |
| Criminal investigation of Zimmermann | 3 years |
| Time to get around the government's access in Blaze's test | 42 minutes |
| Time to break 40-bit encryption, free for export, 1997 | 3.5 hours |
| Secure websites that still took the weak encryption, March 2015 | 36.7 percent of 14 million |

## The book and the disk

![The same encryption code: printed in a book it was not under the weapons rules, saved on a disk it was a defense article](CARD_2.png)

The programmer, Philip Karn, asked about the book on February 12, 1994, and about the disk on March 9. His appeals inside the State Department failed, and so did his suit in the first court.

## What it means
- **The list treated math like hardware.** A tank can be stopped at the border. Three lines of code fit on a T-shirt.
- **The weak version outlived the rule.** Browsers and websites of the 1990s were built to speak the weak encryption that could be exported. Fifteen years after the change of 2000 it was still there, and attackers could force it on people who had strong encryption.
- **Two governments, one of each party, kept encryption on the list**: the letter to Bernstein is of 1992, the printed list of 1993. Two more, again one of each party, have advised senior officials to use end-to-end encryption, in 2024 and 2025.

## What the other side says
- **The fear had a reason.** The State Department told the courts that encryption hides the messages of foreign armies, and that it can hide those of "terrorists, drug smugglers, or others intent on taking hostile action". The FBI's director said the same, and he also called strong encryption "essential" for law-abiding people.
- **The control was on exports.** Strong encryption was legal inside the United States. The Clipper chip was voluntary, and its keys were for wiretaps allowed by law.
- **Some early rules did good.** Federal law restricts lead in paint, and old houses are still a danger because their paint is older than the rule. The food law of 1906 came after reports on filthy meat plants. Those rules were about a harm that had been seen.
- **AI isn't encryption.** A lock protects its owner. A powerful AI model can do things on its own, and the rule of January 2025 names help with weapons as the danger.

## What speaks against a big reading
This is one technology and one country. It doesn't follow that the rules did nothing for the country: the papers don't show what American spies could read because of the rules, or what criminals did later with strong encryption. The rules didn't end in one step, and some paperwork for exports is left. More in `LIMITS.md`.

## Sources
Every address, day and checksum: `sources.tsv`. Every quotation: `sources/passages.tsv`. `sources/` also has the three pieces of the Federal Register shown on the card.

## How to check
`python3 build/count.py --check` makes the tables again from `sources/` and stops on any changed digit. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open the Federal Register of July 22, 1993, page 39290, left column, paragraph (b)(1).
