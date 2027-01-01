# Four federal rules in force in 2027 that ask if you are a man or a woman

**Four rules of the United States, all in force on January 1, 2027, name one sex in their own words. The head of the Labor Department's Women's Bureau must be "a woman" (1920). Most health plans must pay in full for a woman's sterilization and needn't pay for a man's vasectomy. In adult prisons and jails guards of the other sex may not pat down "female inmates", and men are left out of the ban (2012). An unmarried American father must promise support in writing before his child born abroad is a citizen through him, and an American mother needn't (1986).**

![Four sentences of federal law with the words that name one sex marked: a woman; sterilization surgery for men; of female inmates; the father](CARD.png)

| Since | The rule | Its own words | The other sex | Where |
|---|---|---|---|---|
| 1920 | Who may run the Women's Bureau | "The Women's Bureau shall be in charge of a director, a woman, to be appointed by the President." | No man may hold the post | 29 U.S.C. 12 |
| 2010 | Whose sterilization most health plans must pay for in full | The law: "with respect to women, such additional preventive care and screenings". The guideline it points to: "Sterilization surgery for women", and in the footnote "with the exception of sterilization surgery for men" | HealthCare.gov: "Plans aren't required to cover [...] services for male reproductive capacity, like vasectomies." | 42 U.S.C. 300gg-13(a)(4); Federal Register, January 12, 2022, page 1764 |
| 2012 | Who may not be patted down by guards of the other sex | "the facility shall not permit cross-gender pat-down searches of female inmates, absent exigent circumstances." | The Justice Department in 2012: the standard "does not prohibit such searches of male inmates" | 28 CFR 115.15(b) |
| 1986 | Who must promise money before a child born abroad out of wedlock is a citizen through them | "the father (unless deceased) has agreed in writing to provide financial support for the person until the person reaches the age of 18 years" | Paragraph (c), on the mother, has no such promise | 8 U.S.C. 1409(a)(3) and (c) |

The years are those of the law or rule that first had the words: the Act of June 5, 1920; the Affordable Care Act of 2010, whose list of contraceptives is quoted here from the notice of 2022; the prison standards of June 20, 2012; the immigration amendments of 1986.

## In force on January 1, 2027

- **The three statutes** stand in the House of Representatives' own edition of the U.S. Code, which is current through Public Law 119-162 of December 17, 2026, except for Public Law 119-155. The House's table of sections changed by the laws of 2026, which does take in Public Law 119-155, lists none of the three.
- **The prison rule** last changed on December 29, 2016, by the eCFR's list of versions, complete to December 30, 2026. On December 3, 2026, the Justice Department proposed new wording: "the facility shall not permit cross-sex pat-down searches of female inmates, absent exigent circumstances." The word "gender" becomes "sex", and men stay left out. Comments close on January 4, 2027.
- **The list for health plans**: HealthCare.gov still says that plans needn't cover vasectomies.

## What it means in plain words

![The sentence on the head of the Women's Bureau: the words on the Senate's approval are struck through, the words "a woman" are marked](CARD_2.png)

**The Women's Bureau.** On August 10, 2012, Congress changed this one sentence. It took out ", by and with the advice and consent of the Senate", and "a woman" stayed.

**Sterilization.** The law makes most health plans cover, without a copay or deductible, what a government guideline lists for women. Sterilization for women is the first item in the guideline's list of contraceptives. The footnote takes sterilization for men out.

**Pat-downs.** The Justice Department wrote in 2012: "A thorough pat-down search requires staff to engage in intimate touching of the inmate's clothed body, including the breasts, buttocks, and genital regions."

| Share of prison inmates who reported sexual victimization by staff | Men | Women |
|---|---|---|
| 2011-12 | 2.4% | 2.3% |
| 2023-24 | 2.2% | 2.3% |

**The child born abroad.** The State Department's manual says: "A father who refuses to provide such a commitment before the child turns 18 prevents his child from acquiring U.S. citizenship." The proof that he is the father is a separate condition, paragraph (a)(1): "a blood relationship between the person and the father is established by clear and convincing evidence".

## What the other side says

- **The Women's Bureau** is one small office, made for working women in 1920.
- **Sterilization.** Women carry the pregnancy. The footnote says that men's surgery is "beyond the scope" of an initiative on women's preventive services. Plans are free to pay for vasectomies.
- **Pat-downs.** The Justice Department gave its reasons in 2012. Women in prison had far more often been sexually abused before: 42 percent of women and 6 percent of men in State prisons in a survey of 2004. Of the women who were abused by staff in prison, 71.8 percent named only men. From 2001 to 2008 the federal Bureau of Prisons had 325 allegations of criminal sexual abuse by women against male staff and 382 by men against female staff, but women were under 7 percent of its prisoners, so for each prisoner the women's risk was far higher. State agencies said that a ban for male inmates would be difficult.
- **The child born abroad.** In 2001, in Nguyen v. INS, the Supreme Court upheld another condition for fathers, paragraph (a)(4), because birth itself proves who the mother is. On the written promise it said: "We need not discuss § 1409(a)(3), however."

## What speaks against a big reading

- These are four rules picked because they name a sex. They are no count of all federal rules, and other rules name men or women to other ends.
- **Women fare worse in the same papers.** In the survey of 2023-24, 4.1 percent of women and 2.2 percent of men in prison reported sexual victimization by another inmate. Of the women victimized by staff, 69.8 percent named only male staff in the latest incident and 16.5 percent only female staff. Of the men it was 47.7 and 44.7 percent.
- Strip searches by the other sex are banned for men and women alike. In juvenile facilities the pat-down ban covers boys and girls.
- An American mother has a condition of her own: she must have lived in America before the birth.

More in `LIMITS.md`.

## Files and how to check

- `tables/four_rules.tsv`: the four rules, their words, the words that carry them, the address.
- `sources/passages.tsv`: every passage quoted from the laws and papers, with its sha256. `sources/survey_prison_rows_by_sex.tsv`: the rows by sex of the prison survey, 2011-12 and 2023-24.
- `sources.tsv`: every source with its address, the day it was opened and the sha256 of the saved file.
- `python3 build/count.py --check` makes the table again and stops when one letter or digit has changed.
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. U.S. Code, title 29, section 12: https://uscode.house.gov/us/usc/t29/s12/
2. U.S. Code, title 42, section 300gg-13: https://uscode.house.gov/us/usc/t42/s300gg-13/
3. Health Resources and Services Administration, Federal Register, January 12, 2022, page 1764: https://www.govinfo.gov/content/pkg/FR-2022-01-12/pdf/2022-00465.pdf
4. HealthCare.gov, "Birth control benefits": https://www.healthcare.gov/coverage/birth-control-benefits/
5. Code of Federal Regulations, title 28, section 115.15, edition of July 1, 2025: https://www.govinfo.gov/content/pkg/CFR-2025-title28-vol2/pdf/CFR-2025-title28-vol2-sec115-15.pdf
6. Department of Justice, final rule, June 20, 2012, pages 37131 to 37134: https://www.govinfo.gov/content/pkg/FR-2012-06-20/html/2012-12427.htm
7. Department of Justice, proposed rule, December 3, 2026, page 77804: https://www.govinfo.gov/content/pkg/FR-2026-12-03/pdf/2026-24581.pdf
8. Bureau of Justice Statistics, "Characteristics of Sexual Victimization in Prisons Reported by Inmates, 2023-24 - Statistical Tables", October 2026, tables 1.1, 1.4 and 2.6, pages 7, 10 and 24: https://bjs.ojp.gov/document/csvpri2324st.pdf
9. U.S. Code, title 8, section 1409: https://uscode.house.gov/us/usc/t8/s1409/
10. Department of State, Foreign Affairs Manual, 8 FAM 301.7: http://fam.state.gov/FAM/08FAM/08FAM030107.html
11. Supreme Court, Nguyen v. INS, 533 U.S. 53 (2001): https://www.law.cornell.edu/supct/html/99-2071.ZO.html
12. Supreme Court, Sessions v. Morales-Santana (2017): https://www.supremecourt.gov/opinions/16pdf/15-1191_2a34.pdf
13. House Office of the Law Revision Counsel, sections changed by the laws of 2026: https://uscode.house.gov/classification/tbl119cd_2nd.html
