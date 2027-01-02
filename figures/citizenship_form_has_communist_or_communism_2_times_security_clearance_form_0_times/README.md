# The citizenship form asks about communism. The secrets form doesn't

**Form N-400, the application for American citizenship, has the words "Communist" or "communism" 2 times in 26 pages. Standard Form 86, the questionnaire for people who get access to America's secrets, has them 0 times in 136 pages.** Form N-400 is the edition of January 30, 2026, published on December 17, 2026. Standard Form 86 is the revision of November 2016, the edition on the website of the Office of Personnel Management on January 1, 2027.

![Form N-400 asks about "any Communist or totalitarian party" and has the words 2 times; Standard Form 86 asks about "violence or force to overthrow" and has them 0 times](CARD.png)

## Every number

Count of word stems in the whole text of each form. "communis" catches Communist, Communists and communism.

| form | pages of the PDF | communis | totalitarian | overthrow | terroris |
|---|---|---|---|---|---|
| Form N-400, edition 01/30/26 | 26 | 2 | 2 | 1 | 0 |
| Standard Form 86, revised November 2016 | 136 | 0 | 0 | 6 | 18 |
| Standard Form 86, revised September 1995 | 13 | 0 | 0 | 2 | 0 |

## What each form asks

- **Citizenship, question 5.a, page 18:** "Been a member of, involved in, or in any way associated with any Communist or totalitarian party anywhere in the world?" Question 5.b asks about groups that advocated "World communism".
- **Secrets, question 29.4, page 127:** "Have you EVER been a member of an organization dedicated to the use of violence or force to overthrow the United States Government, and which engaged in activities to that end with an awareness of the organization's dedication to that end or with the specific intent to further such activities?" Questions 29.1 to 29.7 also cover terrorism, advocating the overthrow of the government by force, and acts of force against other people's rights.

## How the word went away

![A federal job application of the 1960s, and the Senate hearing of February 9, 1978](CARD_2.png)

| year | what happened | source |
|---|---|---|
| 1967 | A federal judge in California ruled that a man who wanted to be a postal clerk didn't have to answer if he had ever been a member of the Communist Party. | Soltar v. Postmaster General |
| 1978 | The head of the Civil Service Commission confirmed to the Senate on February 9 that such questions could no longer be asked even of applicants for sensitive positions. His colleague said that the questions on Standard Form 86 were, as worded, unconstitutional in the opinion of the Commission's General Counsel. | Senate hearing, pages 215 to 219 |
| 1992 | On April 15 a federal judge in Washington blocked four questions on the Pentagon's Form DD 398-2. Question 21 asked about the Communist Party and about nearly all other organizations. | NFFE v. Greenberg |
| 1993 | The appeals court lifted the block on the other three questions. The two sides had settled over question 21. | the same case on appeal |
| 1996 | Standard Form 86 took the place of the Pentagon's forms on January 1. | AFGE v. HUD |

## What happened to two people

- **A man in Illinois** wrote in 2005 that he had never been a member of the Communist Party, and he said so again under oath in 2006 and 2008. He had been a member of the Chinese Communist Party from 1987 to 1997. In the joint motion of May 29, 2018 he agreed that his citizenship be revoked. He had also hidden a second name, and crimes for which he hadn't been arrested.
- **Theresa Squillacote** was a lawyer for the Defense Department from 1991 and held a Secret clearance. The Fourth Circuit's ruling describes her work with East Germany's foreign intelligence service, which began between 1979 and 1981. On January 5, 1997 she gave four classified documents to an FBI agent who posed as a South African intelligence officer. Her convictions were affirmed on August 11, 2000. The ruling doesn't say what her security form asked, and it doesn't call her a member of a Communist party.

## What the other side says

- **Membership alone is protected.** Courts held in 1967, 1973 and 1976 that the government may not turn an American away from an ordinary job for refusing to answer a bare question about the Communist Party. The Supreme Court wrote in 1988 that no one has a "right" to a security clearance.
- **Citizens and applicants for citizenship aren't in the same place.** Congress bars recent members of a Communist party from naturalization, with exceptions (8 U.S.C. 1424).
- **The form asks the same thing in other words.** It asks about groups that want to overthrow the government by force, and it has long sections on foreign contacts, foreign travel and foreign business.
- **A form isn't the whole check.** Investigators also look at records and talk to people.

## What speaks against a big reading

The count shows which words a form prints. It doesn't show that anybody in a Communist party holds a clearance. A spy may lie on any form.

More in `LIMITS.md`.

## How to check

- `python3 build/count.py --check` counts again and stops on one changed digit.
- `python3 build/draw.py` draws both cards (needs Pillow).
- Or open both PDFs and search them for "communis".

## Sources

1. USCIS, Form N-400: https://www.uscis.gov/sites/default/files/document/forms/n-400.pdf and its notice: https://www.uscis.gov/n-400
2. OPM, Standard Form 86: https://www.opm.gov/forms/pdf_fill/sf86.pdf ; the revision of September 1995: https://www.wrc.noaa.gov/wrso/forms/sf0086.pdf
3. OPM on renewing Standard Form 86 without change, November 12, 2026: https://www.govinfo.gov/content/pkg/FR-2026-11-12/html/2026-23044.htm
4. Joint motion, No. 1:17-cv-07456, May 29, 2018: https://www.govinfo.gov/content/pkg/USCOURTS-ilnd-1_17-cv-07456/pdf/USCOURTS-ilnd-1_17-cv-07456-0.pdf
5. 8 U.S.C. 1424: https://www.govinfo.gov/content/pkg/USCODE-2024-title8/html/USCODE-2024-title8-chap12-subchapIII-partII-sec1424.htm ; USCIS Policy Manual: https://www.uscis.gov/policy-manual/volume-12-part-d-chapter-7
6. Soltar v. Postmaster General, 277 F. Supp. 579 (1967): https://www.courtlistener.com/opinion/8778498/soltar-v-postmaster-general/
7. Senate hearing, February 9, 1978: https://www.govinfo.gov/content/pkg/CHRG-95shrg26358p4/pdf/CHRG-95shrg26358p4.pdf
8. NFFE v. Greenberg, 789 F. Supp. 430 (1992): https://www.courtlistener.com/opinion/1641763/national-federation-of-federal-employees-v-greenberg/ ; on appeal, 983 F.2d 286 (1993): https://www.courtlistener.com/opinion/597782/national-federation-of-federal-employees-v-paul-greenberg-major-general/
9. AFGE v. HUD, 118 F.3d 786 (1997): https://www.courtlistener.com/opinion/743575/american-federation-of-government-employeesafl-cio-v-department-of-housing/
10. United States v. Squillacote, 221 F.3d 542 (2000): https://www.courtlistener.com/opinion/769763/united-states-v-theresa-marie-squillacote/
11. Defense Department briefing, October 7, 1997: https://irp.fas.org/news/1997/t10071997_t1007asd.html
12. Department of the Navy v. Egan, 484 U.S. 518 (1988): https://www.govinfo.gov/content/pkg/USREPORTS-484/pdf/USREPORTS-484-518.pdf
13. The rulings on hospital residents: Cummings v. Hampton, 485 F.2d 1153 (1973); Shapiro v. Roudebush, 413 F. Supp. 1177 (1976): https://www.courtlistener.com/opinion/1661131/shapiro-v-roudebush/

The fonts are Inter and Newsreader, both under the SIL Open Font License, in `build/fonts`.
