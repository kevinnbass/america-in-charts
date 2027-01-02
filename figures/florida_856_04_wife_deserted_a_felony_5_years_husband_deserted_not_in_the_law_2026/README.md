# In Florida, deserting your wife is a felony. Deserting your husband isn't.

**Florida's desertion law, as printed for 2026, opens with "Any man who shall in this state desert his wife" and makes it a felony, with up to 5 years in prison. A mother who deserts her children is in the same law. A wife who deserts her husband isn't. The law is from 1897 and was last changed in 1975. Kentucky's law makes a husband liable for "necessaries furnished to her after marriage", and a federal judge wrote in 2019 that Kentucky has no similar law for a wife.**

![Florida Statutes 856.04: Any man who shall in this state desert his wife shall be guilty of a felony of the third degree. He deserts her: 5 years in prison, the normal limit. She deserts him: nothing, this law has no line for it](CARD.png)

## Who is in Florida's law

| Who | In the law | Its words |
|---|---|---|
| A husband who deserts his wife | yes | Any man who shall in this state desert his wife |
| A wife who deserts her husband | no | |
| A father who deserts his children | yes | desert his wife and children, or either of them |
| A mother who deserts her children | yes | any mother, who shall desert her child or children |

The same law covers a man who willfully withholds "the means of support" from his wife or children, and a mother who withholds it from her children.

## Every number

| Number | Value | Passage |
|---|---|---|
| Most years in prison | 5 | 775.082(3)(e) |
| Highest fine | $5,000 | 775.083(1)(c) |
| Year the law was passed | 1897 | 856.04, History |
| Later laws that changed it | 6 | 856.04, History: 1913, 1959, 1961, 1965, 1971, 1975 |
| Year of the last change | 1975 | 856.04, History |
| Years from the judge's warning to the statutes of 2026 | 41 | 1985 to 2026 |

## The prosecutors' book

![Two charges on page 78 of Palm Beach County's Charge Book 2026: the one marked male says did desert his wife and/or child or children, the one marked female says did desert her child or children](CARD_2.png)

The State Attorney for Palm Beach County keeps a book with the wording of its charges. The edition of August 25, 2026 has two for this law, one marked "(male)" and one marked "(female)".

## What the courts said

| Year | Court | Law | What it said |
|---|---|---|---|
| 1979 | Florida Supreme Court, 5 to 2 | Florida 856.04 | No substantial constitutional question has been raised |
| 1985 | One judge of a Florida appeals court | Florida 856.04 | this statute would probably not survive an equal protection challenge. |
| 1990 | Florida appeals court, 3 to 0 | Florida 856.04 | an entirely appropriate party to challenge the constitutionality of section 856.04. |
| 1997 | Kentucky Supreme Court | Kentucky 404.040 | we decline to decide the constitutionality of KRS 404.040. |
| 2019 | U.S. appeals court | Kentucky 404.040 | he did not need to sign any documents because KRS § 404.040 makes him liable by operation of law for his wife’s necessaries, including her medical debts. |

The sentence of 1985 stands in a footnote to the separate opinion of one judge. The ruling of 1990 let a man go ahead with his challenge. It doesn't say how his case ended.

## What it means in plain words

- **Florida.** The one who leaves a wife commits a crime under this law. The one who leaves a husband doesn't.
- **Kentucky.** "Necessaries" are the things that a person needs to live, and courts count medical care among them. If she can't pay her hospital bill, the hospital can turn to him, without his signature.
- **A fair law is already on Florida's books.** Section 827.06 punishes "Any person" who willfully doesn't provide support that he or she owes to "a child or a spouse".

## What the other side says

- **The laws are old.** They come from a time when a wife had few ways to earn her own living. Kentucky's words have been in force in this form since October 1, 1942.
- **The husband has a way out.** In Florida he can't be prosecuted over his wife if there were grounds for divorce at the time and he supported his children. "The marriage is irretrievably broken" is such a ground.
- **Kentucky's law also protects him.** He isn't liable for her other debts, except up to the value of what he got from her through the marriage.

## What speaks against a big reading

These are two laws in two states. They say what the law says and not how often anybody is charged or billed under it. Wives have a duty of support in Florida, too: section 827.06 and the alimony law, 61.09, cover both. More in `LIMITS.md`.

## Sources

1. Florida Senate, 2026 Florida Statutes: https://www.flsenate.gov/Laws/Statutes/2026/856.04 and, in the same place, 775.082, 775.083, 775.084, 61.052, 61.09 and 827.06
2. Office of the State Attorney, 15th Judicial Circuit, Palm Beach County, Charge Book 2026, August 25, 2026: https://sa15.org/wp-content/uploads/ChargeBook-2026-3.pdf
3. Florida Supreme Court, 367 So. 2d 1020, February 8, 1979: https://www.courtlistener.com/opinion/7567659/cooper-v-state/
4. Florida First District Court of Appeal, 480 So. 2d 1366, December 30, 1985: https://www.courtlistener.com/opinion/1646031/shands-teaching-hosp-clinics-v-smith/
5. Florida First District Court of Appeal, January 12, 1990: https://www.courtlistener.com/opinion/7646512/mcgee-v-martinez/
6. Kentucky Legislature, KRS 404.040, database of January 1, 2027: https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=17538
7. Kentucky Supreme Court, 949 S.W.2d 594, June 19, 1997: https://www.courtlistener.com/opinion/2419539/priestley-v-priestley/
8. U.S. Court of Appeals for the Sixth Circuit, No. 18-6302, November 8, 2019: https://www.govinfo.gov/content/pkg/USCOURTS-ca6-18-06302/pdf/USCOURTS-ca6-18-06302-0.pdf
9. U.S. District Court, Eastern District of Kentucky, No. 3:18-cv-00042, August 29, 2019: https://www.courtlistener.com/opinion/9711998/white-v-mscb-inc/

## How to check

- `sources/passages.tsv` has every passage word for word, with its place and address.
- `python3 build/count.py --check` makes the tables again and stops on one changed digit. With `fl_who=FILE` and so on it also looks a passage up in a text that you saved yourself.
- `python3 build/draw.py` draws both cards (needs Pillow).
