# Injections for the U.S.: logged as sterilized in 3 batches, and 328 steps that no record shows

**In early 2024, workers of an injection factory in India told the U.S. Food and Drug Administration (FDA) that they hadn't washed or sterilized two bowls on the filling line between three batches of injections. The batch records said that it had been done. The FDA's inspection form calls all three "U.S. batches". The same form lists 328 steps on the filling line that were missing from the records of at least eight batches for the U.S. market.**

The factory is Unit III of Eugia Pharma Specialities Limited in Pashamylaram, Telangana. Its parent company is Aurobindo Pharma Limited. The inspection ran from January 22 to February 2, 2024. The FDA's warning letter is of August 15, 2024.

![The sentence of the FDA's inspection form on the bowls, marked in yellow, and the three batches](CARD.png)

## The sentence

> "Production personnel confirmed they had not performed the bowl disassembly, washing, or sterilization between these batches."

Right before it, the form says what the factory's cameras had recorded: "Review of CCTV showed the stopper bowl and cap bowl were not removed from the (b)(4) during the disassembling step."

The warning letter says it in the FDA's own words: "operators documented in production records for three batches of sterile injectable drug products that the stopper (b)(4) bowl and cap (b)(4) bowl for your (b)(4) were cleaned and sterilized without performing these activities."

"(b)(4)" marks words that the FDA blacked out as confidential business information.

## What the records said, and what staff told the FDA

| What | The records | The staff | Batches |
|---|---|---|---|
| Stopper bowl and cap bowl | cleaned and sterilized | not done between these batches | 3 |
| Cleaning of one filling line | a time for each cleaning activity | they "made up the time" | blacked out |
| Germ swabs of tools and machines | taken, no growth | not taken; unused swabs went to the lab | 3 |
| Germ plates of surfaces | taken, no growth | 10 taken for one batch, none for the two others | 3 |
| Particle counts of the air | taken in the filling room | taken in the corridor, with the clock set back | several |

On the air counts, one operator said why: "the tests do not always pass when taken in the filling room at the designated locations." Printouts of failed tests were discarded.

## Steps that no record shows

![Steps on the filling line missing from the records, by entry in the FDA's form: 167, 97, 24, 21, 12 and 7](CARD_2.png)

| Entry in the form | Batches | Steps not recorded |
|---|---|---|
| a | 1 | 24 |
| b | 1 | 21 |
| c | 2 | 97 |
| d | 2 or more | 167 |
| e | 1 | 12 |
| f | 1 | 7 |
| **All** | **at least 8** | **328** |

Such a step is called an intervention: a worker clears a jammed vial or stopper, or adjusts a part, while the line is set up or filling. The sum is added up here; the form prints the six numbers.

## What it means in plain words
An injection goes past the skin, so it has to be sterile. These vials were filled under clean-room conditions, and the proof that this worked is written down step by step: what was cleaned, what was tested, who reached into the line. Quality staff use those records to decide if a batch may be sold. By the FDA's account, parts of these records described work that hadn't been done.

Before June 30, 2022, the factory also checked the camera footage of each batch before that decision. It ended this for each batch "with no documented justification".

## What the other side says
- The company stopped some lines after the inspection and announced on March 12, 2024 that distribution had started again.
- It brought in outside consultants, which the FDA acknowledged in its letter. It told the FDA that "production and cleaning activities will be performed under supervision and will also include video review." The FDA called the answer inadequate, because it didn't settle how long the footage would be kept.
- Aurobindo told the stock exchanges on August 16, 2024: "There is no impact on the existing supplies to the US markets."
- The FDA inspected the factory again from January 27 to February 6, 2026 and made 11 observations. Aurobindo called them "procedural in nature". In a letter of August 13, 2026 to a sister factory, the FDA wrote that this factory was "in unacceptable CGMP status", which means below its manufacturing rules.

## What speaks against a big reading
- **The papers don't say that a vial was contaminated** or that a patient was harmed.
- **The drugs and the batches are blacked out.** "U.S. batches" says for which market they were made. It doesn't say that they were shipped.
- **Three batches, two bowls.** It isn't a count of all batches or all equipment, and the form says "between these batches", so the bowls weren't necessarily unsterilized at the start.
- **The inspection form is a first record.** It says of itself that its observations "do not represent a final Agency determination". The warning letter repeats the bowls, the air records and the missing steps.
- **One factory, one inspection in 2024.** More in `LIMITS.md`.

## Sources
1. FDA, Warning Letter 320-24-55, August 15, 2024: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/eugia-pharma-specialities-limited-681905-08152024
2. FDA, Form FDA 483, February 2, 2024, pages 1, 7, 8, 11 to 13 and 24: https://www.fda.gov/media/176315/download
3. Aurobindo, August 16, 2024: https://www.aurobindo.com/api/uploads/disclosureofeventsinformation/LtrToSEsonEugiaUnit3USFDAWL16082024.pdf
4. Aurobindo, March 12, 2024: https://www.aurobindo.com/api/uploads/disclosureofeventsinformation/LtrToSEsEugiaUnitIIIupdates12032024.pdf
5. Aurobindo, February 2, 2024: https://www.aurobindo.com/api/uploads/disclosureofeventsinformation/LtrToSEsEugiaUSFDAobservatios02022024.pdf
6. Aurobindo, February 6, 2026: https://www.aurobindo.com/api/uploads/disclosureofeventsinformation/LtrToSEsEugiaUnitIIIUSFDAinspection06022026.pdf
7. FDA, Warning Letter 320-26-115, August 13, 2026: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/eugia-pharma-specialities-limited-730469-08132026

Days and checksums: `sources.tsv`. The passages word for word: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` adds everything up again and stops on any changed number or quotation. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: 24 + 21 + 97 + 167 + 12 + 7 = 328.
