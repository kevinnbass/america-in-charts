# One VA health system took 1,124 veterans off its doctors' lists too early and filed them under "missing/unknown"

**In 2025 the VA health system of the Ozarks (Arkansas, Missouri and Oklahoma) took 1,124 veterans off the lists of their primary care teams, on average about 12 months before the VA's rule allows it. The reason entered in the computer was "missing/unknown". One of them was an 89-year-old veteran whose son asked for a bath aide seven months later. The VA's inspector general writes: "because this veteran did not have a primary care provider assigned, no order was placed."**

![Two passages of the inspector general's report: an 89-year-old veteran was removed from the list, and no order for home care was placed](CARD.png)

| Place | Veterans taken off in 2025 |
|---|---:|
| Fayetteville, Arkansas (medical center) | 536 |
| Springfield, Missouri | 412 |
| Branson, Missouri | 86 |
| Joplin, Missouri | 62 |
| Harrison, Arkansas | 15 |
| Jay, Oklahoma | 11 |
| Fort Smith, Arkansas | 1 |
| Ozark, Arkansas | 1 |
| **All** | **1,124** |

With the same reason there were about 200 in 2024 and eight from January to May 2026. The leaders of primary care there had the staff cut at 24 months without a visit, where the VA's rule is 36 (pages 8 and 9). Of the 30 files that the inspector general read, 28 show no attempt to tell the veteran (page 10).

## One veteran in Springfield
| Day | What happened |
|---|---|
| May 17, 2023 | A primary care visit |
| May 14, 2025 | The clinic takes the veteran off the list. The rule is 36 months without a visit, and it had been just under 24 |
| December 16, 2025 | The son asks for a bath aide. A social worker says that the veteran must first get back on a list, and gives out a phone number |
| February 12, 2026 | The veteran doesn't come to an appointment for new patients. The staff can't reach the veteran to set another |

## Four more cases, at other places and in other years
![Three biopsies in Augusta took 40, 41 and 74 business days, against a limit of 7 for routine reports](CARD_2.png)

| Where and when | What the inspector general found | Number | What has happened since |
|---|---|---|---|
| Eastern Kansas, 2023 | A scan that looked like lung cancer was faxed to the wrong VA hospital. Staff asked for it once, where the rule is three times, and closed the order. The result was in the record about two weeks later. The patient heard it about three months after the scan. Diagnosis and treatment came late | 1 try of 3 | All six recommendations closed by May 12, 2026 |
| Augusta, Georgia, cases from 2021 to March 2026 | Three biopsies waited in the lab. Leaders knew of the backlog in early 2024 | 40, 41 and 74 business days | The backlog was gone on August 4, 2026. The hospital says that it met its target from July to September 2026. All nine recommendations open on January 1, 2027 |
| A disability claim, 2023 | A veteran with prostate cancer and service in Kuwait was turned down after a medical opinion that wasn't needed | $388 for the opinion, nearly $47,000 underpaid in 19 months | New guidance. Both recommendations closed by July 9, 2025. The report doesn't say whether the veteran was paid |
| The veterans' suicide hotline, mid-July 2022 to June 2023 | The VA paid for backup call-takers that the contractor didn't provide | about $11.2 million, two calls sent | An internal backup was built. Asking the lawyers about the money was open on January 1, 2027 |

Two more reports belong to the same field. About 78,000 emergency claims from hospitals and others were turned down over a 90-day limit after Congress had set 180 days in December 2022. The report gives no number for how many were valid, and the VA said in June 2026 that it was reviewing them. In Oklahoma City, lab results came late for four patients, and the hospital's review found no harm.

## What it means in plain words
A veteran gets home care, a specialist or a test result through a care team. When the list, the fax or the inbox fails, nobody at the other end knows that somebody is waiting. Each of these cases is such a break. They are separate cases, not one chain.

## What the other side says
- **Ozarks:** the VA says that it reviewed 1,209 veterans taken off from April 2024 to April 2026 and found no significant clinical impact and no adverse events, and that it offered them "immediate reestablishment of care". Its leaders said that they had lost many primary care providers, couldn't replace them during a federal hiring freeze, and wanted room for new patients.
- **Kansas:** the hospital agreed with the findings and said that providers would be reminded of the tools for tracking results.
- **Augusta:** the head of the lab named the workload, and trusted that the oldest cases came first. Two other VA officials said that workload or staffing wasn't the reason.
- **Disability claims:** the VA's benefits office agreed and changed its manual.
- **Hotline:** contract officials pointed to the fixed price and to the contractor's work toward a security approval.

## What speaks against a big reading
See `LIMITS.md`. In short: seven reports, most of them begun by a complaint, aren't a sample of the VA. The report names no harm to the 89-year-old. Much of it was repaired in 2025 and 2026.

## Sources
Seven reports of the VA's Office of Inspector General, with address, day and checksum in `sources.tsv`. The passages used, word for word with their pages, are in `sources/passages.tsv`.

## Tables
- `tables/1_taken_off_by_place_2025.tsv`
- `tables/2_taken_off_by_period.tsv`
- `tables/3_one_veteran_in_springfield.tsv`
- `tables/4_three_biopsies_in_augusta.tsv`
- `tables/5_the_other_numbers.tsv`

## How to check
`python3 build/count.py --check` takes every number out of the passages again, adds up the places and stops on one changed digit. With the reports saved under the names in `sources.tsv`, `python3 build/count.py --check --papers FOLDER` also looks up each passage on its page. `python3 build/count.py` writes the tables, `python3 build/draw.py` draws the cards (needs Pillow).
