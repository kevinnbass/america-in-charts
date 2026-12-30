# At 13 news companies, 91 editors gave to Democrats. 2 to Republicans

Everybody who listed one of 13 news companies as employer and reporter, editor, producer, correspondent, journalist or the like as job, in the federal files of gifts by individuals, elections of 2004 to 2026: 419 people. Each person is counted once.

![At 13 news companies, 91 editors gave to Democrats and 2 to Republicans; reporters 204 to 21; Fox News, the whole newsroom, 10 to 18](CARD.png)

| Job, at the 13 | People | Only to Democrats | Only to Republicans | Both | Neither |
|---|---:|---:|---:|---:|---:|
| Editors | 94 | 91 | 2 | 0 | 1 |
| Reporters, correspondents, journalists, columnists, anchors | 231 | 204 | 21 | 1 | 5 |
| Producers | 77 | 66 | 10 | 0 | 1 |
| Video, photo, design and production editors | 25 | 22 | 2 | 0 | 1 |
| All of them (a few had two jobs) | 419 | 375 | 34 | 2 | 8 |
| Other jobs at the same 13 (engineers, sales, lawyers, managers) | 2,036 | 1,658 | 268 | 25 | 85 |
| **Fox News, whole newsroom** | 29 | 10 | 18 | 0 | 1 |

The 13: The New York Times, The Washington Post, The Wall Street Journal (with Dow Jones), Los Angeles Times, USA Today (with Gannett), The Associated Press, Reuters, Bloomberg, CNN, NBC (with MSNBC and CNBC), ABC, CBS, NPR. They are our pick, not a ranking.

![The same people by company, and Fox News](CARD_BY_OUTLET.png)

## Who counts as an editor
The answer moves with the rule, but not the side:

| Rule | To Democrats | To Republicans |
|---|---:|---:|
| Everybody at the 13 with "editor" in the job, video, production and law editors included | 370 | 22 |
| **The rule of the picture** | **91** | **2** |
| The rule of the picture, and Thomson Reuters's editors, all but those with law or tax in the job | 149 | 12 |
| Only those whose own lines say or allow news: no law, tax, energy-price, fashion, travel, book or index editors | 75 | 1 |
| The same without every doubtful line | 65 | 1 |

- **370 to 22 is about 17 to 1.** An outside reader counted it with other rules for a person and for the party. Our own second tally (`build/wide_editors.py`) gives 374 to 20.
- **Editors at Thomson Reuters are not in the 91** unless the job line has a news word; plain "Reuters" counts. The company also publishes law books. All of its editors together gave 133 to 14.
- **This rule leaves out Republicans, and most of them didn't write "law".** Those with law or tax in the job gave 82 to 3. Those who wrote only "editor" gave 44 to 9, the other editors 14 to 1. Their lines don't say if they edit news or law books. Put these two groups in, and the count is 149 to 12, about 12 to 1 (`tables/thomson_reuters_editors.tsv`, `build/thomson_reuters_editors.py`). That is the hardest count against our title.
- **Bloomberg's law and tax editors are in the 91**, six to Democrats and one to Republicans. The 75 to 1 leaves them out.
- The 75 to 1 is the outside reader's judgment from the job and employer lines, company by company: `tables/editors_one_by_one.tsv`.
- Of the 94 counted here, the two who gave to Republicans did it in December 2005 and January 2012. Others with "editor" in the job gave to Republicans later. One is a production editor at the AP, in September 2026, who stands in the row of video, photo, design and production editors.

## What speaks against a big reading
- **These are few people.** 419 gave something the files show. Many newsrooms forbid it. What the others think isn't in the record.
- **By dollars the reporters are nearly even:** $181,892 to Democrats, $167,906 to Republicans. One person gave $137,400 of the Republican sum. For editors it is $73,939 to $1,250.
- **A gift is no proof about a story.** This page says who gave to whom, nothing on any article or broadcast.
- **The rest of the company leans, too.** People in other jobs at the same 13 gave to Democrats 6 to 1.
- **Local papers are more mixed.** There the newsrooms are 797 to 219, and the editors are no more one-sided than the reporters.
- **Some of the Republican gifts may be press fees.** Six of the 34 Republican givers at the 13, and one of the 18 at Fox News, rest only on a payment to the Arizona Republican Party from October 28 to November 3, 2022. We left them in, which works against the headline. See [LIMITS.md](LIMITS.md).

## The other newsrooms
| | Only to Democrats | Only to Republicans | Editors alone |
|---|---:|---:|---:|
| Magazine houses (Conde Nast, Time Inc., Hearst Magazines, Meredith) | 391 | 2 | 300 : 2 |
| Public television and radio stations | 82 | 1 | 9 : 0 |
| Openly left magazines | 43 | 1 | 30 : 0 |
| City papers and chains | 150 | 13 | 44 : 0 |
| Other national magazines, sites, channels | 292 | 29 | 119 : 8 |
| Other papers and stations, mostly local | 797 | 219 | 311 : 107 |
| Outlets of the right, with Fox News | 37 | 79 | 7 : 31 |

People with two spellings were looked for only at the 13 and at Fox News. Every outlet: `tables/by_outlet.tsv`. Every election: `tables/by_cycle.tsv`.

## How it was counted
1. All 289 million lines of the files were read (`build/scan.sql`). Files from before 2004 have one field for employer or job, not both, so the count starts there.
2. `build/rules.py` says which employer line is which outlet and which job line is which job. Court reporters, film, music and theater producers, medical, legal and technical editors are out. At ABC, CBS and NBC a line needs a news word or a station's call letters, because those companies also make entertainment. At Thomson Reuters the job needs a news word, because the company also publishes law books and more than half of its editors in the files wrote a law or tax job.
3. A gift through ActBlue or WinRed counts for the candidate or committee it was meant for, never for the platform. The files show many such gifts twice, once from each side: they count once. Refunds, tips to the platforms and money to one's own campaign are out.
4. The party is the one on the receiver's own registration. A committee without a party gets a side only if 90% or more of its money went to one side (`tables/committees_without_a_party.tsv`; a few were set by hand and say so).
5. Five people stood twice under two spellings: one editor, three reporters, one producer. They are merged (`build/merge.py`, `tables/merged_people.tsv`). One of the reporters is less sure than the rest.

## Checks
- An outside reader took all the editors back to the raw lines and 60 other lines by lot: the party right in 60, outlet and job right in 52, doubtful in 8, plainly wrong in none. The maker's own 100 lines: the party right in 100, outlet and job right in 95, doubtful in 5 (`tables/hand_check_100.tsv`).
- A second count by another road, with other rules for a person and for the party: editors 80 to 1, reporters 180 to 20 (`tables/second_count.txt`).
- Without Bloomberg: editors 66 to 1. Only editors who gave $200 or more in one election: 72 to 2.

## How to check
```
python3 build/build.py --check
sha256sum -c MANIFEST.sha256
```
It makes the tables again from `tables/people.tsv` (no names, no sums), counts a second time in SQL and compares this page with the tables. `python3 build/build.py` draws the cards (needs Pillow). From the raw files: `scan.sql`, `lean.py`, `pick.py`, `tally.py`, `people.py`, `merge.py`, in this order.

To see it yourself, open the FEC's search of individual contributions (https://www.fec.gov/data/receipts/individual-contributions/), type a news company as employer and "editor" as occupation.

## An older count that points the same way
In 2016 the Center for Public Integrity looked at gifts by people in journalism to the two candidates for president: more than 96 percent of the money went to Hillary Clinton. Our count is of people and of all federal races.

## Sources
- Federal Election Commission, contributions by individuals, committee and candidate files, elections of 2004 to 2026: https://www.fec.gov/data/browse-data/?tab=bulk-data
- What the file holds: https://www.fec.gov/campaign-finance-data/contributions-individuals-file-description/
- Center for Public Integrity, October 17, 2016: https://publicintegrity.org/politics/journalists-shower-hillary-clinton-with-campaign-cash/

No giver is named here, on purpose. More: [LIMITS.md](LIMITS.md).
