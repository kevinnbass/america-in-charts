# Washington bought Soviet code documents in 1944 and gave them back to Moscow

**In late 1944 officers of the Office of Strategic Services (OSS), America's wartime spy service, bought Soviet code documents from Finnish codebreakers. Secretary of State Edward Stettinius insisted that they go back to the Russians, and a White House order sent them to the Soviet Embassy. The story stands on page xviii of the history that the National Security Agency (NSA) and the Central Intelligence Agency (CIA) published in 1996. The CIA and NSA archives "have no surviving copies".**

![The sentence of the official history with the words "insisted that the papers be given back to the Russians" and "White House order to return them to the Soviet Embassy" marked in yellow, and below it a large 0: surviving copies in the archives of the CIA and the NSA](CARD.png)

## The days

| Day | What | Page |
|---|---|---|
| May 7, 1943 | FBI Director J. Edgar Hoover writes to Harry Hopkins at the White House that a Third Secretary of the Soviet Embassy paid Steve Nelson, an official of the American Communist Party, "reportedly" for placing party members and Soviet-run agents in secret war industries. He writes that Earl Browder, the party's General Secretary, knew and approved | document 9, page 49 |
| December 27, 1943 | The OSS chief, William Donovan, meets "Lt. General Fitin", "Head of the Soviet External Intelligence Service", in Moscow. 366 days before the memo | OSS-NKVD Liaison |
| Late 1944 | OSS officers buy "unidentified Soviet cryptographic documents from emigre Finnish cryptanalysts" | xviii |
| December 16, 1944 | The KGB in New York cables "Viktor" that a source "expressed his readiness to help in throwing light on the work being carried on at Camp-2". The codebreakers' notes: Viktor is Lt. Gen. P. M. Fitin, Camp-2 is "Probably LOS ALAMOS". 11 days before the memo | translation 78, page 393 |
| December 27, 1944 | Stettinius writes to President Roosevelt. Donovan "should send through General Deane in Moscow to General Fetin" a message that "one of our agencies had run across certain material", and "we would immediately make it available to the Soviet Government if they so desired" | document 12, page 59 |
| January 1945 | The documents go back | xviii, note 33 |

![The cable of December 16, 1944 to "Viktor" with the note that he is Lt. Gen. P. M. Fitin, and 11 days later the memo with "General Fetin" and "immediately make it available to the Soviet Government" marked in yellow](CARD_2.png)

## What it means

- **The offer was meant for the man who ran the spies.** The NSA's "The Venona Story" says on page 24 that Fitin ran the First Chief Directorate, the KGB's foreign intelligence, and that most of the decoded cables from abroad are addressed to him. The memo spells him "Fetin".
- **Moscow was to hear "run across".** The history says "bought" and "purchased".
- **The atomic bomb.** The same history says on page xix that at Los Alamos alone "at least four agents" reported to the Soviets. The cable's source is David Greenglass, by the codebreakers' note. The history says that he confessed to the FBI on June 15, 1950.
- **Browder.** "The Venona Story" calls him, on page 41, "KGB agent and American Communist Party leader Earl Browder".

## Were copies kept?

Note 33 of the history: "Donovan might have copied the papers before returning them the following January but there is no record of Arlington Hall receiving them, and CIA and NSA archives have no surviving copies." Arlington Hall was the Army's codebreaking center. Some historians hold that the OSS did keep a copy.

## What the other side says

- In December 1944 the Soviet Union was an ally in the war against Hitler. The history says that Roosevelt "wanted to strengthen a distrustful Stalin in his fight against Hitler".
- Donovan and Fitin were already trading information on the war, and the OSS and the Soviets had an interest in that going on.

## What speaks against a big reading

- **The documents may have had nothing to do with the spy cables.** The history calls them "unidentified", and its note says "Soviet code and cipher material (or Finnish information on them)". It doesn't say that they would have helped to read one cable.
- **American codebreakers got in without a codebook.** By "The Venona Story", page 16, no Soviet codebook helped them in the main breakthroughs, through 1952. They began to read the KGB's cables of 1944 in late 1946.
- **In December 1944 Washington couldn't read those cables.** "The Venona Story", page 15: the messages "were never exploited in real time".
- More in `LIMITS.md`.

## Sources

1. NSA and CIA, Robert Louis Benson and Michael Warner (editors), "Venona: Soviet Espionage and the American Response, 1939-1957", 1996, introduction: https://www.cia.gov/resources/csi/static/Venona-Front-Matter-Introduction-chronology-abbreviations.pdf
2. The same, Part I, documents 9 and 12: https://www.cia.gov/resources/csi/static/Venona-Part-I-Documents-Illustrating-US-Response-to-Soviet-Espionage.pdf
3. The same, Part II, translation 78: https://www.cia.gov/resources/csi/static/Venona-Part-II-Selected-Messages-1939-1957.pdf
4. Robert L. Benson, NSA, "The Venona Story": https://www.govinfo.gov/content/pkg/GOVPUB-D-PURL-gpo73236/pdf/GOVPUB-D-PURL-gpo73236.pdf
5. CIA, "Memoranda for the President: OSS-NKVD Liaison": https://www.cia.gov/resources/csi/static/Memoranda-OSS-NVKD-Liaison.pdf

Every passage word for word with its page: `sources/passages.tsv`. Every address, day and checksum: `sources.tsv`.

## How to check

`python3 build/count.py --check` makes the tables again, counts the days and stops on a change. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: page xviii of the introduction and page 59 of Part I.
