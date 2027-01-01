# An unmarried father has no custody until a court acts, in Ohio and 5 more States

**In Ohio, the mother of a child born outside marriage has sole custody from birth until a court orders otherwise. The father's signature on the State's paternity form makes supporting the child his legal duty and gives him no custody. Massachusetts, Michigan, Minnesota, South Carolina and Wisconsin have the same rule, even after he signs. Ohio rewrote its custody law in December 2026 and kept it.**

![Ohio's sentence with the words "sole residential parent and legal custodian" marked, and the number 51,000: unmarried women in Ohio with a new baby, by a survey of 2023](CARD.png)

## Ten States' laws

| State | What the law says | Custody stays with her until a court acts, even after he signs |
|---|---|---|
| Ohio | "is the sole residential parent and legal custodian of the child until a court of competent jurisdiction issues an order" | yes |
| Massachusetts | "the person who gave birth shall continue to have custody of a nonmarital child" | yes |
| Michigan | "the mother has initial custody of the minor child" | yes, or until the parents agree in writing before the court |
| Minnesota | "the mother has sole custody" | yes |
| South Carolina | "the custody of an illegitimate child is solely in the natural mother" | yes |
| Wisconsin | "the mother shall have sole legal custody of the child until the court orders otherwise" | yes |
| South Dakota | the mother "is entitled to its custody, services, and earnings" | the section has no word on a signed form |
| Arizona | "the mother is the legal custodian of the child for the purposes of this section" | not counted: the sentence is about the crime of custodial interference |
| Florida | the mother "is entitled to primary residential care and custody" | no: once he has established paternity, both are natural guardians |
| Iowa | the mother "has sole custody of the child unless the court orders otherwise" | not counted: the sentence covers a child whose paternity has not been acknowledged |

Six of the ten count. The page says nothing on the other 40 States.

![The sentences of Massachusetts, Michigan, Minnesota, South Carolina and Wisconsin with the words on the mother's custody marked](CARD_2.png)

## What the signed form does and doesn't do in Ohio

| | |
|---|---|
| It makes him the legal father | "the child is the child of the man who signed the acknowledgment of paternity, as though born to him in lawful wedlock" (section 3111.26) |
| It can put his name on the birth certificate | section 3705.09(F)(2) |
| It makes support his duty | "he assumes a parental duty of support for the child, which may be enforced through a child support order" (the notice that comes with the form) |
| It doesn't give him custody | The same notice: "an unmarried female who gives birth to a child is the sole residential parent and legal custodian of the child until a court issues an order" |
| It lets him go to court | He may ask for custody and for time with the child |

Ohio's paternity website says: "Paternity establishment and custody are two separate issues." Minnesota's law makes its form carry "a notice, in large print," that signing gives no enforceable right to custody or time with the child.

## What he must do and pay

He must file a complaint in the county's court. In Hancock County, Ohio: "The filing fee is $125 for a new complaint and $100 for a new motion." Who can't pay may ask to file without the deposit. A lawyer, and the court costs at the end, are not in that fee.

## The act of December 2026

Substitute Senate Bill 174 replaces Ohio's custody law. The Governor signed it at the end of December 2026. By the Ohio Constitution, a law takes effect at the earliest ninety days after it is filed with the Secretary of State.

| | Law in force on January 1, 2027 | The act |
|---|---|---|
| Custody from birth | mother "sole residential parent and legal custodian" | mother "sole designated parent and legal custodian", until a court acts (section 3109.0424) |
| In court | the two stand "upon an equality" | no preference for "financial status or gender" |
| Time with each parent | | "substantially equal parenting time as the starting point" |
| First filing fee, once he is the legal father | set by each court, $125 in Hancock County | waived |
| First hearing | | within thirty days after the complaint is filed and served, with exceptions |

## How many children

- United States, 2023: 40.0 percent of births were to unmarried women, from birth certificates.
- Ohio, 2023: about 51,180 unmarried women had had a baby in the past 12 months, give or take 5,111. That is 35.2 percent of Ohio's women with a new baby, from a Census Bureau survey.
- For the whole country to 2025, see `figures/babies_born_to_unmarried_mothers_5_percent_in_1960_38_percent_in_2025`.

## What the other side says

- Birth proves who the mother is. Somebody must have custody on the first day.
- Once in court, Ohio's judge must treat the two as equals.
- The mother who is left alone with the child needs no court to be its custodian.

## What speaks against a big reading

- The rule is a starting point. Any of these courts can give the father custody, shared or alone.
- Ten States' laws are no count of the country, and Florida shows that it can be done another way.
- A family that lives together may never feel the rule.
- The mother pays for the gap, too: a father who never goes to court and never pays leaves her with all of the work.

More in `LIMITS.md`.

## Files and how to check

- `tables/`: the ten laws, Ohio's law beside the act of 2026, the births.
- `sources/passages.tsv`: every passage, word for word, with its sha256. `sources/births.tsv`: the numbers.
- `sources.tsv`: every source with its address, the day it was opened and the sha256 of the saved file.
- `python3 build/count.py --check` makes the tables again and stops when one letter or digit has changed.
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. Ohio Revised Code, section 3109.042, "Custody rights of unmarried mother", effective March 23, 2015: https://codes.ohio.gov/ohio-revised-code/section-3109.042
2. Ohio Revised Code, section 3111.26, effective March 22, 2001: https://codes.ohio.gov/ohio-revised-code/section-3111.26
3. Ohio Revised Code, section 3705.09, on birth certificates: https://codes.ohio.gov/ohio-revised-code/section-3705.09
4. Ohio Department of Job and Family Services, "Acknowledgment of Paternity Affidavit", notice and instructions, JFS 07038-H, revision of October 2023: https://www.oh-paternity.com/content/dam/oh-paternity/pdfs/JFS-07038-H.pdf
5. Ohio Department of Job and Family Services, Ohio Paternity Program, "FAQs": https://www.oh-paternity.com/en/faqs
6. Ohio General Assembly, Substitute Senate Bill 174, 136th General Assembly, as enrolled: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/sb174/05_EN/pdf/
7. Peak of Ohio, report on the bills the Governor signed on December 28 and 29, 2026: https://www.peakofohio.com/local-news/governor-dewine-signs-bills-into-law-issues-veto/
8. Ohio Constitution, Article II, section 1c: https://codes.ohio.gov/ohio-constitution/section-2.1c
9. Hancock County, Ohio, Juvenile Court, "Paternity & Custody": https://www.co.hancock.oh.us/187/Paternity-Custody
10. Massachusetts General Laws, chapter 209C, section 10: https://malegislature.gov/Laws/GeneralLaws/PartII/TitleIII/Chapter209C/Section10
11. Michigan Compiled Laws, section 722.1006: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-722-1006
12. Minnesota Statutes 2026, section 257.75: https://www.revisor.mn.gov/statutes/cite/257.75
13. Minnesota Statutes 2026, section 257.541: https://www.revisor.mn.gov/statutes/cite/257.541
14. South Carolina Code of Laws, section 63-17-20: https://www.scstatehouse.gov/code/t63c017.php
15. Wisconsin Statutes, section 767.82(2m): https://docs.legis.wisconsin.gov/statutes/statutes/767/ix/82
16. South Dakota Codified Laws, section 25-5-10: https://sdlegislature.gov/Statutes/25-5-10
17. Arizona Revised Statutes, section 13-1302: https://www.azleg.gov/ars/13/01302.htm
18. Florida Statutes 2026, section 744.301: https://www.flsenate.gov/Laws/Statutes/2026/744.301
19. Iowa Code 2027, section 600B.40: https://www.legis.iowa.gov/docs/code/600B.40.pdf
20. Federal Interagency Forum on Child and Family Statistics, "America's Children", 2025, table FAM1.B: https://www.childstats.gov/americaschildren/tables/fam1b.asp?popup=true
21. U.S. Census Bureau, "Social and Economic Characteristics of Currently Unmarried Women With a Recent Birth: 2023", ACS-62, January 2026: https://www2.census.gov/library/publications/2026/demo/acs-62.pdf
