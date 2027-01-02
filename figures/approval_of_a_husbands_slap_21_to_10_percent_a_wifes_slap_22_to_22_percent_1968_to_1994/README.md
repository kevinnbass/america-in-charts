# Approval of a husband's slap fell from 21 to 10 percent, of a wife's slap it stayed at 22, 1968 to 1994

**In 1968, 21 of 100 American adults could imagine a situation in which they'd approve of a husband slapping his wife, and 22 of 100 could for a wife slapping her husband. In 1994 it was 10 for the husband and still 22 for the wife.**

![Approval of a husband slapping his wife: 21 percent in 1968, 13 in 1985, 12 in 1992, 10 in 1994. Approval of a wife slapping her husband: 22 percent in 1968 and in 1994](CARD.png)

| Survey | Adults asked | A husband slaps his wife | A wife slaps her husband |
|---|---|---|---|
| 1968 | 1,176 | **21%** | **22%** |
| 1985 | 6,002 | 13% | not given, "has not declined" |
| 1992 | 1,970 | 12% | not given, "has not declined" |
| 1994 | 524 | **10%** | **22%** |

The questions were: "Are there any situations that you can imagine in which you would approve of a husband slapping his wife's face?" and the same for "a wife slapping her husband's face".

## What it means in plain words
In 1968 the two slaps were judged nearly alike. By the mid-1990s half as many adults could approve of his. For hers, as many could as before.

Men were the milder judges of the wife's slap in 1968:

| Who answered in 1968 | A husband slaps his wife | A wife slaps her husband |
|---|---|---|
| Men | 25% | 26% |
| Women | 16% | 19% |

In New York State, 1,200 adults at six places were asked in early 2000 what the law says. Each slap was put to half of them.

![New York State, 2000: 64 of 100 said that a husband's slap is against the law, 40 of 100 said so of a wife's slap](CARD_2.png)

| A slap during an argument | Against the law: yes | No | Don't know | Domestic violence: yes |
|---|---|---|---|---|
| A husband slaps his wife | **64%** | 7% | 29% | 91% |
| A wife slaps her husband | **40%** | 17% | 43% | 82% |

## What the other side says
Women are hurt far more often and worse. The author of the later surveys, Murray Straus, says so himself: "women, on average, suffer much more frequent and more severe injury (physical, economic, and psychological) than men". In the same paper he writes that "Assaults by women are a crime and a serious social problem", that assaults by men are "likely to be even more morally reprehensible because they result in injury so much more often than women", and that "an even greater wrong does not excuse the lesser wrong".

## What speaks against a big reading
- **The surveys are old.** The last one is from the mid-1990s. These numbers say nothing about opinion in later years.
- **The question asks for any situation at all.** A yes doesn't mean that somebody likes slapping or finds it normal. In all the numbers given here, fewer than one adult in four said yes.
- **The last survey is small:** 524 adults, so the 10 can be off by about 3 points and the 22 by about 4.
- **The numbers come from summaries,** two of them by the author himself, not from the full table in the 1997 book. They differ by a point here and there. More in `LIMITS.md`.
- **In New York most people called both slaps domestic violence,** 91 and 82 of 100. Much of the gap on the law is "don't know".
- **No cause is in these papers.** They don't test why one number fell and the other didn't.

Another national survey, 5,238 adults, published in 2001, points the same way: "Participants were more accepting of women hitting men".

## Sources
- Martin S. Fiebert, "References Examining Assaults by Women on Their Spouses or Male Partners: An Annotated Bibliography", entries for Straus (1995) and for Straus, Kaufman Kantor and Moore (1994): http://www.fact.on.ca/Info/dom/martinfi.htm
- Murray A. Straus, "The Controversy Over Domestic Violence By Women", copy at the Zur Institute: https://www.zurinstitute.com/online/fb3/
- Marlene Moses, "The Role of Psychology in Family Law over the Last 50 Years", Tennessee Bar Journal, September 1, 2013: https://tba.org/?blAction=showEntry&blogEntry=15159&pg=LawBlog
- Murray A. Straus, "Normative and Behavioral Aspects of Violence Between Spouses", March 15, 1977, revised December 12, 1978, p. 3: https://www.ojp.gov/pdffiles1/Digitization/60104NCJRS.pdf
- Report on abused wives in Maryland, with the men's and women's answers of 1968 on a husband's slap: https://www.ojp.gov/pdffiles1/Digitization/57464NCJRS.pdf
- Bonnie E. Carlson and Alissa Pollitz Worden, "Public Opinion about Domestic Violence", February 5, 2001, table 3.1, p. 63: https://www.ojp.gov/pdffiles1/nij/grants/198319.pdf
- Thomas R. Simon and others, "Attitudinal acceptance of intimate partner violence among U.S. adults", Violence and Victims, 2001, abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:11345473&resultType=core&format=json

Addresses, days and checksums: `sources.tsv`. The passages word for word: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: the men's and women's answers of 1968 lie around the whole survey's, (25 + 16) / 2 = 20.5 and (26 + 19) / 2 = 22.5.
