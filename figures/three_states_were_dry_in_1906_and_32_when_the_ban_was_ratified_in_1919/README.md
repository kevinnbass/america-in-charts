# Three states were dry in 1906, and 32 when the ban was ratified in 1919

**In 1906 three American states had a law against alcohol for the whole state. Twelve years later 32 had one, and on January 16, 1919, the ban went into the Constitution for all 48. The machine behind it was the Anti-Saloon League, a pressure group founded in Ohio in 1893. The ban was repealed on December 5, 1933.**

![Columns of dry states by year: 7 in 1893, 3 in 1906, 9 in 1913, 32 at the end of 1918](CARD.png)

| End of year | Dry states | What changed |
|---|---|---|
| 1893 | 7 | The League is founded |
| 1896 | 5 | Iowa and South Dakota had gone back |
| 1903 to 1906 | 3 | New Hampshire and Vermont had gone back; Maine, Kansas and North Dakota were left |
| 1909 | 9 | Since 1907: Georgia, Oklahoma, Alabama, Mississippi, North Carolina, Tennessee |
| 1913 | 9 | Alabama went back, West Virginia was added |
| 1914 | 14 | Arizona, Colorado, Oregon, Virginia, Washington |
| 1915 | 19 | Alabama again, Arkansas, Idaho, Iowa again, South Carolina |
| 1916 | 23 | Michigan, Montana, Nebraska, South Dakota again |
| 1917 | 27 | Indiana, New Hampshire again, New Mexico, Utah |
| 1918 | 32 | Florida, Nevada, Ohio, Texas, Wyoming |

A state is counted from the year its law was adopted. The League's Year Book of 1919 names the same 32 states. Every year is in `tables/1_dry_states_by_year.tsv`, every state with the day its law took effect in `tables/2_the_32_states.tsv`.

## How the League worked
- **One question.** Wayne Wheeler, its top lawyer, had a rule for work in a legislature: "The League should take no official stand on other measures" (Odegard, page 115).
- **No party.** It backed Republicans and Democrats in the same election, and a candidate didn't have to be a non-drinker if his vote was dry (Odegard, pages 87 and 88).
- **Easy places first.** Its editor Ernest Cherrington wrote that the plan was to attack "first at the points of least resistance, namely, the country cross-roads, the townships, the villages and the rural counties" (1920, page 252). By 1906 more than half of all counties were dry by local vote (page 255).
- **An example.** Governor Myron Herrick of Ohio had won by about 113,000 votes in 1903. The League fought him over a weakened bill, and he lost in 1905 by more than 40,000, while the rest of his party's state ticket was elected (Cherrington, page 258).
- **Before the seats moved.** Wheeler in 1917: "We have got to win it now because when 1920 comes and reapportionment is here, forty new wet Congressmen will come from the great wet centers with their rapidly increasing population" (Odegard, page 173). "Wet" meant against the ban.

## The vote in Congress
| Day | House | For | Against |
|---|---|---|---|
| December 22, 1914 | House, short of two thirds | 197 | 190 |
| August 1, 1917 | Senate | 65 | 20 |
| December 17, 1917 | House | 282 | 128 |
| December 18, 1917 | Senate, final text | 47 | 8 |

Thirty-six states were needed. The first ratified on January 8, 1918, the 36th on January 16, 1919. In the end it was 46 of 48.

## People and money
In 1908 the League had about 250 field workers and about 150 stenographers and clerks, and held about 15,000 meetings a year. At the height of the campaign it spent about $2.5 million a year. Wheeler wrote that 90 percent of the money came from people who had pledged 25 cents to $2 a month. The brewers paid $4,457,941 into their central treasury in 1913 to 1918, without 1916.

## What the ban did
![Drinking against the level before the ban: 100 before, 30 at the start, 60 to 70 some years later](CARD_2.png)

Drinking fell to about 30 percent of its old level and rose again to 60 to 70 percent, by the estimate of Miron and Zwiebel. In the year to June 30, 1930, federal courts convicted 54,085 people under the National Prohibition Act. How much crime the ban caused is disputed among historians.

## Sources
| Source | Address |
|---|---|
| Ernest H. Cherrington, "The Evolution of Prohibition in the United States of America", 1920 | https://archive.org/details/evolutionofprohi00cheruoft |
| Anti-Saloon League Year Book, 1919 | https://archive.org/details/antisaloonleague00anti_10 |
| Peter H. Odegard, "Pressure Politics", 1928 | https://archive.org/details/pressurepolitics0000pete |
| J. C. Jackson, "The Work of the Anti-Saloon League", 1908 | https://archive.org/details/jstor-1010548 |
| Poelmans, Dove, Taylor and Dighe, state prohibitions before 1920, accepted 2022, Table 1 | https://lirias.kuleuven.be/server/api/core/bitstreams/b22ec383-17d9-405c-97a0-a7c783373450/content |
| Darrow and Wheeler, "Dry-Law Debate", April 23, 1927 | https://archive.org/details/drylawdebateclar1256darr |
| Miron and Zwiebel, "Alcohol Consumption During Prohibition", 1991 (abstract) | https://econpapers.repec.org/paper/nbrnberwo/3675.htm |
| Bill of Rights Institute, "Was Prohibition a Success or a Failure?" | https://billofrightsinstitute.org/activities/was-prohibition-a-success-or-a-failure/ |
| Wickersham report, January 1931 | https://www.ojp.gov/pdffiles1/Digitization/44540NCJRS.pdf |
| Constitution of the United States with the days of ratification, 1992 | https://www.govinfo.gov/content/pkg/GPO-CONAN-1992/pdf/GPO-CONAN-1992-7.pdf |

`sources.tsv` has the day each was opened and the checksum.

## How to check
`python3 build/count.py --check` counts the states again from `sources/1_state_laws.tsv`, compares them with the League's own counts (nine in 1913, 27 in 1917, the 32 names of 1919) and stops on any changed number. `python3 build/count.py` writes the tables, `python3 build/draw.py` draws the cards (needs Pillow).

What speaks against a big reading: [LIMITS.md](LIMITS.md).
