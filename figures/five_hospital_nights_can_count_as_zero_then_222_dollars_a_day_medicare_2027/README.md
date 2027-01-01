# Five nights in a hospital bed can count as zero for Medicare

**Before Original Medicare pays for skilled care in a nursing home, it usually asks for 3 days in a row as an admitted hospital patient. Nights "under observation" add 0 to those 3 days, however many there are. If the days count, day 20 in the nursing home costs $0, day 21 costs $222 in 2027, and from day 101 the patient pays everything.**

![Medicare's words: time under observation doesn't count toward the 3-day qualifying inpatient hospital stay, even if you're there overnight. Beside it a large 0](CARD.png)

## The rule in Medicare's words
> "Time you spend at the hospital under observation or in the emergency room before you're admitted doesn't count toward the 3-day qualifying inpatient hospital stay, even if you're there overnight."

> "Remember, even if you stay overnight in a regular hospital bed, you might be an outpatient."

The day of admission counts, the day of leaving doesn't. Medicare's example: one day under observation and then two days as an admitted patient are 2 days, not 3, and the nursing home isn't covered.

## What the nursing home costs a day
![Cost a day in 2027: $0 on days 1 to 20, $222 on days 21 to 100, all costs from day 101](CARD_2.png)

| What you pay | 2026 | 2027 |
|---|---|---|
| Days 1 to 20 | $0 | $0 |
| Days 21 to 100 | $217 | $222 |
| Day 101 and after | all costs | all costs |
| Deductible, once per benefit period | $1,736 | $1,776 |

If all 80 days from 21 to 100 are covered in 2027, they come to $17,760 before other insurance. A deductible that was paid for the hospital in the same benefit period isn't paid again. "Days 101 and beyond: You pay all costs."

## What a family can do, from Medicare's pages
1. **Ask every day.** "Each day you have to stay, you or your caregiver should ask the hospital and/or your doctor, a hospital social worker, or a patient advocate if you're an inpatient or outpatient."
2. **Ask for the observation notice** (Medicare Outpatient Observation Notice). It is due once observation lasts more than 24 hours, by hour 36 at the latest, and sooner if the patient leaves, is moved or is admitted. It gives the reason and warns: "After you leave the hospital, Medicare may not pay if you go to a skilled nursing facility."
3. **If the hospital admits the patient and then changes it back to observation,** ask for the Medicare Change of Status Notice (CMS-10868). It explains a fast appeal to an outside reviewer. Medicare says it's best to file while still in the hospital; a later request is possible. In Original Medicare with Part B, the hospital stay must last at least three days; without Part B there is no minimum.
4. **Before leaving for the nursing home,** ask the doctor or the hospital if Medicare will cover it.
5. **With a private Medicare Advantage plan,** ask the plan. It may drop the 3 days, and it may charge for days 1 to 20.

This page repeats Medicare's published rules. It isn't medical or legal advice.

## How long people are under observation
The newest count by nights used here is old. It is for 2012, by the Inspector General of the health department:

| Nights in the hospital, 2012 | Observation stays | Share |
|---|---|---|
| 0 nights | 126,264 | 8% |
| 1 night | 833,583 | 55% |
| 2 nights | 385,830 | 26% |
| 3 nights or more | 166,198 | 11% |
| all observation stays | 1,511,875 | 100% |

## What the other side says
- **The hospital has to tell the patient.** It does, but only after more than 24 hours of observation, and it has until hour 36.
- **It is the law, not a choice of Medicare.** The law asks for a hospital stay in which the patient "was an inpatient for not less than 3 consecutive days". In 2016 the agency that runs Medicare told the Inspector General that it lacks the statutory authority to count outpatient time. Congress can change the law.
- **Observation is there so that a doctor can decide.** Medicare describes it that way, and it pays for observation itself under Part B.

## What speaks against a big reading
- Most observation stays were short: in 2012, 63% lasted one night or none.
- Medicare often paid anyway in 2012. The table counts hospital stays of 3 nights or more with fewer than 3 inpatient nights, mixed stays included.

| Hospital stays, 2012 | Number |
|---|---|
| 3 nights or more, fewer than 3 as an inpatient | 617,702 |
| followed by skilled nursing home care within 30 days | 25,245 |
| Medicare paid for that care, improperly by its rule | 23,148 |
| the patient was liable for all of it | 2,097 |

- Some doctor groups (Accountable Care Organizations) have a waiver of the 3 days, and private plans may drop them.
- Even with 3 inpatient days, Medicare pays only for daily skilled care, generally begun within 30 days of leaving the hospital. Long stays for help with daily life aren't what this rule is about.

More in `LIMITS.md`.

## Sources
- **The rule and the costs:** Medicare.gov, Skilled nursing facility care: https://www.medicare.gov/coverage/skilled-nursing-facility-care
- **Inpatient or outpatient:** https://www.medicare.gov/coverage/inpatient-hospital-care/inpatient-outpatient-status
- **The $222 a second time:** release of November 17, 2026: https://www.cms.gov/newsroom/fact-sheets/2027-medicare-parts-b-premiums-deductibles
- **The notices:** Medicare Claims Processing Manual, Chapter 30, sections 400 and 450: https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/clm104c30.pdf
- **The fast appeal:** https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/original-medicare/appeal-part-a-hospital-status-change
- **The law:** U.S. Code, Title 42, section 1395x(i): https://www.govinfo.gov/content/pkg/USCODE-2024-title42/html/USCODE-2024-title42-chap7-subchapXVIII-partE-sec1395x.htm
- **The counts of 2012:** https://oig.hhs.gov/documents/evaluation/2647/OEI-02-12-00040-Complete%20Report.pdf
- **The answer of 2016:** pages 19 and 31: https://oig.hhs.gov/documents/evaluation/2665/OEI-02-15-00020-Complete%20Report.pdf

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` reads the official passages in `sources/passages.tsv` again and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open an address above and look for the passage at the place that `sources/passages.tsv` names.
