# The Supreme Court ruled that 2 hours and 45 minutes of near silence didn't use the right to remain silent

**In 2010 the Supreme Court ruled 5 to 4 that a murder suspect who said almost nothing to the police for about 2 hours and 45 minutes had not used his right to remain silent. To use it, he had to say so clearly. Six other rulings from 1973 to 2013 show what else a person has to say, or isn't told, and where no words help.**

![Card: To use your right to silence, you have to speak. Beside it the words of the ruling: he did not invoke his right to remain silent](CARD.png)

## The seven rulings

| Ruling | Year | Vote on the result | What it decided | The exception |
|---|---|---|---|---|
| Schneckloth v. Bustamonte | 1973 | 6 to 3 | Prosecutors needn't prove that a person who agreed to a search knew that he could refuse | The consent must be voluntary, and the person was not in custody |
| Davis v. United States | 1994 | 9 to 0 | "Maybe I should talk to a lawyer" was not a request for a lawyer. Five justices: officers needn't ask what was meant | A clear request stops the questions. The sailor had first agreed to talk |
| Atwater v. City of Lago Vista | 2001 | 5 to 4 | The Constitution allows an arrest for a very minor crime committed in front of an officer, such as a seat belt violation with a fine of at most $50 | State law may be stricter |
| United States v. Drayton | 2002 | 6 to 3 | Police needn't always tell people that they can refuse a search | All the circumstances count when a judge decides if the consent was voluntary |
| Maryland v. Shatzer | 2010 | 9 to 0 | Police may ask a suspect who wanted a lawyer again after 14 days out of their custody. Seven justices signed the 14 days | They need a new warning and a new waiver, and the suspect may refuse again |
| Berghuis v. Thompkins | 2010 | 5 to 4 | Staying mostly silent doesn't use the right to remain silent | Police may not coerce an answer, and a clear sentence ends the questioning |
| Salinas v. Texas | 2013 | 5 to 4 | Prosecutors could use the silence of a man who wasn't in custody and had got no warning | After a warning, prosecutors may not point to silence |

The votes are counted justice by justice in `tables/1_votes.tsv`. The exact words with their pages are in `tables/2_exact_words.tsv`.

## What it means in plain words

- **Silence in custody.** A suspect who has heard his rights and simply says nothing can be questioned further. The questioning has to stop when he clearly says that he wants to remain silent or wants a lawyer.
- **Silence outside custody.** In Salinas three justices said that the man should have claimed the right in words. Two said that the claim would fail even if he had.
- **Searches.** In Schneckloth an officer stopped a car at about 2:40 in the morning and a passenger agreed to a search. The Court did not require proof that the passenger knew that he could say no.
- **The seat belt.** A mother in Texas was handcuffed, photographed and placed alone in a cell for about one hour. The Court wrote that her claim "to live free of pointless indignity and confinement clearly outweighs anything the City can raise against it specific to her case", and ruled against her, because it wanted one clear rule for all arrests.

![Card 2: Say it clearly, and the questioning must stop, with the Court's sentence of 2010 and the dissent's sentence of 2013](CARD_2.png)

## What the other side says

- The suspect of 2010 had been read his rights and had read one of them aloud. The Court wrote that either of two "simple, unambiguous statements" would have ended the questioning.
- A clear rule tells officers when to stop, so they don't have to guess.
- In Davis the investigators did stop and ask, and the sailor said that he didn't want a lawyer.
- The men in Berghuis, Davis and Salinas were convicted of murder.
- On small arrests the Court wrote that the country was not facing "anything like an epidemic of unnecessary minor-offense arrests".

## What speaks against a big reading

These are seven rulings chosen because they answer one question: what does a person have to say? They are not all rulings on police questioning, and others protect suspects more. Many States give more protection than the Constitution does. More in `LIMITS.md`.

## How to check

`python3 build/count.py --check` counts the votes again and tests the numbers. Save the seven rulings under the names in `sources.tsv` and run `python3 build/count.py --check --papers FOLDER`: it looks up every quotation on its page. `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. Schneckloth v. Bustamonte, 412 U.S. 218, 1973-05-29: https://tile.loc.gov/storage-services/service/ll/usrep/usrep412/usrep412218/usrep412218.pdf
2. Davis v. United States, 512 U.S. 452, 1994-06-24: https://tile.loc.gov/storage-services/service/ll/usrep/usrep512/usrep512452/usrep512452.pdf
3. Atwater v. City of Lago Vista, 532 U.S. 318, 2001-04-24: https://tile.loc.gov/storage-services/service/ll/usrep/usrep532/usrep532318/usrep532318.pdf
4. United States v. Drayton, 536 U.S. 194, 2002-06-17: https://tile.loc.gov/storage-services/service/ll/usrep/usrep536/usrep536194/usrep536194.pdf
5. Maryland v. Shatzer, 559 U.S. 98, 2010-02-24: https://tile.loc.gov/storage-services/service/ll/usrep/usrep559/usrep559098/usrep559098.pdf
6. Berghuis v. Thompkins, 560 U.S. 370, 2010-06-01: https://tile.loc.gov/storage-services/service/ll/usrep/usrep560/usrep560370/usrep560370.pdf
7. Salinas v. Texas, 570 U.S. 178, 2013-06-17: https://tile.loc.gov/storage-services/service/ll/usrep/usrep570/usrep570178/usrep570178.pdf
