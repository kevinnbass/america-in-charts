# Amish men averaged 18,425 steps a day, American adults 5,117

**In a farming community of Old Order Amish in southern Ontario, Canada, who don't drive cars, the men averaged 18,425 steps a day and the women 14,196. In another study, American adults averaged 5,117 in 2003.**

![Steps a day by pedometer: Amish men 18,425, Amish women 14,196, American adults 5,117](CARD.png)

| Who | Steps a day | Device | When |
|---|---|---|---|
| Amish men, southern Ontario | 18,425 | pedometer | published 2004 |
| Amish women, southern Ontario | 14,196 | pedometer | published 2004 |
| American adults | 5,117 | pedometer | 2003 |
| American adults, steps at the lowest effort left out | 6,540 | accelerometer | 2005-2006 |
| American adults, all steps | 9,676 | accelerometer | 2005-2006 |
| American adults | 8,818 | wrist accelerometer | 2011-2014 |

The first three rows come from pedometers, the last three from more sensitive devices that count more steps for the same walking. Against the 5,117, the Amish men took 3.6 times as many steps; against the 8,818, 2.1 times.

## The week of the Amish
| Hours a week, by their own report | Men | Women |
|---|---|---|
| Vigorous activity | 10.0 | 3.4 |
| Moderate activity | 42.8 | 39.2 |
| Walking | 12.0 | 5.7 |

In this group 25% of the men and 27% of the women were overweight; 0% of the men and 9% of the women were obese. TIME wrote of the same study in 2004 that they ate "plenty of potatoes, gravy, pies and cakes". (TIME gave 4% of the men as obese. The paper's own abstract says 0%, and that number is used here.)

## The same change in America
![Children through eighth grade who usually walked or biked to school: 48% in 1969, 13% in 2009, 11% in 2017, 10% in 2022](CARD_2.png)

| Year | Walked or biked to school, kindergarten through eighth grade | From |
|---|---|---|
| 1969 | 48% | National Center for Safe Routes to School |
| 2009 | 13% | National Center for Safe Routes to School |
| 2017 | 11% | National Center for Safe Routes to School |
| 2022 | 9.7% | counted here from the survey file, 1,689 children aged 5 to 14 |

The 48% can be worked out again from the government's first report on 1969: 49.3% of 29.0 million elementary pupils and 41.6% of 7.7 million intermediate pupils.

In 1960, 48% of private jobs in America took at least moderate physical effort; in 2008 it was 20% (Church and others 2011). Men of 40 to 50 weighed 76.9 kg (170 pounds) on average in 1960-62 and 91.8 kg (202 pounds) in 2003-06.

## What it means
For most of history people moved because the day made them: the field, the barn, the way to school. In America much of that effort left the day. The Amish of this study kept it.

## What the other side says
Americans also eat more: 1,955 calories a day in 1971-1975, 2,269 in 2003-2004 and 2,195 in 2009-2010 (Ford and Dietz 2013). Other papers blame most or all of the weight gain on food. The paper on jobs answers that changes in calories "cannot solely account for the observed trends in national weight gain".

## What speaks against a big reading
- It is 98 people in one community in Canada. The authors say the group "probably represents an upper extreme" for everyday activity in North America.
- **The Amish elsewhere are not thin as adults.** In Lancaster County, Pennsylvania, the mean body mass index of Amish adults (26.9) is about that of other Americans of European descent (26.5). Their children were about 3.3 times less likely to be overweight than neighboring and American white children.
- The two step counts are two studies with different people and days. With newer devices the gap is smaller, as the table shows.
- No study here proves that the steps are the reason for the weight.

More in `LIMITS.md`.

## Sources
- **Amish steps:** Bassett, Schneider and Huntington, Medicine & Science in Sports & Exercise, January 2004 (abstract): https://journals.lww.com/acsm-msse/Fulltext/2004/01000/Physical_Activity_in_an_Old_Order_Amish_Community.16.aspx
- **American steps:** Bassett and others, the same journal, October 2010 (abstract): https://doi.org/10.1249/mss.0b013e3181dc2e54
- **Newer step counts:** Tudor-Locke and others 2009: https://doi.org/10.1249/mss.0b013e318199885c and Shreves and others 2026: https://doi.org/10.1249/mss.0000000000004009 (abstracts)
- **The food:** TIME, February 9, 2004: https://content.time.com/time/magazine/article/0,9171,993296,00.html
- **Jobs and weight:** Church and others, PLoS ONE 2011: https://doi.org/10.1371/journal.pone.0019657
- **Calories:** Ford and Dietz, American Journal of Clinical Nutrition 2013 (abstract): https://doi.org/10.3945/ajcn.112.052662
- **Amish in Pennsylvania:** Hairston and others, Diabetes Care 2013: https://doi.org/10.2337/dc12-0934
- **School, 1969 to 2009:** https://www.pedbikeinfo.org/pdf/NHTS_school_travel_report_2011_0.pdf
- **School, 1969, first report:** https://www.fhwa.dot.gov/ohim/1969/q.pdf
- **School, 2017:** https://www.walkbiketoschool.org/wp-content/uploads/2024/08/Trends-and-Research.pdf
- **School, 2022:** survey file https://nhts.ornl.gov/assets/2022/download/csv.zip and its codebook https://nhts.ornl.gov/media/2022/doc/codebook.pdf

Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts again from `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow).
