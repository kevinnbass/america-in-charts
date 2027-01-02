# On paper, a man couldn't be raped: the FBI until 2013, the military until 1992, Georgia in 2026

**For more than 80 years, the FBI's national count defined rape as "the carnal knowledge of a female forcibly and against her will". Since January 2013 it says "the victim". American military law said "a female not his wife" until October 23, 1992. Georgia's rape law still names only "a female": the 2026 session ended without a change. And in the government's survey of 2016 and 2017, about 12.6 million men, 10.7%, had been made to penetrate somebody without their consent, attempts included. The survey's report gives that its own name and its own number, outside the number for rape.**

![The FBI's old and new definitions of rape, one above the other, with "of a female" and "the victim" marked](CARD.png)

## What each text said of the victim

| Text | Stood | Words on the victim | An attack on a man was |
|---|---|---|---|
| FBI, national count | for more than 80 years, until the end of 2012 | "a female" | "aggravated assaults or sex offenses" |
| Military law, Article 120 | from May 31, 1951 until October 23, 1992 | "a female not his wife" | sodomy (Article 125) and other crimes |
| Georgia, section 16-6-1 | in the code of 2025, unchanged by the 2026 session | "A female" | aggravated sodomy and other crimes |

![The three texts, word for word, with the words on the victim marked](CARD_2.png)

## The survey

Lifetime, adults in the United States, completed or attempted:

| Who | What | Share | Range | Estimated number | Table |
|---|---|---|---|---|---|
| Women | rape | 26.8% | 25.6 to 28.1 | 33,466,000 | 3.1.b |
| Men | rape, as the report defines it | 3.8% | 3.3 to 4.4 | 4,471,000 | 3.2.b |
| Men | made to penetrate | 10.7% (one in 9.3) | 9.8 to 11.7 | 12,604,000 | 3.2.c |

The two numbers for men can't be added: one man can stand in both.

## How the words changed

- **FBI.** An advisory board "made up of representatives from all facets of law enforcement" recommended the change. Director Robert S. Mueller approved it in December 2011. It took effect on January 1, 2013.
- **Military.** Congress struck the words "with a female not his wife" in Public Law 102-484. The heading of that paragraph is "Removal of limitations relating to gender and marital relationship".
- **Georgia.** House Bill 1289 of 2026 would have struck "a female" and written "he or she" and "another". The House's final list of May 14, 2026 shows it with the Judiciary Non-Civil committee, with dates of February 12 and 17 and nothing after. The State's summary of the 2026 session lists every changed section, and 16-6-1 isn't among them.

## Who got help

- **California.** The law on grants to shelters spoke of "women and their children". In Woods v. Horton (October 14, 2008) an appeals court held that this violated equal protection and extended the benefits to men, "whom the Legislature improperly excluded".
- **The Violence Against Women Act** is from 1994. Public Law 109-162, signed January 5, 2006, added: "Nothing in this title shall be construed to prohibit male victims of domestic violence, dating violence, sexual assault, and stalking from receiving benefits and services under this title."

## What it means

The word decides which number a victim lands in. For most of a century, a raped man could stand in the FBI's national count, but not under rape.

## What the other side says

- Most rape victims are women: 33.5 million in the survey, against 4.5 million men by the same definition.
- Attacks on men were punished. In Georgia, aggravated sodomy brings life, or at least 25 years in prison and then probation for life.
- The old words failed women, too. They left out oral and anal rape, rape with an object and, in the military, a man's own wife.
- The survey's report doesn't hide the men. It counts them in a wider sum, "contact sexual violence".

## What speaks against a big reading

- The FBI's second, more detailed system (NIBRS) already took male victims before 2013.
- These are three texts, not all American law. Other States have their own words.
- The California father's account is what he alleged. The State answered that the service he called does help men, and that 85% of the agencies funded by its health department served men as well as women.
- The act of 1994 didn't forbid helping men. The sentence of 2006 made it plain.

More in `LIMITS.md`.

## Files and how to check

- `tables/definitions.tsv`, `tables/survey.tsv`, `tables/passages.tsv`: every text, number and quotation, with place and address.
- `sources/`: the FBI's addendum, the military article as of 1994, Georgia's bill, and the passages and rows that the tables are made from. `sources.tsv`: address, day and checksum of each source.
- `python3 build/count.py --check` makes the tables again and stops on a change. With `cdc=FILE` and the like it also finds each passage in a text that you saved yourself.
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. FBI, "Rape Addendum", Crime in the United States 2013: https://ucr.fbi.gov/crime-in-the-u.s/2013/crime-in-the-u.s.-2013/rape-addendum/rape_addendum_final.pdf
2. FBI, "Forcible Rape", Crime in the United States 2012: https://ucr.fbi.gov/crime-in-the-u.s/2012/crime-in-the-u.s.-2012/violent-crime/rape
3. United States Code, 1994 edition, title 10, section 920: https://www.govinfo.gov/content/pkg/USCODE-1994-title10/html/USCODE-1994-title10-subtitleA-partII-chap47-subchapX-sec920.htm
4. Public Law 102-484, sections 1066(c) and 1067, 106 Stat. 2506 (75 MB): https://www.govinfo.gov/content/pkg/STATUTE-106/pdf/STATUTE-106-Pg2315.pdf
5. Centers for Disease Control and Prevention, National Intimate Partner and Sexual Violence Survey: 2016/2017 State Report, December 2023, copy at the Illinois Coalition Against Sexual Assault: https://icasa.org/uploads/documents/Stats-and-Facts/NISVS-2016-2017-State-Report-508.pdf
6. Official Code of Georgia Annotated, 2025 Supplement: https://www.legis.ga.gov/api/document/docs/default-source/joint-features-document-library/t16-ch1-6-%28v14%29-pdf.pdf
7. Georgia House Bill 1289 (2026): https://www.legis.ga.gov/api/legislation/document/20252026/242386

The other addresses stand in `sources.tsv`.
