# Most of the House voted by proxy on $1.7 trillion: 226 of 427 votes, December 23, 2022

**On December 23, 2022, the House of Representatives passed a spending bill of $1.7 trillion. Of the 427 votes, 226 were cast by a colleague for a member who was not there: 135 Democrats and 91 Republicans. Fifty-nine members cast those votes, and six of them cast ten each, the most the House's rule allowed. On November 20, 2026, a federal appeals court held that members who are only there by proxy can't be counted for the majority that the Constitution asks for. The ruling stops one part of the law, for the State of Texas.**

![427 squares, one for each vote: 226 cast by somebody else, 201 cast in person; below, the court's sentence: "Proxy presence" does not count](CARD.png)

## The count

| | All | Democrats | Republicans |
|---|---|---|---|
| Members on the roll call | 431 | 218 | 213 |
| Votes cast, one "present" among them | 427 | 218 | 209 |
| **Cast by another member (by proxy)** | **226** | **135** | **91** |
| Cast by the member | 201 | 83 | 118 |
| Not voting | 4 | 0 | 4 |
| Proxy votes: yea | 137 | 133 | 4 |
| Proxy votes: nay | 88 | 1 | 87 |
| Proxy votes: present | 1 | 1 | 0 |
| Members who cast votes for others | 59 | 27 | 32 |
| Members who cast ten for others | 6 | 6 | 0 |

The bill passed by 225 to 201.

## Who carried the most

| Member | Party, state | Votes cast for others |
|---|---|---|
| Don Beyer | D, Virginia | 10 |
| Lou Correa | D, California | 10 |
| Dwight Evans | D, Pennsylvania | 10 |
| Frank Pallone | D, New Jersey | 10 |
| Chris Pappas | D, New Hampshire | 10 |
| Ed Perlmutter | D, Colorado | 10 |
| Lisa Blunt Rochester | D, Delaware | 9 |
| Troy Nehls | R, Texas | 9 |
| Randy Weber | R, Texas | 9 |
| Chuck Fleischmann | R, Tennessee | 8 |

With their own votes, the first six cast 66 of the 427. All 59 are in `tables/carriers.tsv`, and every vote is in `tables/votes.tsv`.

Leaders had somebody else vote for them, too. The Democrats' whip, Jim Clyburn, was recorded by Debbie Wasserman Schultz. Mike Johnson, who was elected Speaker on October 25, 2023, was recorded by Troy Nehls.

![Ten bars: the ten members who cast the most votes for others, from ten votes down to eight, together 95](CARD_2.png)

## The letter

A member who wanted to vote by proxy had to send the Clerk "a dated and signed letter". By the House's regulations it had to hold "An affirmative statement that because of the public health emergency the Member is unable to physically attend proceedings in the House Chamber". "Auto-pen or stamped signatures" didn't satisfy the rule.

In September 2022 the president had said in an interview on "60 Minutes" that the pandemic was over, as a member told the House on January 31, 2023. The public health emergency was still formally declared on the day of the vote, and was extended again after it. So the letters could be signed by the rule's own words.

One member had gone home "to attend to a family matter and avoid dangerous travel ahead of the powerful snow storm", gave no proxy, and is down as not voting on this bill.

## What was said in the room

After the vote, Representative Chip Roy of Texas reserved the right to object. He said that the $1.7 trillion legislation was "moving off the floor without a physical quorum present". He asked whether there was a physical quorum. The chair, Representative G.K. Butterfield, answered that "a quorum was, indeed, present." Roy asked whether a member could have the Speaker count the members physically present. The chair said again that "under the rules of the House, a quorum was, indeed, present." Roy then withdrew his reservation. The whole exchange is in `sources/floor_exchange_as_printed.txt`.

## What it means

A quorum is the number of members that must be there before the House can act. The Constitution sets it at a majority. In May 2020 the House made a rule for the pandemic: a member could name a colleague in a signed letter, the colleague cast the vote, and the absent member counted toward the quorum. One member could hold up to ten such proxies. The rule was carried over into 2021 and 2022.

The appeals court wrote: '"Proxy presence" does not count.' It said that on the government's view "the House is free to let 434 Representatives give the Speaker their proxies", and that the Speaker alone would then be a quorum.

The ruling is narrow. It stops the enforcement of the Pregnant Workers Fairness Act, one part of the law, against Texas as an employer. The spending was not undone.

The rule itself is gone. The House's rules package of January 2023 did not renew it, and members have to be in the chamber to vote.

## What the other side says

- **The dissent:** "After all, over 99% of House Members--an overwhelming majority--participated in the vote on the bill at issue." Eight of the 17 judges dissented. Seven of them signed an opinion that calls the decision "illogical, inexplicable, and invalid". The eighth stated that she appreciates that dissent and that it is not appropriate "to throw out the Federal House of Representatives in this arena".
- **The Constitution lets each House "determine the Rules of its Proceedings".** To the dissent, the rule was the House's to make, and the word "physical" stands nowhere in the clause.
- **Congress has long passed things with few members in the room,** by unanimous consent, since 1789. The court answers that a quorum is then presumed until a vote or a member shows otherwise, and here the recorded vote showed it.
- **Nobody gave a vote away.** The rule required the colleague to follow the absent member's exact instruction.

## What speaks against a big reading

- **The count says nothing about how the vote would have gone without the rule.** The proxies were on both sides, 137 yea, 88 nay and one "present".
- **Both parties used the rule.** Of the 226 votes, 91 were cast for Republicans, 87 of them against the bill.
- **The law stands.** The ruling covers one part, for one employer.
- **It was 9 to 8, and it may not be the last word.** The Supreme Court's docket listed no petition under the name of the case on January 2, 2027. The time to ask runs into February 2027.

More in `LIMITS.md`.

## Files and how to check

- `sources/proxy_list_as_printed.txt`: the list "Members Recorded Pursuant to House Resolution 8" from the Congressional Record. The name in brackets is the member who cast the vote. `sources/congressional_record_page_H10529.pdf` is the printed page.
- `sources/roll_call_549.tsv`: the Clerk's roll call, with party and state.
- `python3 build/count.py --check` counts again and stops if a table differs. `python3 build/draw.py` draws both cards (needs Pillow).
- `sources/quotations.tsv`: each quotation with its page. `sources.tsv`: all the sources.

## Sources

1. Congressional Record, December 23, 2022, House, pages H10526 to H10529: https://www.govinfo.gov/content/pkg/CREC-2022-12-23/html/CREC-2022-12-23-pt1-PgH10076-2.htm
2. Clerk of the House, roll call 549: https://clerk.house.gov/evs/2022/roll549.xml
3. U.S. Court of Appeals for the Fifth Circuit, Texas v. Blanche, No. 24-10386, November 20, 2026: https://www.ca5.uscourts.gov/opinions/pub/24/24-10386-CV1.pdf
4. House Resolution 965, May 15, 2020: https://www.govinfo.gov/content/pkg/BILLS-116hres965eh/html/BILLS-116hres965eh.htm
5. House Resolution 8, January 2021, section 3(s): https://www.govinfo.gov/content/pkg/BILLS-117hres8eh/html/BILLS-117hres8eh.htm
6. Congressional Research Service, R47490, March 30, 2023, on the end of the rule: https://www.everycrsreport.com/reports/R47490.html
7. Senate Appropriations Committee, highlights of the bill, December 2022: https://www.appropriations.senate.gov/imo/media/doc/HIGHLIGHTS%20DOCUMENT%20FY%2023.pdf
8. Congressional Directory, October 2022: https://www.govinfo.gov/content/pkg/CDIR-2022-10-26/html/CDIR-2022-10-26-HOUSECOMMITTEES-3.htm
9. Clerk of the House, roll call 527, October 25, 2023: https://clerk.house.gov/evs/2023/roll527.xml
10. Congressional Record, January 4, 2021, page H43, "Remote Voting by Proxy Regulations pursuant to House Resolution 8": https://www.govinfo.gov/content/pkg/CREC-2021-01-04/pdf/CREC-2021-01-04-pt1-PgH43.pdf
11. Congressional Record, January 31, 2023, pages H519 and H520, on the interview and the emergency: https://www.govinfo.gov/content/pkg/CREC-2023-01-31/html/CREC-2023-01-31-pt1-PgH519-9.htm
