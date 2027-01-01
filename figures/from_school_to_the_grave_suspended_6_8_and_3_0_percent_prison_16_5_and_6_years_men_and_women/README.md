# From school to the grave: four official numbers on which America's men came off worse

**Boys were suspended from public school more than twice as often as girls (6.8 and 3.0 percent, 2017-18). In juvenile lockups 6.1 percent of boys and 2.9 percent of girls reported sexual misconduct by staff (2018). Husbands sent to prison for killing their wives got 16.5 years on average, and wives who killed their husbands got 6 (cases closed in 1988, the 75 largest counties). At the death rates of 2024, 19 of 100 American boys and 12 of 100 girls don't reach 65.** The four numbers stand side by side. No paper here joins them or gives them one cause.

![Four pairs of bars, boys and men against girls and women: suspended from school 6.8 and 3.0 percent, reported sexual misconduct by staff in juvenile lockups 6.1 and 2.9 percent, average prison sentence for killing a spouse 16.5 and 6 years, of 100 born how many miss 65, 19 and 12](CARD.png)

[Both cards in words](ALT.txt) · [What speaks against it](LIMITS.md)

## The four numbers of the card

| What | Year | Boys and men | Girls and women |
|---|---|---:|---:|
| Suspended from public school | 2017-18 | 6.8% | 3.0% |
| Reported sexual misconduct by staff in juvenile lockups | 2018 | 6.1% | 2.9% |
| Average prison sentence for killing a spouse | 1988 | 16.5 years | 6 years |
| Of 100 born, how many miss 65 | 2024 | 19 | 12 |

## The other numbers of the post

| What | Year | Boys and men | Girls and women |
|---|---|---:|---:|
| Suspended from public school, pupils | 2017-18 | 1,771,161 | 739,758 |
| The same, dead spouse had not attacked or threatened the other | 1988 | 17 | 7 |
| Defendant had been arrested or convicted before | 1988 | 70 | 27 |
| Life expectancy at birth, United States | 2023 | 76.864 | 81.849 |
| Life expectancy at birth, Iceland | 2023 | 80.981 | 84.506 |
| United States, the UN's score for health | 2023 | 0.9133 | 0.9131 |
| Iceland, the UN's score for health | 2023 | 0.9766 | 0.9539 |

Suspended means suspended out of school at least once in the school year. The prison sentences leave out life and death sentences. The UN's score is worked out here from the UN's own scales and ages.

## What it means in plain words

![The sentence on a South Carolina court form of 2008, with the words on the father's ability to pay marked](CARD_2.png)

**A father and a form, 2008.** A South Carolina judge sentenced a father to twelve months in jail for being $5,728.76 behind on child support. The court's form had this sentence: "Defendant (was) (was not) gainfully employed and/or (had) (did not have) the ability to make these support payments when due." The judge marked neither choice. In 2011 the Supreme Court ruled that jailing him under these circumstances violated the Due Process Clause. He had finished the sentence in 2009.

**School, 2017-18.** Public schools suspended 1,771,161 boys and 739,758 girls out of school at least once. The federal table splits them by sex, race and disability. It doesn't give what they had done.

**Lockup, 2018.** The Justice Department asked 6,049 young people in juvenile facilities. About 1 in 16 boys and 1 in 34 girls reported sexual misconduct by staff. The department's paper of March 2026 lists three rounds of this survey, the last one in 2018, and no activity on it in 2025. Adults in prison were asked again in 2023-24.

**A child of his own, Ohio.** The law: "An unmarried female who gives birth to a child is the sole residential parent and legal custodian of the child until a court of competent jurisdiction issues an order" that names somebody else. For the man who signed the form: "Once the acknowledgment becomes final the man who signed the acknowledgment of paternity assumes the parental duty of support." The custody law that Ohio passed in December 2026 keeps the mother's custody at birth in a new section, 3109.0424. In court, mother and father stand "upon an equality".

**Killing a spouse, 1988.** Where the dead spouse hadn't attacked or threatened the other, husbands got 17 years on average and wives 7. The report's heading: "No explanation for why State prison sentences were, on average, 10 years shorter for wife defendants than husband defendants".

**The grave.** In 2023 life expectancy was 76.9 years for American men and 81.8 for women. The United Nations' Gender Development Index sets its scale for length of life five years lower for men, for "the average five-year biological advantage that women have over men". On that scale American men score 0.9133 and women 0.9131. In Iceland the gap is 3.5 years.

## What the other side says

- **School:** the schools may have had good reason for each suspension. The table gives no reasons.
- **Ohio:** somebody must have custody on the first day, and the judge has to treat both parents as equals. The new act starts from roughly equal time with both parents, and it can't take effect before late March 2027.
- **Courts:** 70 percent of the husbands and 27 percent of the wives had been arrested or convicted before, and more of the wives were convicted of manslaughter (64 against 46 percent). The report says that other differences might explain the ten years.
- **The UN** says that women live longer by nature. In its whole index, income and schooling included, women score lower than men in most countries.

## What speaks against a big reading

- **The four were picked for one story.** They are no count of all official numbers, and on others girls and women fare worse. In the same lockup survey, girls were victimized by other young people more often (4.7 against 1.6 percent).
- **The years differ,** from 1988 to 2024, and so do the places.
- **The newest school number is smaller:** in 2020-21, when many schools taught at home, it was 1.94 percent of boys and 0.83 percent of girls. Boys were again more than twice as often suspended.
- **"Man up" is the opinion of this page's author,** and so is the card's title.

All of it: [LIMITS.md](LIMITS.md).

## Files and how to check

- `tables/`: the numbers of the card, the other numbers, the UN's score step by step.
- `sources/rows.tsv` and `sources/passages.tsv`: the numbers and the sentences taken from the papers, each with its place.
- `sources.tsv`: every paper with its address, the day it was opened and the sha256 of the file.
- `python3 -B build/count.py --check` counts again and stops when one digit has changed.
- `python3 -B build/draw.py` draws both cards (needs Pillow).

## Sources

1. Supreme Court of the United States, "Turner v. Rogers", June 20, 2011: https://www.law.cornell.edu/supct/html/10-10.ZO.html
2. National Center for Education Statistics, Digest 2022, tables 233.27 and 233.28: https://nces.ed.gov/programs/digest/d22/tables/dt22_233.27.asp and https://nces.ed.gov/programs/digest/d22/tables/dt22_233.28.asp
3. Bureau of Justice Statistics, "Sexual Victimization Reported by Youth in Juvenile Facilities, 2018", December 2019, table 2: https://bjs.ojp.gov/content/pub/pdf/svryjf18.pdf
4. Bureau of Justice Statistics, "PREA Data Collection Activities, 2025", March 2026: https://bjs.ojp.gov/document/pdca25.pdf
5. Ohio Revised Code, sections 3111.26 and 3109.042: https://codes.ohio.gov/ohio-revised-code/section-3111.26 and https://codes.ohio.gov/ohio-revised-code/section-3109.042
6. Ohio General Assembly, Substitute Senate Bill 174, enrolled act, December 2026, pp. 86-87: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/sb174/05_EN/pdf/
7. Bureau of Justice Statistics, "Spouse Murder Defendants in Large Urban Counties", September 1995: https://bjs.ojp.gov/content/pub/pdf/spousmur.pdf
8. United Nations Development Programme, Human Development Report 2025, table 4 and technical notes: https://hdr.undp.org/sites/default/files/2025_HDR/HDR25_Statistical_Annex_GDI_Table.xlsx and https://hdr.undp.org/sites/default/files/2025_HDR/hdr2025_technical_notes.pdf
9. World Bank, survival to age 65, male and female, December 16, 2026: https://api.worldbank.org/v2/country/all/indicator/SP.DYN.TO65.MA.ZS?format=json&per_page=20000 and https://api.worldbank.org/v2/country/all/indicator/SP.DYN.TO65.FE.ZS?format=json&per_page=20000
