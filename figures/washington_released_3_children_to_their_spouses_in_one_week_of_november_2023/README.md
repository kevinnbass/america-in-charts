# Washington released 3 children to their spouses in one week of November 2023

**In one week of November 2023 the health department's refugee office released more than 2,400 children who had been found in the United States without a parent or guardian to care for them. Three of them were released to their spouses, and one of those spouses was 40 years old. Homeland Security's inspector general, who reported it, wrote that such relatives "may have been appropriately qualified based on ORR's policy". ORR is the refugee office.**

![The inspector general's sentence, with the key words marked: released to their spouses, 40 years old, may have been appropriately qualified](CARD.png)

## The numbers
| What | Number | How the report puts it | Page |
|---|---:|---|---:|
| Children released to sponsors in that week | more than 2,400 | "more than 2,400 UACs released to sponsors over 1 week in November 2023" | 8 |
| To a parent or legal guardian | more than 1,000 | "more than 1,000 UACs to their parent or legal guardian" | 8 |
| To unrelated sponsors or distant family | about 300 | "approximately 300 UACs to unrelated sponsors or distant family members" | 8 |
| To their spouses | 3 | "Three UACs were released to their spouses" | 8 |
| Age of one of the three spouses | 40 | "including one spouse who was 40 years old" | 8 |

All from Homeland Security inspector general, OIG-25-21, March 25, 2025. UAC means unaccompanied alien child. The same as a file: `tables/1_who_took_the_children_one_week_november_2023.tsv`.

![Bars: more than 2,400 children released to sponsors in one week, more than 1,000 to a parent or legal guardian, about 300 to unrelated sponsors or distant family, 3 to their spouses](CARD_2.png)

## What it means in plain words
- **Who counts as an unaccompanied child.** Somebody under 18 with no lawful immigration status and no parent or legal guardian in the United States available to care for them. The law's definition doesn't mention marriage. A parent can still come forward later and be the sponsor.
- **Who decides.** The Office of Refugee Resettlement, part of the Department of Health and Human Services, places these children with sponsors, the people who take them in. ICE runs their immigration cases and doesn't choose the sponsor.
- **The rule may have allowed it.** That is the inspector general's wording: "may have been". The report doesn't say that a rule was broken, and it doesn't say that none was.

## What the rules say about a spouse
- **The policy of 2023.** The office described it in a proposed rule of October 4, 2023: parents first, then legal guardians, then adult relatives. A check of each sponsor included "the proposed sponsor's relationship to the child".
- **The rule of April 30, 2024,** in force since July 1, 2024, has the same order. Its definition of a close relative takes in an "immediate relative through legal marriage or adoption".
- **The word "spouse" isn't in that document,** which is 234 pages long with the explanations. Neither are "husband", "wife" and "married". "Marriage" is there six times: three times in the definition of a close relative, three times for marriage certificates in a child's file (`tables/2_words_in_the_2024_rule.tsv`). So the document neither names spouses as sponsors nor shuts them out.
- **The change of March 25, 2025** took out a paragraph on the immigration status of sponsors. It left the order of sponsors as it was.

## What came of the report
Its four recommendations went to ICE: sharing information, correcting addresses, late court notices, and raising concerns about a child's safety. ICE agreed to all four. None is about spouses. The report has no answer from the refugee office on the three releases.

## What the other side says
- **Sponsors were checked.** Under the office's policy a sponsor's identity and relationship to the child were verified, and the sponsor had to be found able to care for the child. The report doesn't say that a check was skipped for these three.
- **Most of the children went to others.** More than 1,000 of that week's children went to a parent or legal guardian.
- **The greater risk was seen elsewhere.** In the same sentence the report gives the view of one ICE officer: the children "most at risk for trafficking or forced labor are those released to an unrelated sponsor".

## What speaks against a big reading
- **Three of more than 2,400 is a small number.**
- **It is one week.** The report doesn't say why it took that week, and it gives no count of spouses for any other. Nothing can be worked out from it for a year.
- **The ages of the three children aren't in the report,** and neither are the ages of the other two spouses. A child can be 17.
- **Nothing in the report says that any of the three was harmed.**
- **The three were counted from release data of the health department,** and the inspector general didn't test how reliable those data are.

More in `LIMITS.md`.

## Sources
- Homeland Security inspector general, OIG-25-21, March 25, 2025: https://www.oig.dhs.gov/sites/default/files/assets/2025-03/OIG-25-21-Mar25.pdf
- Office of Refugee Resettlement, proposed rule, October 4, 2023: https://www.govinfo.gov/content/pkg/FR-2023-10-04/pdf/2023-21168.pdf
- Office of Refugee Resettlement, final rule, April 30, 2024: https://www.govinfo.gov/content/pkg/FR-2024-04-30/pdf/2024-08329.pdf
- Office of Refugee Resettlement, change of the rule, March 25, 2025: https://www.govinfo.gov/content/pkg/FR-2025-03-25/pdf/2025-04971.pdf

Days and checksums: `sources.tsv`. Every passage used, word for word, with its page: `sources/passages.tsv`.

## How to check
By hand: open page 8 of OIG-25-21 and read the last paragraph. `python3 build/count.py --check` takes each number out of the passages again and stops on any changed number. With `RULE=FILE` it also counts the words in a text of the 2024 rule that you saved yourself. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow).
