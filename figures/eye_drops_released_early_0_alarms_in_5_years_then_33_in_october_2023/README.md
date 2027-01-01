# Eye drops released early, and a lab with 0 alarms in five years and 33 in three days

**A factory in Navi Mumbai, India, released batches of Equate eye drops, a product sold at Walmart, before it had finished the studies meant to show that it could make them right every time. Its quality unit told the U.S. Food and Drug Administration (FDA) that it did so "due to a customer request". In five years the factory's lab had reported no germ result at the "action level". In samples read on October 16 to 18, 2023, during an FDA inspection, there were 33.**

The company is Kilitch Healthcare India Limited. The FDA's warning letter is of March 28, 2024.

![The FDA's sentence on the customer request, marked in yellow, and the three months of shelf tests behind the expiration date](CARD.png)

## The sentence

> "Your QU stated that due to a customer request they released the product for distribution before the studies were completed"

"QU" is the quality unit, the office inside the factory that approves or rejects each batch. The studies are the "process validation". The factory's own procedure, KHIL/RB/QA/081, required them to be completed first. The letter names the product, Equate Hydration. It doesn't name the customer.

The company answered with a changed procedure. The FDA: "Procedural updates are not sufficient to address the QU disregarding what was written in the previous version of the SOP to release product without completed process validation."

The expiration date of the same drops was "based on only three months of accelerated stability data".

## The lab

![Results at the action level: 0 in five years of the factory's own papers, 33 in samples read October 16 to 18, 2023](CARD_2.png)

| Result | Last five years, as reported by the lab | Read October 16 to 18, 2023 |
|---|---|---|
| Action level, cleanest zone (Grade A) | 0 | 15 |
| Action level, zone around it (Grade B) | 0 | 5 |
| Action level, workers | 0 | 13 |
| **Action level, all** | **0** | **33** |
| Alert level, all | 4 | 6 |

The FDA's letter: "Interviews with microbiology laboratory staff and management confirmed that it is your routine practice to fabricate results for samples that were never taken or to alter results for samples that would otherwise fail to meet established specifications."

## Three complaints from the U.S. market
Page 18 of the inspection form lists three complaints on batches for the U.S. market that the company "failed to adequately assess" for "potential microbial contamination":

| Received | What it was about, as the form prints it |
|---|---|
| May 9, 2023 | "have growth inside" |
| April 15, 2023 | "burning", a blacked-out passage, "and oozing" |
| July 22, 2022 | "burning", the rest blacked out |

The products' names are blacked out. The form doesn't say that germs were found in these batches, or that Equate was one of them.

## The recall

The company announced it in November 2023, for "potential safety concerns after FDA investigators found insanitary conditions". The FDA put all 22 entries in Class I, where there is "a reasonable probability" that use "will cause serious adverse health consequences or death".

| Brand | Entries | Bottles |
|---|---|---|
| Rugby | 2 | 1,548,864 |
| CVS Health | 6 | 1,084,080 |
| Up & Up (Target) | 2 | 539,112 |
| Leader (Cardinal Health) | 5 | 272,088 |
| Rite Aid | 5 | 37,512 |
| Equate (Walmart) | 1 | 33,984 |
| Velocity Pharma | 1 | 2,820 |
| **All** | **22** | **3,518,460** |

## What it means in plain words
An eye drop has to be sterile, because it skips some of the body's own defenses. Nobody can test every bottle without opening it. So the proof lies in the process: studies that show it works every time, and germ checks of the rooms and the workers. By the FDA's account, the first was unfinished for one product in this factory, and some results of the second were made up.

## What the other side says
- The company told the public in November 2023 that it had "not received any reports of adverse events related to this recall".
- The FDA wrote on October 27, 2023 that it had "not received any adverse event reports of eye infection associated with these products at this time".
- The recall was voluntary. The company hired an outside consultant, changed procedures and committed to suspend production for the U.S. market. The FDA acknowledged the consultant and the suspension in its letter.

## What speaks against a big reading
- **The customer isn't named.** Walmart sold the product; the letter doesn't say who asked, or what exactly was asked for.
- **How many bottles went out early isn't stated.** The 33,984 recalled Equate bottles are all lots, not the early ones.
- **The recall wasn't about the early release.** It was about conditions in the plant.
- **The 33 are checks of rooms and workers,** not of drops in bottles. The papers name no patient who was harmed.
- **One factory, one inspection, in October 2023.** More in `LIMITS.md`.

## Sources
1. FDA, Warning Letter 320-24-29, March 28, 2024: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/kilitch-healthcare-india-limited-672956-03282024
2. FDA, warning to consumers, October 27, 2023, with updates: https://www.fda.gov/drugs/drug-safety-and-availability/fda-warns-consumers-not-purchase-or-use-certain-eye-drops-several-major-brands-due-risk-eye
3. FDA, Form FDA 483, October 20, 2023, pages 4, 7, 8, 16 and 18: https://www.fda.gov/media/174223/download
4. openFDA, recall event 93357: https://api.fda.gov/drug/enforcement.json?search=event_id:93357&limit=100
5. The company's recall notice, November 15, 2023: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts/kilitch-healthcare-india-limited-issues-voluntary-nationwide-recall-various-eye-drops-potential
6. FDA, recall classes: https://www.fda.gov/safety/industry-guidance-recalls/recalls-background-and-definitions
7. FDA, Import Alert 66-40, where the plant is listed since October 23, 2023: https://www.accessdata.fda.gov/cms_ia/importalert_189.html

Days and checksums: `sources.tsv`. The passages word for word: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: 15 + 5 + 13 = 33, and the 22 lines of `sources/recall_entries_event_93357.tsv` add up to 3,518,460.
