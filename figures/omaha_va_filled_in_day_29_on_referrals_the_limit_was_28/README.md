# The limit was 28 days. Omaha's VA filled in day 29.

**From March 7 to April 11, 2024, the computer at the Omaha VA Medical Center in Nebraska filled in day 29 as the requested date on referrals. The limit that gives a veteran the choice of an outside specialist is 28 days. The share of referrals with day 29 went from 1.6 percent before to 28.7 percent while the setting ran. The inspector general of the Department of Veterans Affairs (VA) counted 8,517 such referrals for 6,029 veterans. Of those veterans, 2,096 could go outside for another reason.**

![The limit was 28 days, Omaha's VA filled in day 29. A sentence of the inspector general with the words "an artificial restriction on veterans' access to community care" marked, and the number 6,029](CARD.png)

![Two bars: 1.6 percent of referrals had day 29 before March 7, 2024, and 28.7 percent from March 7 to April 11, 2024](CARD_2.png)

## The numbers

| What | Number | Page of the report |
|---|---:|---|
| Limit for specialty care, days from the request | 28 | 2; rule, 84 FR 26310 |
| Limit for primary care, mental health and some extended care, days | 20 | 2; rule, 84 FR 26310 |
| Day filled in by the computer, the day of the request counted as day 1 | 29 | 13 |
| Days that the setting ran, March 7 to April 11, 2024 | 36 | 8 |
| Share of referrals with day 29 before March 7, 2024 | 1.6% | 21 |
| Share of referrals with day 29, March 7 to April 11, 2024 | **28.7%** | 21 |
| Referrals with day 29 while the setting ran, inspector general's count | 8,517 | 21 |
| The same, the hospital's count | 8,484 | 21 |
| Veterans with such a referral | **6,029** | 21 |
| Of them, could go outside for another reason, such as a long drive | 2,096 | 21 |
| Mental health referrals with day 29 (limit 20 days) | 327 | 18 |
| Extended care referrals with day 29 (limit 20 days) | 124 | 18 |
| Primary care referrals with day 29 (limit 20 days) | 85 | 18 |
| Patients in the hospital's own review | 489 | 34 |

The 327, 124 and 85 come from the hospital's data, the 8,517 from the VA's central data. They shouldn't be subtracted from each other.

## What it means in plain words

A referral carries a requested date. The report calls it the clinically indicated date. The veteran and the doctor agree on it, and it should be the soonest date that fits the patient. It isn't the appointment.

It decides if the wait counts. If the requested date lies within 28 days, the staff checks whether the VA can see the veteran within 28 days. If the VA can't, the veteran can choose an outside doctor at the VA's cost. The VA calls this community care. If the requested date lies past the limit, the veteran has no such choice because of the wait.

The VA counts the day of the request as day 1. A request of April 1 plus 28 days gives April 29, and that is day 29.

## Who knew what, and when (2024)

| Day | What happened | Page |
|---|---|---|
| February 21 | The regional manager answers the hospital's director that the date must be entered by hand | 8, 12 |
| March 4 | The chief of staff is told that no preset should be used | 12 |
| March 5 | The chief of staff orders the preset | 8 |
| March 7 | The setting starts | 8 |
| March 22 | The regional manager tells the hospital to remove it. The chief of staff tells the computer team to "hold off" | 22 |
| April 11 | The setting is removed | 22 |
| November 22 | The VA's national policy now says in so many words that the date may not be filled in beforehand | 25, 31 |

The inspector general concluded that the director and the chief of staff "intentionally disregarded both policy and direction" from the region (page 13). On the reason, the hospital's answer to the regional office was, in the report's words, that it had asked for the change "to assist with community care costs" (page 20, note 55).

## What the other side says

- **The chief of staff said he thought that day 29 was inside the limit,** because 28 days were added. The report: "Therefore, this assumption was incorrect." (page 17)
- **Doctors were asking for dates that were too soon.** The two leaders said so, and the hospital had room to see the patients itself, only later. One example: routine nail trimming, requested for the same day (page 16). The report says that this doesn't explain how a preset date would have solved the problem (page 17).
- **"Hold off" had a reason:** the hospital wanted to change the referrals only once (page 22).
- **The director said she didn't recall** getting the February 21 answer before the setting started. Emails show that she had acknowledged it (page 12).
- **The hospital found no harm.** It reviewed 489 patients: "No harm related to delay in care was identified." (page 34)
- **The regional director agreed** with the findings and recommendations (page 32).

## What speaks against a big reading

- **6,029 is not a number of refusals.** They are veterans "potentially affected". How many would have gone outside, the report doesn't say.
- **About a third, 2,096, lost nothing by it.** They could go outside for another reason.
- **Some of the dates may have been chosen.** Before the setting, 1.6 percent of referrals had day 29, too. Doctors could overwrite the preset, and some did. The report says that it's difficult to tell a chosen day 29 from a preset one.
- **The effect on care is open.** "As a result, the effect on veteran care remains unknown." (page 22) Some specialties took longer while the setting ran, others were faster.
- **The policy wasn't explicit at the time.** The report says that the ban was "implied" (page 8).
- **It was one hospital and 36 days,** and it ended. All four recommendations were closed as implemented by November 25, 2025.

More in `LIMITS.md`.

## Files and how to check

- `sources/passages.tsv`: 38 short passages of the report, the rule and the status page, word for word, each with its page.
- `tables/1_numbers.tsv`, `tables/2_timeline.tsv`: made from these passages.
- `python3 build/count.py --check` makes the tables again and stops on one changed digit. With `report=FILE` and `rule=FILE` it also finds each passage in a text that you saved yourself (`pdftotext -layout`).
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. VA Office of Inspector General, "A Prohibited Default in the Clinically Indicated Date Field Limited Some Veterans' Eligibility for Community Care at the Omaha VA Medical Center in Nebraska", review 24-02356-58, April 10, 2025: https://vaoig.gov/sites/default/files/reports/2025-04/vaoig-24-02356-58_0.pdf
2. Department of Veterans Affairs, "Veterans Community Care Program", final rule, June 5, 2019, 84 FR 26278, sections 17.4010 and 17.4040: https://www.govinfo.gov/content/pkg/FR-2019-06-05/html/2019-11575.htm
3. VA Office of Inspector General, page of the review with the state of its recommendations: https://vaoig.gov/reports/review/prohibited-default-clinically-indicated-date-field-limited-some-veterans-eligibility
