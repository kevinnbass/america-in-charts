# Within a mile of school, 89% walked or biked in 1969 and 35% in 2009

**Of the American children aged 5 to 14 who lived less than a mile from school in 1969, 89% usually walked or biked there. In 2009 it was 35%.**

![Three bars: 89 percent in 1969, 35 percent in 2009, 40 percent in 2017](CARD.png)

| Distance from home to school | 1969 | 2009 |
|---|---|---|
| Less than 1 mile | 88.6% | 35.2% |
| 1 to 1.99 miles | 55.1% | 5.6% |
| 2 miles or more | 8.0% | 1.7% |
| Every distance | 48% | 13% |

Counted here from the survey's public files, same ages, usual way to school:

| Year | Less than 1 mile | Every distance | Children in the sample |
|---|---|---|---|
| 2009 | 34.1% | 12.2% | 19,794 |
| 2017 | 40.3% | 11.2% | 23,692 |
| 2022 | not asked | 9.7% | 1,689 |
| 2025 | not asked | 10.2% (standard error 1.1 points) | 1,705 |

In 2022 and 2025 the survey didn't ask how far the school is, but it has the miles of each trip. Of the trips from home to school shorter than a mile, children aged 5 to 14 walked or biked 34.7% in 2022 (122 trips) and 34.8% in 2025 (157 trips). That is one day of travel and a small sample.

## The danger in the same years
![Children under 13 killed on foot by traffic, every year: 1,632 in 1975, 138 in 2024](CARD_2.png)

| Children under 13 killed | 1975 | 2011 | 2024 |
|---|---|---|---|
| On foot | 1,632 | 169 | 138 |
| On bicycles | 446 | 39 | 37 |
| Riding in cars, vans and pickups | 1,390 | 655 | 550 |
| All traffic deaths | 3,643 | 908 | 795 |

Every year: `tables/3_children_killed_in_traffic_1975_2024.tsv`.

The Justice Department estimated that 105 children aged 0 to 17 were victims of the most serious kidnappings by strangers or slight acquaintances in the twelve months to September 2011, in cases known to the police. 92% were recovered alive. The estimate for 1997 was 115.

## The rules
| Paper | What it is | What it says |
|---|---|---|
| Illinois, order of June 13, 2014 | a court's order, no precedent | It reversed a finding of neglect against a father whose children, eight and nine, were home alone for less than two hours on October 10, 2011. A judge inside the agency had recommended clearing him, the agency's head refused, and the county court upheld the refusal |
| Maryland, Family Law 5-801 | a State law | A child under 8 may not be locked or confined in a home, building or vehicle while the person in charge is absent and it is out of that person's sight, unless a reliable person of at least 13 stays. Up to $500, up to 30 days, or both |
| Colorado, House Bill 22-1090 | a State law signed in 2022 | A child is not neglected when allowed independent activities, such as walking to school, that a reasonable and prudent parent would consider safe given the child's maturity, condition and abilities |
| H.R. 8757, May 12, 2026 | a bill in Congress, sent to two committees, not a law | It lists cases of parents investigated or arrested, among them a mother in South Carolina whose 9-year-old played alone at a park and a mother in Georgia whose 10-year-old walked a mile from home without telling anyone |
| Two members of Congress, June 2, 2026 | a newspaper column | Utah passed the first such law in 2018, and 13 States had one |

## What it means
Distance alone doesn't explain the change, because the first line of the table compares children at the same distance.

## What the other side says
Children live farther from school than they did, and that part is not fear. Fewer children die in traffic, which is good, and one possible reason is that fewer of them walk. In the Illinois case the agency's head wrote that in a real fire a delay could have endangered both children's lives.

## What speaks against a big reading
- Most of the fall came before 1995. Among children within a mile of school the report finds no significant change from 1995 to 2009.
- In 2017 the share within a mile was 40% in the count made here, higher than in 2009.
- No paper here measures why parents stopped letting children walk.
- Deaths on foot are not danger per mile walked.
- The single cases show what can happen to a parent, not how often. More in `LIMITS.md`.

## Sources
- **Walking, 1969 and 2009:** National Center for Safe Routes to School, November 2011: https://www.pedbikeinfo.org/pdf/NHTS_school_travel_report_2011_0.pdf
- **Walking, 2009 to 2025:** Federal Highway Administration, public files: https://nhts.ornl.gov/downloads
- **Traffic deaths:** Insurance Institute for Highway Safety, June 2026: https://www.iihs.org/research-areas/fatality-statistics/detail/children
- **Kidnappings:** Justice Department, June 2016: https://ojjdp.ojp.gov/sites/ojjdp/files/pubs/249249.pdf
- **Illinois:** https://www.illinoiscourts.gov/resources/03b71f5c-128e-4d38-9252-a1e59eda27ce/file
- **Maryland:** https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gfl&section=5-801&enactments=false
- **Colorado:** https://leg.colorado.gov/sites/default/files/2022a_1090_signed.pdf
- **The bill:** https://www.govinfo.gov/content/pkg/BILLS-119hr8757ih/html/BILLS-119hr8757ih.htm
- **The column:** https://mcclellan.house.gov/2026/06/02/childrens-outside-play-is-not-neglect-guest-column/

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again from `sources/` and stops on one changed digit. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: table 3 on page 5 of the 2011 report.
