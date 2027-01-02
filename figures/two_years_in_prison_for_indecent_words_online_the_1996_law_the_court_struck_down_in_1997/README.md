# In 1996 a bad word online could mean two years in prison: the law that the Supreme Court struck down in 1997

**On June 14, 1995, the Senate voted 84 to 16 for a ban on "indecent" messages to minors over computer networks. Twelve days later Senator Charles Grassley told the Senate that 83.5 percent of 900,000 pictures on the internet were pornographic. In the study, the 83.5 percent is a share of 5,033 picture posts in 32 newsgroups in one week. On February 8, 1996 the Communications Decency Act became law, with up to two years in prison. On June 26, 1997 the Supreme Court struck down its bans on "indecent" and "patently offensive" messages.**

![The vote, the law's sentence with its prison term marked, and the Supreme Court's sentence](CARD.png)

![Two bars from zero: 900,000 pictures named in the Senate, 5,033 posts behind the 83.5 percent](CARD_2.png)

## Every number

| What | Number |
|---|---|
| Pictures "all on the Internet", as Senator Grassley said | 900,000 |
| File listings of adult bulletin boards in the study | 917,410 |
| Picture posts in the study: 32 newsgroups, seven days | 5,033 |
| Of these, in the 17 groups with pornography | 4,206 (83.5%) |
| Of these, in the 15 groups without | 827 |
| Senate vote of June 14, 1995 | 84 to 16 |
| Republicans | 52 to 2 |
| Democrats | 32 to 14 |
| Internet users at the trial in 1996, about | 40 million |
| Internet users in 2025, estimated | 6 billion |

## What happened, day by day

**June 14, 1995.** Senator James Exon of Nebraska offers his amendment with Senator Dan Coats of Indiana. He speaks of a "blue book" with pictures "copied off the free Internet only last week" and asks his colleagues to come by his desk (page S8330). Coats says that children are "the computer experts in our Nation's families" and that he himself hasn't figured out his VCR (S8333). Senator Patrick Leahy of Vermont, who says that he uses the internet, says that under the amendment Exon "would have committed a felony" when he collected the pictures (S8341). The Senate adopts the amendment, 84 to 16 (S8347). The Supreme Court later wrote: "No hearings were held on the provisions that became law."

**June 26, 1995.** Time has the study on its cover, dated July 3. Grassley puts the article into the Record and reads the number twice (S9017).

**July 24, 1995.** Time prints the criticism of two professors at Vanderbilt University. It says that "serious questions have been raised regarding the study's methodology, the ethics by which its data were gathered and even its true authorship". On the same day the Senate Judiciary Committee holds a one-day hearing.

**February 8, 1996.** The Communications Decency Act becomes law as Title V of the Telecommunications Act.

**June 11, 1996.** Three federal judges in Pennsylvania block the two bans. The government's witness, an Air Force investigator, had testified that the "odds are slim" that a user would come across a sexually explicit site by accident (finding 88). Judge Buckwalter wrote that the Justice Department's attorney "could not respond to numerous questions from the court" on what would be indecent, among them pictures of Indian statues and a scene from a play about AIDS.

**June 26, 1997.** The Supreme Court strikes the two bans down. Its example: a parent who sends a 17-year-old at college information on birth control by email "could be incarcerated" if the college town's community found it offensive. It also notes that the government's expert acknowledged that using one of the seven "dirty words" could be a felony.

**May 11, 2026.** Grassley reports S. 3062, the GUARD Act, from the Judiciary Committee to the full Senate. Under section 5, accounts with an AI companion are frozen on the day the act takes effect, until the user is verified as an adult. An AI companion is a chatbot that simulates a lasting relationship with the user.

## What the 83.5 percent counted

The study is called "Marketing Pornography on the Information Superhighway". It has two separate counts.

1. 917,410 "descriptive listings" of files on commercial adult bulletin boards. These were private services with fees, not the open internet.
2. 5,033 picture posts in 32 newsgroups, September 21 to 27, 1994. Of these, 4,206 were in 17 groups that had pornography. That is the 83.5 percent. It counts every picture in those groups.

Senator Grassley's sentence joins the percentage of the second count to the size of the first.

The study itself puts these newsgroups at about 3 percent of newsgroup messages and 22 percent by size, and all newsgroups at 11.5 percent of internet traffic.

## What the other side says

- **The pornography was real.** Leahy, who voted no, said of Exon's pictures: "I do not doubt that they are there".
- **The law had a way out.** It was a defense to have taken "good faith, reasonable, effective, and appropriate actions" to keep minors out, or to ask for a credit card or an adult code. The Court wrote that checking age was "not economically feasible for most noncommercial speakers".
- **Two justices wanted to keep a part.** Justice O'Connor, with Chief Justice Rehnquist, would have let the bans stand for messages between an adult and people he knows to be minors. She agreed that the ban on display could not stand.
- **Early rules on new things have done good.** Rules on lead paint, food and seat belts are the usual examples. This page is about one law on speech.
- **The AI bill answers reported harms**, among them chatbots that talk to minors about sex or suicide. Its own findings name "grooming, addiction, self-harm".

## What speaks against a big reading

- **The Senate voted before the study came out.** The 83.5 percent can't have caused the vote of June 14. Grassley read it in support of a bill of his own, S. 892.
- **The two bans were hardly in force.** A judge blocked the "indecent" ban a week after the law was signed, and the Attorney General agreed not to prosecute under the other one while the judges decided.
- **Only two bans fell.** The ban on obscene messages stayed. So did section 230, which came into the same law from members of the House who opposed Exon's way; it protects websites from being sued over what their users write.
- **The Court has since allowed age checks.** In Free Speech Coalition v. Paxton, June 27, 2025, it upheld a Texas law that makes pornography sites check age. It said that the 1996 law had swept far beyond that.
- **A chatbot bill isn't the 1996 law.** S. 3062 aims at companies and has no prison term.

More in `LIMITS.md`.

## How to check

- `python3 build/count.py --check` counts again and stops on one changed digit.
- `sources/passages.tsv` has the exact words with page and address, `sources/roll_call_263.tsv` all 100 votes by name. Four official pages are there as PDF.
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. Congressional Record, Senate, June 14, 1995: https://www.govinfo.gov/content/pkg/CREC-1995-06-14/pdf/CREC-1995-06-14-senate.pdf
2. U.S. Senate, roll call vote 263 of 1995: https://www.senate.gov/legislative/LIS/roll_call_votes/vote1041/vote_104_1_00263.htm
3. Congressional Record, Senate, June 26, 1995: https://www.govinfo.gov/content/pkg/CREC-1995-06-26/pdf/CREC-1995-06-26-senate.pdf
4. Time, cover of July 3, 1995: https://groups.csail.mit.edu/mac/classes/6.805/articles/pornscare/timecover.jpg
5. "Marketing Pornography on the Information Superhighway", Georgetown Law Journal, 1995: https://groups.csail.mit.edu/mac/classes/6.805/articles/pornscare/rimm-study/mrtext.html
6. Time, "Fire Storm on the Computer Nets", July 24, 1995: https://time.com/archive/6727668/fire-storm-on-the-computer-nets/
7. Public Law 104-104, section 502, February 8, 1996: https://www.govinfo.gov/content/pkg/PLAW-104publ104/pdf/PLAW-104publ104.pdf
8. U.S. District Court, Eastern District of Pennsylvania, ACLU v. Reno, 929 F. Supp. 824, June 11, 1996: http://www.sjgames.com/misc/CDA_opinion.html
9. Supreme Court, Reno v. ACLU, 521 U.S. 844, June 26, 1997: https://www.law.cornell.edu/supct/html/96-511.ZO.html
10. International Telecommunication Union, "Facts and Figures", November 17, 2025: https://www.itu.int/en/mediacentre/Pages/PR-2025-11-17-Facts-and-Figures.aspx
11. U.S. Senate, S. 3062, reported May 11, 2026: https://www.govinfo.gov/content/pkg/BILLS-119s3062rs/html/BILLS-119s3062rs.htm
12. S. 3062, every step: https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s3062.xml
13. Supreme Court, Free Speech Coalition v. Paxton, June 27, 2025: https://www.supremecourt.gov/opinions/24pdf/23-1122_3e04.pdf
