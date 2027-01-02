# The breast cancer stamp raised $101 million, the prostate cancer stamp nothing

**The breast cancer research stamp, ordered by Congress in 1997 and sold since 1998, had raised more than $101 million by November 2026. At least three bills in Congress asked for the same stamp for prostate cancer. All three went to a committee and had no recorded action after that. The prostate cancer stamp of 1999 was an ordinary one: 33 cents, the price of a letter, with nothing added for research.**

![Money each stamp raised for research: breast cancer stamp $101 million, prostate cancer stamp $0](CARD.png)

## The bills
| Bill | Stamp for | Introduced | By | Last recorded action | Law |
|---|---|---|---|---|---|
| H.R. 1585 | breast cancer | May 13, 1997 | Republican, House | passed the House 422 to 3 and the Senate without objection; signed August 13, 1997 | yes |
| H.R. 2545 | prostate cancer | September 25, 1997 | Democrat, House | October 1, 1997: to the Subcommittee on Postal Service | no |
| S. 1389 | prostate cancer | November 6, 1997 | Republican, Senate | November 6, 1997: to the Committee on Governmental Affairs | no |
| H.R. 2562 | prostate cancer | July 20, 1999 | Republican, House, with the Democrat of 1997 | July 26, 1999: to the Subcommittee on Postal Service | no |

The first prostate cancer bill came 43 days after the breast cancer law. Its sponsor told the House: "Earlier this year, 422 Members of the House voted for similar legislation to increase funding for breast cancer research".

## Every fundraising stamp
![Money raised by seven fundraising stamps, from $101 million for breast cancer to $23,000 for fentanyl, and $0 for prostate cancer](CARD_2.png)

| Stamp | Money for | First sold | Ordered or chosen by | Raised |
|---|---|---|---|---|
| Breast Cancer Research | breast cancer research | 1998 | Congress | more than $101 million |
| Heroes of 2001 | families of rescue workers killed or disabled on 9/11 | 2002 | Congress | about $10.6 million |
| Save Vanishing Species | elephants, rhinos, tigers, great apes, sea turtles | 2011 | Congress | more than $9 million |
| Stop Family Violence | programs against violence at home | 2003 | Congress | about $3.2 million |
| Healing PTSD | veterans with post-traumatic stress | 2019 | Postal Service | more than $2.5 million |
| Alzheimer's | Alzheimer's research | 2017 | Postal Service | more than $1.8 million |
| Know the Facts About Fentanyl | the National Institute on Drug Abuse | October 2026 | Postal Service | $23,000 |

The five on sale are counted through November 2026. The two that were withdrawn, Heroes of 2001 and Stop Family Violence, are counted as of June 2007.

## What it means
A fundraising stamp costs more than postage, and the extra goes to its cause. The one for breast cancer worked: 1.1 billion stamps, about nine cents each. Seventy percent of the money goes to the National Institutes of Health and the rest to the Defense Department, whose cancer program lists 80 awards that the stamp helped to pay for (45 in full, 35 in part).

Since 2000 the Postal Service can pick causes itself. Prostate cancer was among the causes in the 37 valid proposals of 2001. The stamps it has picked are for Alzheimer's, post-traumatic stress and fentanyl.

## The two cancers
| | Breast cancer, women | Prostate cancer, men |
|---|---|---|
| Deaths estimated for 2026 | 42,140 | 36,320 |
| Deaths a year for every 100,000, 2020 to 2024, adjusted for age | 18.9 | 18.9 |

## What the other side says
- **Breast cancer kills more people.** It does: 42,140 against 36,320 estimated for 2026. Adjusted for age, the two death rates are the same.
- **Men had their stamp in 1999.** It was sold at the price of a letter. Breast cancer had a plain stamp of that kind, too, on June 15, 1996.
- **Prostate cancer has research money of its own.** The Defense Department's program lists $2.5 billion for it since 1997 and $4.7 billion for breast cancer since 1992, of which $29.1 million came from the stamp (list of December 2, 2026: https://cdmrp.health.mil/about/fundinghistory).
- **The Postal Service didn't want any such stamp.** The Congressional Research Service says it "has long opposed their issuance", for every cause. In 2005 the House committee in charge wrote into its rules that it wouldn't consider bills for new ones.

## What speaks against a big reading
- Most diseases have no fundraising stamp. Bills for diabetes and colorectal cancer stamps didn't become law either.
- Nobody must buy the stamp. Another stamp might have raised far less: none of the other six has passed $11 million.
- The $101 million was raised over 28 years and isn't adjusted for inflation. It is small beside what the government itself spends on cancer research.
- None of the papers here says why the prostate cancer bills went no further. More in `LIMITS.md`.

## Sources
- Sales of the five stamps: https://about.usps.com/what/corporate-social-responsibility/activities/semipostals.htm
- The two older stamps and the grants: https://www.govinfo.gov/content/pkg/GAOREPORTS-GAO-08-45/html/GAOREPORTS-GAO-08-45.htm
- The history of these stamps: https://www.everycrsreport.com/reports/RS20921.html
- The stamp of 1999: Postal Bulletin 21997, p. 69, http://www.lcpshome.org/pb/1999-pb/pb21997.pdf
- Deaths: https://seer.cancer.gov/statfacts/html/breast.html and https://seer.cancer.gov/statfacts/html/prost.html
- Bills, laws and speeches: in `sources/`. Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts again from `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow).
