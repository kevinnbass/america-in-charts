# More American men and boys dead of overdoses than people in San Francisco

**From 1999 to 2024, drug overdoses killed 877,716 men and boys in the United States. San Francisco had 826,079 people on July 1, 2025. The law on the federal drug treatment grant to the states uses the words "woman" or "women" 25 times and the words "man" or "men" not once.**

![Deaths of men and boys by year, 1999 to 2024, with women and girls as the thin line](CARD.png)

## The deaths

| Year | Men and boys | Women and girls | All |
|---|---:|---:|---:|
| 1999 | 11,258 | 5,591 | 16,849 |
| 2000 | 11,563 | 5,852 | 17,415 |
| 2001 | 12,658 | 6,736 | 19,394 |
| 2002 | 15,028 | 8,490 | 23,518 |
| 2003 | 16,399 | 9,386 | 25,785 |
| 2004 | 17,120 | 10,304 | 27,424 |
| 2005 | 18,724 | 11,089 | 29,813 |
| 2006 | 21,893 | 12,532 | 34,425 |
| 2007 | 22,298 | 13,712 | 36,010 |
| 2008 | 22,468 | 13,982 | 36,450 |
| 2009 | 22,593 | 14,411 | 37,004 |
| 2010 | 23,006 | 15,323 | 38,329 |
| 2011 | 24,988 | 16,352 | 41,340 |
| 2012 | 25,112 | 16,390 | 41,502 |
| 2013 | 26,799 | 17,183 | 43,982 |
| 2014 | 28,812 | 18,243 | 47,055 |
| 2015 | 32,957 | 19,447 | 52,404 |
| 2016 | 41,558 | 22,074 | 63,632 |
| 2017 | 46,552 | 23,685 | 70,237 |
| 2018 | 44,941 | 22,426 | 67,367 |
| 2019 | 47,881 | 22,749 | 70,630 |
| 2020 | 63,728 | 28,071 | 91,799 |
| 2021 | 74,301 | 32,398 | 106,699 |
| 2022 | 75,814 | 32,127 | 107,941 |
| 2023 | 74,189 | 30,818 | 105,007 |
| 2024 | 55,076 | 24,308 | 79,384 |
| **1999 to 2024** | **877,716** | **453,679** | **1,331,395** |

Men and boys are 65.9 percent of the deaths. In 2022, the worst year for them, 75,814 deaths make one every 6.9 minutes.

## The law

![The law's heading and sentence, with the count of the words](CARD_2.png)

The grant pays states to prevent and treat addiction. Its rules stand in title 42 of the United States Code, sections 300x-21 to 300x-35.

- **Section 300x-22(b), "Allocations regarding women".** For 1993 a state "will expend not less than 5 percent of the grant to increase (relative to fiscal year 1992) the availability of treatment services designed for pregnant women and women with dependent children". The same again for 1994. In every later year it spends "not less than an amount equal to the amount expended by the State for fiscal year 1994".
- **Section 300x-27, "Treatment services for pregnant women".** Each pregnant woman who seeks treatment "is given preference in admissions to treatment facilities receiving funds pursuant to the grant".
- **Section 300x-32.** A state's plan counts pregnant women and women with dependent children among the people who need treatment, beside people who inject drugs, homeless people and people who also have a mental illness.

| Word in sections 300x-21 to 300x-35 | Times |
|---|---:|
| woman | 8 |
| women | 17 |
| man, men, male, males | 0 |
| father, fathers, boy, boys | 0 |

## What happened, in order

- **July 10, 1992.** The ADAMHA Reorganization Act (Public Law 102-321) is signed by George H. W. Bush. Section 202 writes these rules. Section 501(f) of the Public Health Service Act, in the same law, orders the federal agency for addiction and mental health to appoint "an Associate Administrator for Women's Services", with a Coordinating Committee and an Advisory Committee for Women's Services. It names no such official for men.
- **December 29, 2022.** Public Law 117-328, section 1241, "Eliminating Stigmatizing Language Relating to Substance Use", goes through the same rules. In section 300x-22(a) it strikes "substance abuse" and inserts "substance use disorders". The part on women stays as it was. Men aren't added.

## What it means

Two of every three people who die of an overdose are men or boys. The rules for the grant name women with children as a group with a claim of its own. They don't name men as one.

## What the other side says

- The help for mothers has a reason of its own: it also protects the child.
- Men can be treated with the rest of the grant. Most of it is tied to neither sex.
- People who inject drugs have a rule of their own, section 300x-23, and it covers men and women.

## What speaks against a big reading

- The money set aside for women is small: 5 percent of the grant in 1993, 5 percent in 1994, and the amount of 1994 as a floor since then. A state can ask for a waiver.
- That a law doesn't name men doesn't show that men get less treatment. The words of a law don't say who gets treated.
- Deaths have fallen: 55,076 men and boys in 2024, after 74,189 in 2023. In 2025 all overdose deaths together were 69,391.
- 26 years of deaths are set against the people of one city at one moment.

More in `LIMITS.md`.

## How to check

- `python3 build/count.py --check` adds up the deaths and counts the words again, and stops on a change.
- `python3 build/draw.py` draws both cards (needs Pillow).
- `sources/`: the deaths by year, the text of the law, San Francisco's population, the passages of 1992 and 2022. `sources.tsv`: address, day and checksum of each source.

## Sources

1. National Institute on Drug Abuse, counts of the CDC, 1999 to 2023: https://nida.nih.gov/sites/default/files/overdose_data_1999-2023_1.16.25.xlsx
2. National Center for Health Statistics, Data Brief 549, January 2026, for 2024: https://www.cdc.gov/nchs/products/databriefs/db549.htm
3. U.S. Census Bureau, SUB-EST2025, California: https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/cities/totals/sub-est2025_6.csv
4. United States Code, 2024 edition, 42 U.S.C. 300x-21 to 300x-35: https://www.govinfo.gov/content/pkg/USCODE-2024-title42/html/USCODE-2024-title42-chap6A-subchapXVII-partB-subpartii.htm
5. Public Law 102-321: https://www.govinfo.gov/content/pkg/STATUTE-106/pdf/STATUTE-106-Pg323.pdf
6. Public Law 117-328: https://www.govinfo.gov/content/pkg/PLAW-117publ328/html/PLAW-117publ328.htm
7. All overdose deaths in 2025: Psychiatric Times, December 21, 2026, on the CDC's final count: https://www.psychiatrictimes.com/view/us-drug-overdose-death-rate-fell-13-in-2025-according-to-cdc-data
