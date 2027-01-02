# Who sponsors The New York Times: Qatar Debate, Gilead, U.S. Bank, Saint-Gobain, Exxon

**On January 22, 2025 "The New York Times Debate" was on the program in Davos with the motion "This House believes it is time for the U.S. to step aside". Its sponsor was Qatar Debate, a center founded by the Qatar Foundation. Gilead, U.S. Bank and Saint-Gobain have sponsored events of the Times as well, and Exxon ran a 12-week campaign in it. An award entry for that campaign says what working with the Times ensured: "authenticity, credibility and relevance".**

![Five sponsors, what each sponsored or bought at The New York Times, and one public record on each](CARD.png)

| Sponsor | What it sponsored or bought | When | One public record on the sponsor |
|---|---|---|---|
| Qatar Debate | "The New York Times Debate" in Davos | January 22, 2025 | The motion: "This House believes it is time for the U.S. to step aside" |
| Gilead Sciences | The Times's first Well Festival, as a premier sponsor | May 7, 2025, named as sponsor on April 15 | $202 million settlement of kickback claims, announced on April 29, 2025 |
| U.S. Bank | The Times's DealBook Summit, as an associate sponsor | 2022, 2023, 2024, 2025 and 2026 | Fined $37.5 million on July 28, 2022 over accounts and cards opened without the customers' knowledge and consent |
| Saint-Gobain | A "New York Times editorial dinner" on housing and sustainable construction | September 22, 2024 | Its plant in Hoosick Falls, New York, was put on the federal National Priorities List in July 2017 |
| Exxon | The 12-week campaign "Unexpected Energy" on the Times's platforms | from September 2018 | Its own presentation of August 2018: "still decades away from the scale we need" |

## What two payers say in their tax returns

| Payer | Year | Paid to | For what, in the return's words | Dollars |
|---|---|---|---|---|
| Museum of Modern Art | July 2022 to June 2023 | The New York Times Company | Advertising | 1,288,313 |
| National Confectioners Association | April 2020 to March 2021 | New York Times Digital | Halloween campaign services | 215,466 |

In that same year a critic of the Times reviewed the museum's show "Just Above Midtown". The candy makers' campaign was a paid post made with the Times's ad studio, a guide to a safe Halloween.

## What the money bought, in the words of an award entry

![The award entry for Exxon's campaign: "ensured authenticity, credibility and relevance", and its budget, $5,000,000](CARD_2.png)

The staff of the majority of the House Committee on Natural Resources printed the entry in September 2022. It calls the Times "a trustworthy publication" and lists a "first-ever consecutive 'Science Times' print takeover", an article in journalistic style, audio spots in the podcast "The Daily", online ads and videos. The budget line: "$5,000,000 (confidential information, if possible, not to be shared) – included media placement and creative production".

## What it means
The Times sells sponsorships of its stages and space for ads to companies and bodies that also appear in its news. It ran a story on Gilead in July 2023 and on Exxon's algae fuel in July 2009. "Sells its name" is the post's opinion on that business.

## What the other side says
- The Times names the sponsors in its own releases.
- It had a written rule for its events. The Caravan quoted it in December 2017: "Sponsors or underwriters will not have any influence over the content or who appears on an editorial stage". And: "In situations where a solo sponsor might undercut The Times's goal of impartiality, multiple sponsors will be found."
- Paid posts are labeled. The label on one of 2019 said: "The news and editorial staffs of The New York Times had no role in this post's creation" (as printed by DeSmog).

## What speaks against a big reading
- **It is not claimed that a sponsor changed a story or chose a word.**
- **A debate has two sides.** The program also asks if the United States still has "the economic, political and cultural cachet to remain a key player on the world stage". Qatar Tribune reports a team for American leadership and a team against it, and names no winner. The program says that an organizer named Debatable curated the debate. It doesn't say who chose the motion.
- **Gilead was named as a sponsor two weeks before its settlement was announced.** It was a civil settlement, with admissions by Gilead, on conduct from 2011 to 2017.
- **U.S. Bank's order is over.** The Consumer Financial Protection Bureau ended it on August 21, 2025.
- **Saint-Gobain isn't alone in Hoosick Falls.** It agreed to the cleanup order with New York State together with Honeywell.
- **Exxon's presentation goes on:** "But, fundamentals are driving our research and recent results are driving our enthusiasm." The campaign said that algae and farm waste "could one day" fuel a sustainable energy future. It is not claimed that the Times knew of the presentation.
- **$5 million was the whole budget**, with production, and not only what the Times received.

More in `LIMITS.md`.

## Files and how to check
- `tables/`: the sponsors with the public records, the two payments, and 29 short quotations with their addresses.
- `sources/`: what the tables are made from, and the two entries out of the tax returns.
- `python3 build/count.py --check` makes the tables again and stops on a change of one digit.
- `python3 build/draw.py` draws both cards (needs Pillow).
- `sources.tsv`: every paper with its address and checksum.

## Sources
1. Kite Insights, Davos 2025: https://kiteinsights.com/issues-that-matter/kite-insights-at-davos-2025
2. QatarDebate Center: https://www.qatardebate.org/about-qatardebate/
3. Qatar Tribune, January 26, 2025: https://www.qatar-tribune.com/article/160112/nation/qatar-debate-center-the-new-york-times-davos-debates-deliberate-on-global-leadership-of-the-us
4. The Caravan, December 1, 2017: https://caravanmagazine.in/perspectives/high-profile-events-news-organisations-damage-journalistic-independence
5. KFF Health News, July 24, 2023: https://kffhealthnews.org/morning-breakout/gilead-accused-of-slow-walking-hiv-cure-for-more-profit/
6. The New York Times Company, the Well Festival: https://www.nytco.com/press/announcing-additional-well-festival-interviewees/
7. U.S. Attorney, Southern District of New York: https://www.justice.gov/usao-sdny/pr/us-attorney-announces-202-million-settlement-gilead-sciences-using-speaker-programs
8. Consumer Federation of America, page 9: https://consumerfed.org/wp-content/uploads/2025/10/10.15.25-CFPB-Repeat-Offender-Enforcement-Cases.pdf
9. The New York Times Company, the five DealBook releases: addresses in `sources.tsv`
10. Kite Insights, Climate Week 2024: https://kiteinsights.com/issues-that-matter/kite-insights-at-climate-week-nyc
11. New York State, Hoosick Falls: https://dec.ny.gov/environmental-protection/site-cleanup/regional-remediation-project-information/region-4/hoosick-falls-area
12. The two tax returns, in the archives of the Internal Revenue Service: addresses in `sources.tsv`
13. The Art Newspaper, November 4, 2022: https://www.theartnewspaper.com/2022/11/04/the-big-review-just-above-midtown
14. Illustrator's page on the candy makers' paid post: https://janet-mac.com/halloween-tips-tricks-treats
15. Center for Climate Integrity: https://climateintegrity.org/uploads/media/Big-Oil-Climate-Ads-2025.pdf
16. House Committee on Oversight and Reform, Exxon's papers, PDF page 109: https://oversightdemocrats.house.gov/sites/evo-subsites/democrats-oversight.house.gov/files/2022/FossilFuelDocumentsForRelease.pdf
17. House Committee on Natural Resources, majority staff: https://democrats-naturalresources.house.gov/imo/media/doc/2022.09.14%20Hearing%20Report_PR%20Firms%20Preventing%20Action%20on%20Climate%20Change1.pdf
18. DeSmog on the Times's ad studio: https://www.desmog.com/t-brand-studio/
