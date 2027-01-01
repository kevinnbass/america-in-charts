# In America you can be innocent and still get the bill

**In Minnesota a judge can rule that somebody is the innocent owner of a car that police seized in a drug case, and the car can still be held "until the innocent owner pays" for the towing and storage. Of 445 cash forfeitures under Minnesota law that were finished in 2025 and were to be shared out, 163 show no conviction on the record.**

![The passage of Minnesota's law, with the words "an innocent owner" and "until the innocent owner pays" marked in yellow](CARD.png)

## The rules, and what each one is

| Where | What it is | What it says | Who is spared |
|---|---|---|---|
| Minnesota, seized cars | law, 609.5314 and 169A.63 | The innocent owner pays for the towing, the seizure and part of the storage before the car must be released | Somebody whose car wasn't used, or whom the prosecutor lets have it back |
| Minnesota, cash | law, 609.5314 | The notice to somebody who was arrested warns: "you will automatically lose the above-described property" unless there is a lawsuit within 60 days | No filing fee. Once there is a lawsuit, 609.531 generally asks for a conviction |
| California, bail | a page of the insurance department | "Premiums are nonrefundable even if charges are dropped." The usual price is ten percent of the bond, plus expenses | Somebody who is surrendered gets the fee back, less costs. An agent may give a discount |
| United States, lawyers | law of 1997 | A court may award a lawyer's fee to a defendant who wins where the government's position was "vexatious, frivolous, or in bad faith" | Somebody with a lawyer paid by the public. Special circumstances can bar the award |
| United States, cars of other people | ruling, Bennis v. Michigan, 1996, 5 to 4 | The Constitution let Michigan take a couple's car for what the husband did in it, with nothing for the wife's half | Federal law has had a defense for innocent owners since 2000; they must prove it (18 U.S.C. 983(d)) |
| United States, early hearing | ruling, Culley v. Marshall, 2024, 6 to 3 | No separate early hearing is required while a car is held | The final hearing must be timely. States may give more |
| United States, acquitted charges | ruling, United States v. Watts, 1997 | "a jury's verdict of acquittal does not prevent the sentencing court from considering conduct underlying the acquitted charge, so long as that conduct has been proved by a preponderance of the evidence." | Since November 1, 2024 the federal guidelines generally leave such conduct out of the range |
| Maine | law, 15 M.R.S. 5821, changed in 2021 | Property is subject to forfeiture if its owner is convicted | Exceptions in sections 5821-A and 5821-B and for some firearms |

## Minnesota's cash forfeitures of 2025

| The record shows | Records | Not contested | Net dollars to be shared out |
|---|---:|---:|---:|
| No conviction on record | 163 | 152 | $803,877 |
| A conviction on record | 282 | 252 | $1,454,007 |
| All | 445 | 404 | $2,257,884 |

![445 squares, 163 of them red: no conviction on record](CARD_2.png)

In 2024 it was 191 of 512.

**Where the money goes.** For most forfeitures the law gives 70 percent to the police agency, 20 percent to the prosecutor and ten percent to the state (609.5315, subdivision 5). In 2025 police agencies and prosecutors spent $7,109,908 of forfeiture money. The report's line "Salaries" is $494,273, its line "Victim Reparations" is $28,055. About half, $3,618,061, went to capital expenditures.

## What it means in plain words

A conviction is the moment when the state has proved its case. These rules let a cost land before that moment, without it, or after it has failed.

## What the other side says

- Police take money from real dealers: 282 of the 445 records show a conviction.
- Forfeiture is a civil case against a thing, not a punishment of a person. The Supreme Court said in 1996 that it also deters, because an owner who lends a car will take care.
- Towing and storage cost somebody money, and a bail agent has done the work even if the charges are dropped.
- On acquitted charges the Supreme Court said that a longer sentence punishes the crime of conviction, and that an acquittal doesn't prove innocence.

## What speaks against a big reading

These are separate rules from different places. Together they don't show how many people without a conviction paid anything. No conviction on the record isn't proof of innocence. More in [LIMITS.md](LIMITS.md).

## Sources

All addresses, days and checksums: `sources.tsv`. The passages word for word: `sources/passages.tsv`.

## How to check

`python3 build/count.py --check` counts the rows again and fails on one changed digit. The rows in `sources/` come out of the State Auditor's workbooks: property type "Cash", disposition "Cash Forfeiture to be Distributed". `python3 build/draw.py` draws the cards (needs Pillow).
