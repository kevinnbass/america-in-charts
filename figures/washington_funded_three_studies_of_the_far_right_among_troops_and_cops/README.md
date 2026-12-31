# Washington funded three studies of the far right among troops and cops

![The Pentagon and Homeland Security awarded $649,478 for them. Panel 1, three titles cut out of the spending records. The veterans, Air Force, $99,838: right wing extremist organization propaganda, individuals with military service. The troops, Navy, $175,000: comparing far right and jihadi 'insider threats' within the US military. The cops, Homeland Security, $374,640: insider threats in US law enforcement, far-right groups. Panel 2, the plan of the police study: survey 2,000 law enforcement agencies, ask about social media policies, survey officers in six agencies, training materials. Panel 3, grants of the two departments that name a side since 2008: the far right 4, the far left 0. Panel 4, two Justice Department awards: $1,126,189, first signed in 2020, for a study of five far-right terrorist groups, and $506,497, signed in 2022, for a study of left-wing and environmental attacks. Foot: all three studies came after January 6; all sums are awards.](CARD.png)

The Pentagon and Homeland Security awarded $649,478 for three studies of the far right among veterans, troops and cops. No grant of the two departments in the spending records since 2008 names the far left.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

**A second card, year by year:**

![The far right among veterans, troops and cops: $649,478. Grants naming the far left: 0. Two rows of bars to one scale, Pentagon and Homeland Security grants, in full in the year they were signed, 2008 to 2026. To study the far right among veterans, troops and cops: $374,640 in 2021 and $274,838 in 2022, zero in every other year. That name the far left, on any subject: zero in every year. Below, the three awards: cops, Homeland Security, 2021, $374,640; troops, Navy, 2022, $175,000; veterans, Air Force, 2022, $99,838. Foot: awards, not payments; $170,856 of the $649,478 was added in 2023 and 2024; Justice also awarded $506,497 for a study of left-wing and environmental attacks in 2022. Titles and sums: USAspending.](CARD__v2.png)

[That card in words](ALT_V2.txt) · [every sum by its day](tables/money_by_day.tsv). Each bar holds the grants signed in that year with their full sum. $170,856 of the $649,478 was added after the year of signing: $75,000 to the Navy's grant on February 21, 2023, and $95,856 to the police study on April 17, 2024. The lower row counts the descriptions of all grants of the two departments, on any subject. The upper row holds only the three on veterans, troops and cops; the fourth grant that names the far right, on online ads, isn't in it. To draw it again: `python3 -IB build/card_v2/draw.py OUT.png`.

## The three grants

| About | Awarded by | Awarded to | Award | Signed | Awarded | Title |
| --- | --- | --- | --- | --- | ---: | --- |
| veterans | Air Force | University of Chicago | [FA95502210256](https://www.usaspending.gov/award/ASST_NON_FA95502210256_097) | 2022-04-28 | $99,838 | ASSESSING THE IMPACT OF RIGHT WING EXTREMIST ORGANIZATION PROPAGANDA ON RADICALIZATION AND SUPPORT FOR DOMESTIC POLITICAL VIOLENCE AMONG INDIVIDUALS WITH MILITARY SERVICE |
| troops | Navy | Georgia State University | [N000142212777](https://www.usaspending.gov/award/ASST_NON_N000142212777_097) | 2022-09-23 | $175,000 | ASSESSING THE EXTENT OF RMVE IDEOLOGICAL AND OPERATIONAL PRESENCE WITHIN THE US MILITARY: COMPARING FAR RIGHT AND JIHADI 'INSIDER THREATS' |
| cops | Homeland Security | University of Massachusetts Lowell | [21STFRG00018](https://www.usaspending.gov/award/ASST_NON_21STFRG00018_070) | 2021-09-28 | $374,640 | INSIDER THREATS IN US LAW ENFORCEMENT: ASSESSING THE PERSONAL AND ENVIRONMENTAL RISK FACTORS FROM WHITE SUPREMACIST AND FAR-RIGHT GROUPS |
| all three | | | | | $649,478 | |

[The table](tables/the_three_grants.tsv). The Air Force signed a first version of its grant, [FA95502110328](https://www.usaspending.gov/award/ASST_NON_FA95502110328_097), on June 28, 2021. It stands at $0 today. The [record of the article](https://api.openalex.org/works/doi:10.1177/00220027241267216) of 2024 names that first number.

## The veterans

The [summary of the article](https://cpost.uchicago.edu/publications/understanding_the_impact_of_military_service_on_support_for_insurrection_in_the_united_states/) opens with a question:

> Why do some individuals with military experience support the insurrection of January 6?

Its result:

> Our analysis finds veterans nearly twice as likely to hold high insurrectionist sentiments than non-veterans

## The cops

The [university's own story](https://www.uml.edu/News/stories/2022/Terrorism-Grants.aspx) of March 10, 2022 tells the plan. The study is about

> law enforcement officers who join militant far-right, white supremacist and anti-government groups

> the team will survey 2,000 law enforcement agencies about their policies and practices involving membership in extremist groups

One of the questions, in the words of the professor who leads it:

> Do they have policies about what can be posted on social media?

Then come the officers, in six agencies:

> in-depth surveys of individual officers in three agencies at high risk of having members join extremist groups as well as officers at three low-risk agencies

Between this grant and a military one, the story says, one of the professors

> expects to find hundreds of police and current and former service members who are affiliated with extremist groups

And the use:

> They hope to continue working with DHS to integrate their findings into training materials

## Which grants name a side

[The table](tables/grants_that_name_a_side.tsv), with the Justice Department's for comparison.

| Department | Side | About | Award | Signed | Awarded | Where it names the side |
| --- | --- | --- | --- | --- | ---: | --- |
| Pentagon | far right | veterans | [FA95502210256](https://www.usaspending.gov/award/ASST_NON_FA95502210256_097) | 2022-04-28 | $99,838 | in the title |
| Pentagon | far right | troops | [N000142212777](https://www.usaspending.gov/award/ASST_NON_N000142212777_097) | 2022-09-23 | $175,000 | in the title |
| Homeland Security | far right | cops | [21STFRG00018](https://www.usaspending.gov/award/ASST_NON_21STFRG00018_070) | 2021-09-28 | $374,640 | in the title |
| Homeland Security | far right | online ads | [23STFRG00022](https://www.usaspending.gov/award/ASST_NON_23STFRG00022_070) | 2024-02-20 | $1,288,000 | in the description, as an earlier use; the project is about anti-government extremists |
| Pentagon | far right | veterans | [FA95502110328](https://www.usaspending.gov/award/ASST_NON_FA95502110328_097) | 2021-06-28 | $0 | first version of the grant above, taken back, $0; not counted twice |
| Justice Department | far left | left-wing and environmental attacks | [15PNIJ22GG01120DOMR](https://www.usaspending.gov/award/ASST_NON_15PNIJ22GG01120DOMR_015) | 2022-09-08 | $506,497 | left-wing, in the description |
| Justice Department | far right | five far-right groups | [2020ZACX0003](https://www.usaspending.gov/award/ASST_NON_2020ZACX0003_015) | 2020-08-22 | $1,126,189 | in the title |
| Justice Department | far right | financial crimes | [2009IJCX0006](https://www.usaspending.gov/award/ASST_NON_2009IJCX0006_015) | 2009-09-30 | $20,000 | in the title |

## Every quotation

[The table with planner, document, address, day and saved file](tables/quotations.tsv).

| Who | Document | Exact words | Day |
| --- | --- | --- | --- |
| Air Force, grant to the University of Chicago | [USAspending, award FA95502210256, description](https://www.usaspending.gov/award/ASST_NON_FA95502210256_097) | "ASSESSING THE IMPACT OF RIGHT WING EXTREMIST ORGANIZATION PROPAGANDA ON RADICALIZATION AND SUPPORT FOR DOMESTIC POLITICAL VIOLENCE AMONG INDIVIDUALS WITH MILITARY SERVICE" | 2022-04-28 |
| Navy, grant to Georgia State University | [USAspending, award N000142212777, description](https://www.usaspending.gov/award/ASST_NON_N000142212777_097) | "ASSESSING THE EXTENT OF RMVE IDEOLOGICAL AND OPERATIONAL PRESENCE WITHIN THE US MILITARY: COMPARING FAR RIGHT AND JIHADI 'INSIDER THREATS'" | 2022-09-23 |
| Homeland Security, grant to the University of Massachusetts Lowell | [USAspending, award 21STFRG00018, description](https://www.usaspending.gov/award/ASST_NON_21STFRG00018_070) | "INSIDER THREATS IN US LAW ENFORCEMENT: ASSESSING THE PERSONAL AND ENVIRONMENTAL RISK FACTORS FROM WHITE SUPREMACIST AND FAR-RIGHT GROUPS" | 2021-09-28 |
| University of Chicago, Chicago Project on Security and Threats | [Summary of the article in the Journal of Conflict Resolution](https://cpost.uchicago.edu/publications/understanding_the_impact_of_military_service_on_support_for_insurrection_in_the_united_states/) | "Why do some individuals with military experience support the insurrection of January 6?" | 2024-08 |
| University of Chicago, Chicago Project on Security and Threats | [Summary of the article in the Journal of Conflict Resolution](https://cpost.uchicago.edu/publications/understanding_the_impact_of_military_service_on_support_for_insurrection_in_the_united_states/) | "support for pro-Trump anti-democratic violence (“insurrectionist sentiments”) among US military veterans and a demographically matched sample of non-veterans" | 2024-08 |
| University of Chicago, Chicago Project on Security and Threats | [Summary of the article in the Journal of Conflict Resolution](https://cpost.uchicago.edu/publications/understanding_the_impact_of_military_service_on_support_for_insurrection_in_the_united_states/) | "Our analysis finds veterans nearly twice as likely to hold high insurrectionist sentiments than non-veterans" | 2024-08 |
| University of Chicago, Chicago Project on Security and Threats | [Summary of the article in the Journal of Conflict Resolution](https://cpost.uchicago.edu/publications/understanding_the_impact_of_military_service_on_support_for_insurrection_in_the_united_states/) | "the effect veterancy is not fully explained by veterans being more likely to hold pro-Trump or conspiracy beliefs but is associated with negative military and post-service-related experiences" | 2024-08 |
| University of Massachusetts Lowell, on the police study | [Criminology Faculty Get Grants to Study Domestic Terrorism, Speech Threats](https://www.uml.edu/News/stories/2022/Terrorism-Grants.aspx) | "law enforcement officers who join militant far-right, white supremacist and anti-government groups" | 2022-03-10 |
| University of Massachusetts Lowell, on the police study | [Criminology Faculty Get Grants to Study Domestic Terrorism, Speech Threats](https://www.uml.edu/News/stories/2022/Terrorism-Grants.aspx) | "the team will survey 2,000 law enforcement agencies about their policies and practices involving membership in extremist groups" | 2022-03-10 |
| University of Massachusetts Lowell, on the police study | [Criminology Faculty Get Grants to Study Domestic Terrorism, Speech Threats](https://www.uml.edu/News/stories/2022/Terrorism-Grants.aspx) | "Do they have policies about what can be posted on social media?" | 2022-03-10 |
| University of Massachusetts Lowell, on the police study | [Criminology Faculty Get Grants to Study Domestic Terrorism, Speech Threats](https://www.uml.edu/News/stories/2022/Terrorism-Grants.aspx) | "in-depth surveys of individual officers in three agencies at high risk of having members join extremist groups as well as officers at three low-risk agencies" | 2022-03-10 |
| University of Massachusetts Lowell, on the police study | [Criminology Faculty Get Grants to Study Domestic Terrorism, Speech Threats](https://www.uml.edu/News/stories/2022/Terrorism-Grants.aspx) | "expects to find hundreds of police and current and former service members who are affiliated with extremist groups" | 2022-03-10 |
| University of Massachusetts Lowell, on the police study | [Criminology Faculty Get Grants to Study Domestic Terrorism, Speech Threats](https://www.uml.edu/News/stories/2022/Terrorism-Grants.aspx) | "They hope to continue working with DHS to integrate their findings into training materials" | 2022-03-10 |
| University of Massachusetts Lowell, on the police study | [Criminology Faculty Get Grants to Study Domestic Terrorism, Speech Threats](https://www.uml.edu/News/stories/2022/Terrorism-Grants.aspx) | "Both grants are the result of government agencies increasing their focus on insider threats and domestic terrorism after the storming of the U.S. Capitol on Jan. 6, 2021." | 2022-03-10 |
| University of Massachusetts Lowell, on the police study | [Criminology Faculty Get Grants to Study Domestic Terrorism, Speech Threats](https://www.uml.edu/News/stories/2022/Terrorism-Grants.aspx) | "More than two dozen members of law enforcement and at least as many military veterans were involved, according to arrest and court records." | 2022-03-10 |
| Justice Department, grant to the University of Central Missouri | [USAspending, award 15PNIJ22GG01120DOMR, description](https://www.usaspending.gov/award/ASST_NON_15PNIJ22GG01120DOMR_015) | "THE COMPLETE SPECTRUM OF THE LEFT-WING AND ENVIRONMENTAL MOVEMENT" | 2022-09-08 |
| Justice Department, grant to Development Services Group | [USAspending, award 2020ZACX0003, description](https://www.usaspending.gov/award/ASST_NON_2020ZACX0003_015) | "CHARACTERIZING AND PREVENTING DOMESTIC TERRORISM: A MIXED-METHODS STUDY OF FIVE FAR-RIGHT TERRORIST GROUPS" | 2020-08-22 |
| Justice Department, grant to Michigan State University | [USAspending, award 2020ZACX0001, description](https://www.usaspending.gov/award/ASST_NON_2020ZACX0001_015) | "EXAMINING RADICALIZATION'S RISK AND PROTECTIVE FACTORS: A CASE-CONTROL STUDY OF VIOLENT EXTREMISTS NON-CRIMINAL EXTREMISTS & REGULAR HOMICIDE OFFENDERS" | 2020-08-13 |
| Homeland Security, grant to the Research Triangle Institute | [USAspending, award 23STFRG00022, description](https://www.usaspending.gov/award/ASST_NON_23STFRG00022_070) | "THE REDIRECT METHOD HAS BEENPREVIOUSLY DEPLOYED TO INTERRUPT THE SEARCH FOR VIOLENT FAR-RIGHT AND JIHADIST CONTENT" | 2024-02-20 |
| Homeland Security, grant to the Research Triangle Institute | [USAspending, award 23STFRG00022, description](https://www.usaspending.gov/award/ASST_NON_23STFRG00022_070) | "THIS PROJECT WILL BE DESIGNED TO ADDRESS ANTI-GOVERNMENT AND ANTI-AUTHORITY VIOLENT EXTREMIST (AGAAVE) NARRATIVES" | 2024-02-20 |

## What was counted

[The table with the rule](tables/what_was_counted.tsv).

| What | Number | Rule |
| --- | ---: | --- |
| Dollars awarded for the three studies | 649,478 | the obligated sum of each record, added; awarded, not paid out |
| Paid out so far on the police study | 243,087 | the outlay in the record of award 21STFRG00018 |
| Dollars awarded for the Justice Department's study of extremists of all kinds | 768,264 | the obligated sum in the record of award 2020ZACX0001, signed Aug. 13, 2020; its title names no side, so it stands in neither count |
| Grants of the two departments that name the far right | 4 | search at USAspending itself, Dec. 30, 2026, grants and cooperative agreements of the two departments, fiscal 2008 to 2026, each phrase on its own: far right, far-right, right wing, right-wing, white supremacist; the version of $0 that was taken back is left out |
| Grants of the two departments that name the far left | 0 | search at USAspending itself, Dec. 30, 2026, grants and cooperative agreements of the two departments, fiscal 2008 to 2026, each phrase on its own: far left, far-left, left wing, left-wing, leftist, radical left, extreme left, antifa, anarchist |
| Found under the words for the left, but no politics | 1 | award N000142612507, "USING ANARCHISTIC SCIENCE TO ELUCIDATE AUTOGYRO DESIGN PRINCIPLES", a study of rotor aircraft |
| Control: grants of the two departments with the word radicalization | 10 | search at USAspending itself, Dec. 30, 2026, grants and cooperative agreements of the two departments, fiscal 2008 to 2026, each phrase on its own |
| Awards of the two departments in the bulk files | 442,750 | USAspending bulk files, grants and other assistance, fiscal 2008 to 2022 and 2024, words of the description; a second way to count |
| Of those, naming the far right | 4 | USAspending bulk files, grants and other assistance, fiscal 2008 to 2022 and 2024, words of the description; a second way to count; the version of $0 is left out |
| Of those, naming the far left | 0 | USAspending bulk files, grants and other assistance, fiscal 2008 to 2022 and 2024, words of the description; a second way to count |
| Of those, with the word radicalization, the control | 11 | USAspending bulk files, grants and other assistance, fiscal 2008 to 2022 and 2024, words of the description; a second way to count |

## What speaks against a big reading

1. **The article about veterans measures support for violence, and for one side's only.** By "insurrectionist sentiments" it means "support for pro-Trump anti-democratic violence". That is an opinion given in a survey, not an act. The article also says that the difference "is not fully explained by veterans being more likely to hold pro-Trump or conspiracy beliefs" and is tied to bad experiences in and after the service.
2. **The Justice Department did study the left.** It awarded [$506,497 in 2022](https://www.usaspending.gov/award/ASST_NON_15PNIJ22GG01120DOMR_015) for a study of attacks by people with "a left-wing or environmental ideology". The zero on the card is for the Pentagon and Homeland Security only. The same department awarded [$1,126,189](https://www.usaspending.gov/award/ASST_NON_2020ZACX0003_015) for a study of "five far-right terrorist groups", first signed on August 22, 2020, and [$768,264](https://www.usaspending.gov/award/ASST_NON_2020ZACX0001_015) for a study of extremists of all kinds, signed on August 13, 2020. The title of that one names no side.
3. **It came after January 6.** All three grants were signed after the storming of the Capitol on January 6, 2021. The university says of the police study and a military one: "Both grants are the result of government agencies increasing their focus on insider threats and domestic terrorism after the storming of the U.S. Capitol on Jan. 6, 2021." It goes on: "More than two dozen members of law enforcement and at least as many military veterans were involved, according to arrest and court records."
4. **The studies are about extremists, not about conservatives.** The titles say "extremist organization", "white supremacist" and "insider threats". The police study is about officers who join "militant" groups.
5. **The Navy's study looks at jihadis, too.** It compares two kinds of threat.
6. **The count is of the descriptions in the spending records.** They are often one line long. A full application can say more. Contracts are not in the count.
7. **It's little money.** $649,478 is the sum of three awards, and the bulk files alone list 442,750 awards of the two departments. Awarded isn't the same as paid out: of the $374,640 for the police study, $243,087 is paid out.
8. **The fourth grant on the card isn't a study of the far right.** The $1,288,000 went for a test of online ads against "anti-government and anti-authority" extremists. It says that the method was used before on "violent far-right and jihadist content".

## Check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
python3 -IB build/count.py --check --papers FOLDER
```

Success ends with `count: PASS`. The first command draws the card again and compares every pixel. The last one finds every quotation in its saved document and counts the grants again. [Addresses, days and file hashes](sources.tsv). The three titles on the card are cut out of the award pages at USAspending, opened on December 30, 2026. The marks are ours.

[What this page does not show](LIMITS.md)
