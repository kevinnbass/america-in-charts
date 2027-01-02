# Six laws and rulings that had made up their mind about a man

**Michigan's penal code, as shown on January 1, 2027, makes it a felony for "any man" to seduce an unmarried woman: up to 5 years in prison or a fine of up to $2,500. In 1996 a California court ruled that a boy of 15, a victim of statutory rape, was liable for child support. In 2008 Kansas's highest court let an adoption stand, 4 to 3, though the father "may be blameless". In 2017 Europe's human rights court accepted, 10 to 7, that Russia has life in prison for men and forbids it for women.**

That the law has a soft spot for women and a blind spot for men is an opinion. Below is what it rests on.

![Michigan Penal Code, section 750.532: any man who shall seduce and debauch any unmarried woman shall be guilty of a felony. 5 years in prison is the most](CARD.png)

![Article 57 of Russia's Criminal Code: life imprisonment may not be imposed on women. Europe's human rights court let it stand in 2017, 10 to 7](CARD_2.png)

## The six

| Where | Year | Who stood there | What the law or the court did |
|---|---|---|---|
| Michigan | in force since September 18, 1931; shown January 1, 2027 | a man who seduces an unmarried woman | a felony: up to 5 years in prison or a fine of up to $2,500; the case must begin within 1 year |
| California | 1996 | a boy of 15, seduced by a woman of 34 | liable for child support; the order to pay was left for later. The woman was convicted |
| Kansas | 2008 | a father who was told a lie about an abortion and learned the truth when the baby was 6 months old | the adoption stands, 4 to 3 |
| Florida | statutes of 2026 | a father who isn't married to the mother | having had sex counts as having been warned of a pregnancy and an adoption |
| Spain | 2008 | a man who hits his wife, a wife who hits her husband | prison from 6 months in the first case, from 3 months in the second, each up to 1 year; or community service in both |
| Russia | edition of December 28, 2026; ruling of 2017 | offenders who can get life in prison | not women, not people under 18 at the crime, not men of 65 or older at the verdict; no violation, 10 to 7 |

Every number with its exact words: `tables/2_every_number_and_its_words.tsv`.

## What it means in plain words

- **Michigan.** The section names one sex for the one who seduces and the other for the one who is seduced. A woman who seduces a man isn't in it.
- **California.** The court opens with "Victims have rights. Here, the victim also has responsibilities." Its reason is the child: by California law every child has a right to support from both parents.
- **Kansas.** The court's reason is the "permanency and stability of the adoption".
- **Florida.** An unmarried father "is deemed to be on notice" because of the sexual relationship. If the mother doesn't name him by the day she signs, not having been told is no defense.
- **Spain.** The court pointed to the very high numbers of serious crimes against women by a partner or an ex, and to the greater wrong of an attack in a setting of deep inequality.
- **Russia.** The court pointed to the protection of women from violence and abuse in prison and to pregnancy and motherhood. Exemptions like Russia's are, in its words, "all things considered, social progress in penological matters".

In each ruling the state had a reason, and the reason was enough.

## What the other side says

- **The child did nothing wrong.** The California court wrote that every child has a right to support from both parents.
- **The baby in Kansas had a home.** The adoptive parents acted in good faith. The father had doubted the story for months, and the court said that the truth could have been found with little effort.
- **Florida's rule is a duty to speak up.** The section says that a father "has a duty to protect his own rights and interest", and the chapter still gives him notice in the cases that it lists.
- **Spain's court:** what counts isn't sex in itself, it's the special harm of these attacks.
- **Russia called it "positive inequality"**, made for groups in a weaker position.

## What speaks against a big reading

- **Six examples, picked and not counted.** They don't show how the law treats men on the whole. Other laws have bound women.
- **Men commit most violent crime and get most of the prison years.** Nothing here says otherwise.
- **Michigan's law is from another century.** The legislature's page says that it is in force. It gives no number of cases.
- **California's court didn't see only a victim.** It also wrote that the boy was "not an innocent victim", because the two had agreed to it, and it set no payment.
- **Spain's higher term also covers attacks on especially vulnerable people in the home**, a judge may go one degree lower in either case, and four judges wrote against the ruling.
- **Russia spares the young and the old, too.** As of November 1, 2011, it named 1,802 people sentenced to life, and they are in prison for the gravest crimes. In 2017 Albania, Azerbaijan and Moldova had such a ban for women as well.

More in `LIMITS.md`.

## Sources

1. Michigan Legislature, Michigan Penal Code, section 750.532: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-750-532
2. California Court of Appeal, County of San Luis Obispo v. Nathaniel J., 50 Cal. App. 4th 842, November 4, 1996: https://www.courtlistener.com/opinion/2292581/county-of-san-luis-obispo-v-nathaniel-j/
3. Kansas Supreme Court, In re Adoption of A.A.T., 287 Kan. 590, December 12, 2008: https://www.courtlistener.com/opinion/2514340/in-re-the-adoption-of-aat/
4. Florida Senate, 2026 Florida Statutes, section 63.088(1): https://www.flsenate.gov/Laws/Statutes/2026/63.088
5. Constitutional Court of Spain, Judgment 59/2008, May 14, 2008: https://hj.tribunalconstitucional.es/en/Resolucion/Show/6291
6. Criminal Code of the Russian Federation, Article 57, edition of December 28, 2026: https://www.consultant.ru/document/cons_doc_LAW_10699/74d65340228d64cd6c19a51708f37d4294824ebb/
7. European Court of Human Rights, Grand Chamber, Khamtokhu and Aksenchik v. Russia, January 24, 2017: https://hudoc.echr.coe.int/app/conversion/docx/pdf?library=ECHR&id=001-170663&filename=CASE+OF+KHAMTOKHU+AND+AKSENCHIK+v.+RUSSIA.pdf&logEvent=False
8. Noticias Juridicas, a Spanish law publisher, Criminal Code, Article 153: https://noticias.juridicas.com/base_datos/Penal/lo10-1995.l2t3.html

## How to check

- `python3 build/count.py --check` makes both tables again and stops on a changed digit. With `mi=FILE`, `ca=FILE` and so on it also looks up each passage in a text that you saved yourself.
- `python3 build/draw.py` draws both cards (needs Pillow).
- `sources/passages.tsv` has the 36 passages, `sources.tsv` the addresses and sums.
