# Managers and other professionals overtook professors in full-time college jobs

**Fall 1976: 434,071 full-time jobs for professors, 247,322 for managers and other professionals. Fall 2011: 761,619 and 931,469.**

![Eight bars, full-time jobs at American colleges. 1976: professors 434,071, managers and other professionals 247,322. 1991: 535,623 and 496,174. 2001: 617,868 and 665,816. 2011: 761,619 and 931,469](CARD.png)

[The card in words](ALT.txt) · [The table behind it](tables/full_time_jobs.tsv) · [What this page does not show](LIMITS.md)

From 1976 to 2011 American colleges added 327,548 full-time jobs for professors and 684,147 for managers and other professionals. That is about two for one.

| Full-time jobs | 1976 | 2011 | Added | Change |
| --- | ---: | ---: | ---: | ---: |
| Professors (all faculty) | 434,071 | 761,619 | 327,548 | +75% |
| Managers and other professionals | 247,322 | 931,469 | 684,147 | +277% |
| of them managers | 97,003 | 231,602 | 134,599 | +139% |
| of them other professionals | 150,319 | 699,867 | 549,548 | +366% |

## What speaks against a big reading

1. **Counting people, professors were still ahead.** With part-timers, colleges had 1,523,615 professors and 1,044,430 managers and other professionals in 2011. They had added more professors since 1976, too: 890,405 against 764,607. Half of the professors of 2011 worked part time.
2. **Most of the second group aren't managers.** Of the 931,469 in 2011, 231,602 were managers and 699,867 were other professionals.
3. **Professors hardly lost ground among all full-time staff.** They held 32.4% of all full-time jobs in 1976 and 31.3% in 2011. Nonprofessional staff, the largest of the three groups in 1976, grew much less: from 630,511 to 742,445.

[All of it](LIMITS.md).

## Every count from 1976 to 2011

Full-time jobs in the fall of each year. Professors were ahead in every count through 1999, and behind in every count from 2001.

| Fall | Professors | Managers and other professionals | Managers | Other professionals | Ahead |
| --- | ---: | ---: | ---: | ---: | --- |
| 1976 | 434,071 | 247,322 | 97,003 | 150,319 | professors, by 186,749 |
| 1991 | 535,623 | 496,174 | 139,116 | 357,058 | professors, by 39,449 |
| 1993 | 545,706 | 493,388 | 137,834 | 355,554 | professors, by 52,318 |
| 1995 | 550,822 | 515,688 | 140,990 | 374,698 | professors, by 35,134 |
| 1997 | 568,719 | 536,115 | 144,529 | 391,586 | professors, by 32,604 |
| 1999 | 590,937 | 589,236 | 153,722 | 435,514 | professors, by 1,701 |
| 2001 | 617,868 | 665,816 | 146,523 | 519,293 | managers and other professionals, by 47,948 |
| 2003 | 630,092 | 707,476 | 178,691 | 528,785 | managers and other professionals, by 77,384 |
| 2005 | 675,624 | 756,483 | 190,078 | 566,405 | managers and other professionals, by 80,859 |
| 2007 | 703,463 | 823,360 | 210,257 | 613,103 | managers and other professionals, by 119,897 |
| 2009 | 728,977 | 890,540 | 222,282 | 668,258 | managers and other professionals, by 161,563 |
| 2011 | 761,619 | 931,469 | 231,602 | 699,867 | managers and other professionals, by 169,850 |

The card shows four of these twelve: the first, the last, and the two that lie ten and twenty years before the last.

## How it was counted

The Education Department's tables print managers ("Executive/administrative/managerial") and other professionals on two lines. We added the two. "Professors" is the line "Faculty". With nonprofessional staff, and in 1976 also 28,007 full-time assistants, they add up to the total that the tables print for all full-time staff.

Our page on [Harvard](../harvard_has_more_managers_and_professionals_than_undergraduates/README.md) has the same national count beside one university.

## Sources

| Paper | Day | For |
| --- | --- | --- |
| [U.S. Department of Education, Digest of Education Statistics 2005, table 222](https://nces.ed.gov/programs/digest/d05/tables/dt05_222.asp) | prepared April 2005, saved January 1, 2027 | fall 1976 |
| [U.S. Department of Education, Digest of Education Statistics 2013, table 314.20](https://nces.ed.gov/programs/digest/d13/tables/dt13_314.20.asp) | prepared July 2012, saved January 1, 2027 | the eleven falls from 1991 to 2011 |
| [U.S. Department of Education, Digest of Education Statistics 2013, table 315.20](https://nces.ed.gov/programs/digest/d13/tables/dt13_315.20.asp) | saved January 1, 2027 | who counts as faculty, fall 2011, for the limits only |

Each with the checksum of the copy that was read: [sources.tsv](sources.tsv). People, part-timers included: [tables/all_people_1976_and_2011.tsv](tables/all_people_1976_and_2011.tsv). Faculty by rank: [tables/faculty_by_rank_2011.tsv](tables/faculty_by_rank_2011.tsv).

## How to check it

```
python3 -IB build/count.py --check
python3 -IB build/count.py --check --papers FOLDER
python3 -IB build/draw.py OUT.png
```

The first holds the numbers of this page against the tables and draws the card again. The second also reads the saved papers, named as in sources.tsv. The third draws the card, and needs Pillow.
