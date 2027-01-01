# Jensen Huang made 80 Times headlines in 31 days, Sam Bankman-Fried 23, Sam Altman 21

**From October 28 to November 27, 2026, The New York Times put Jensen Huang's name into 80 headlines. In the same number of days it put Sam Bankman-Fried's into 23 when his crypto exchange FTX collapsed in 2022, and Sam Altman's into 21 when OpenAI fired him and took him back in 2023. Videos, live pages and the Spanish edition aren't counted.**

![Three bars: Jensen Huang 80 headlines, Sam Bankman-Fried 23, Sam Altman 21, in 31 days each](CARD.png)

| | Jensen Huang, Nvidia | Sam Bankman-Fried, FTX | Sam Altman, OpenAI |
|---|---|---|---|
| The 31 days | Oct. 28 to Nov. 27, 2026 | Nov. 8 to Dec. 8, 2022 | Nov. 16 to Dec. 16, 2023 |
| **Headlines with his name, without videos** | **80** | **23** | **21** |
| The same with videos | 100 | 24 | 22 |
| Headlines with his name or his company (Nvidia; FTX or Alameda; OpenAI or ChatGPT) | 135 | 52 | 50 |
| All headlines counted on those days (without The Athletic, live pages, the Spanish edition and videos) | 5,248 | 4,883 | 3,965 |
| Share with his name | 1.52% | 0.47% | 0.53% |
| Share without Election Day | 1.91% | 0.60% | 0.53% |
| Fullest seven days | 45 | 11 | 18 |
| Seven days from the day he went | 38 | 4 | 18 |
| Fourteen days from the day he went | 63 | 8 | 20 |

Two of the three stretches hold an Election Day, November 3, 2026 and November 8, 2022, with more than a thousand headlines each on its page. So the shares are given without those days, too.

## What it means in plain words
Huang's name was in more than three times as many headlines as Bankman-Fried's. By share of all headlines it is more than three times, too. In one week, November 9 to 15, 2026, there were 45, nearly twice Bankman-Fried's whole 31 days.

Bankman-Fried was sentenced in March 2024 to 25 years in prison. The U.S. Attorney called his scheme "one of the largest financial frauds in history" and said that over $8 billion of customers' money had been stolen.

## What the 80 were about

![Huang's 80 headlines by kind: return or Trump 25, leaving 22, everything else 18, a spy or spying 6, leather jacket, comedians and plaque 6, family and therapy 3](CARD_2.png)

| Kind | Headlines | Words that decide, in this order |
|---|---|---|
| Leather jacket, TV comedians, plaque | 6 | Leather Jacket, S.N.L., Jimmy Kimmel, Seth Meyers, Plaque |
| A spy or spying | 6 | Spy, Spying, Espionage |
| Family, therapy | 3 | Wife, Daughter, Therapy |
| His return, or Trump | 25 | Return, Reinstat-, Back, Comeback, Too Big to Fire, Trump |
| His leaving | 22 | Resign-, Is Out at, Fall, Downfall, Ousted, Exit, Gone, Replac-, Brought Down, Writing on the Wall, Future as CEO |
| Everything else | 18 | none of these |

A headline goes to the first kind whose words are in it. The kinds were set after the headlines had been read. Seven of the 80 have words of two kinds, so another order would move them: two on a spy also name Trump, four of the six on the comedians and the plaque also have Back, Trump or Therapy, and one has both Resignation and Reinstatement.

## The rule of the count
The source is the Times's own site map, one page for each day. A headline counts when the man's surname is in it, or "Jensen" for Huang and "S.B.F." for Bankman-Fried. Each address counts once. Alice Huang doesn't count, nor does the comedian Jordan Jensen (with that headline it would be 81), and a wife or a daughter counts only where the headline names him, too. Opinion pieces, podcasts and graphics count, videos are counted apart. Live pages, the Spanish edition and The Athletic are left out; `LIMITS.md` has the numbers with them. The 31 days begin on the day before the first report.

## What the other side says
There was more to report on Huang: a woman suspected of spying, a resignation, the President's push to bring him back, a return, and questions from Congress. That is right, and 47 of the 80 headlines are on his leaving, his return or Trump. Altman's 31 days had a firing and a return, too, but his were over in five days.

## What speaks against a big reading
- **The three stories aren't alike.** Huang's had more events, and they went on for longer.
- **Nobody had been convicted in 2022.** The last two Bankman-Fried headlines here, of December 8, 2022, speak of an inquiry. The trial and the sentence came after these 31 days.
- **Only names in headlines.** An article on "FTX", "OpenAI" or "Nvidia" without the man's name in the headline isn't here. With the companies counted, too, it is 135 for Huang or Nvidia, 52 for Bankman-Fried or FTX and 50 for Altman or OpenAI ([all of them](sources/name_or_company.tsv)). Some of Nvidia's are on its business and not on the affair.
- **It doesn't set the Times apart.** In headlines that Techmeme listed in November 2026 on nine tech companies, the Times was 11th of the 35 newsrooms that we compared by the number that name Huang (26) and 23rd by their share (34%) (`sources/techmeme_november_2026_by_newsroom.tsv`). The number shows how big the story was, not that the Times alone made it big.
- **No motive follows from a count.** More in `LIMITS.md`.

## Sources
- The New York Times, site map, day pages, read in saved copies, January 1, 2027: https://www.nytimes.com/sitemap/
- U.S. Department of Justice, release of March 28, 2024: https://www.justice.gov/archives/opa/pr/samuel-bankman-fried-sentenced-25-years-his-orchestration-multiple-fraudulent-schemes

Addresses, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open the site map at one of the days and look for the name.

## All 124 headlines
80 for Huang, 23 for Bankman-Fried, 21 for Altman. The 22 videos are in `sources/headlines.tsv`.

| Day | Headline | Kind |
|---|---|---|
| 2026-10-29 | [Nvidia Chief, Jensen Huang, Is Seen as Target of Chinese Spy Plot](https://www.nytimes.com/2026/10/29/us/politics/nvidia-china-jensen-huang-trump.html) | a spy or spying |
| 2026-11-05 | [House G.O.P. Leaders Ask Nvidia’s Huang to Speak in Closed-Door Briefing](https://www.nytimes.com/2026/11/05/technology/house-republicans-nvidia-jensen-huang-china.html) | everything else |
| 2026-11-06 | [China’s Top Spy Agency Recruited Woman Who Targeted Jensen Huang](https://www.nytimes.com/2026/11/06/us/politics/chinese-spy-agency-nvidia-jensen-huang.html) | a spy or spying |
| 2026-11-08 | [Nvidia Opens Investigation Into Jensen Huang’s Relationship With Suspected Chinese Spy](https://www.nytimes.com/2026/11/08/technology/nvidia-investigation-jensen-huang-china.html) | a spy or spying |
| 2026-11-09 | [Is Jensen Huang Too Powerful to Be Punished by Nvidia?](https://www.nytimes.com/2026/11/09/technology/jensen-huang-affair-nvidia.html) | everything else |
| 2026-11-09 | [Nvidia’s Stock Price Drops After Investigation Into CEO Jensen Huang](https://www.nytimes.com/2026/11/09/business/nvidia-stock-price-jensen-huang-ceo.html) | everything else |
| 2026-11-09 | [Read the Memo Jensen Huang Sent to Nvidia Employees](https://www.nytimes.com/interactive/2026/11/09/business/nvidia-huang-email-memo.html) | everything else |
| 2026-11-09 | [China Rejects Espionage Claims Involving Nvidia C.E.O. Jensen Huang](https://www.nytimes.com/2026/11/09/business/jensen-huang-china-spying.html) | a spy or spying |
| 2026-11-09 | [How Indispensable Is Jensen Huang?](https://www.nytimes.com/2026/11/09/business/dealbook/nvidia-huang-spy.html) | everything else |
| 2026-11-09 | [A.I. Fueled Nvidia CEO Jensen Huang’s Elite Status, but Scandal Followed](https://www.nytimes.com/2026/11/09/technology/jensen-huang-nvidia-ai-chips-scandal.html) | everything else |
| 2026-11-10 | [Nvidia CEO Jensen Huang Told Trump He Did Not Know Chinese Woman Was Suspected Spy](https://www.nytimes.com/2026/11/09/us/politics/trump-jensen-huang-spy.html) | a spy or spying |
| 2026-11-10 | [Nvidia’s Board Has a History of Letting Jensen Huang Get His Way](https://www.nytimes.com/2026/11/10/technology/jensen-huang-nvidia-board.html) | everything else |
| 2026-11-10 | [The Jensen Huang Affair](https://www.nytimes.com/2026/11/10/podcasts/hardfork-jensen-huang-spy-affair.html) | everything else |
| 2026-11-10 | [Nvidia Hires Wachtell Lipton to Investigate CEO Jensen Huang’s Affair With Chinese Executive](https://www.nytimes.com/2026/11/10/business/nvidia-wachtell-lipton-jensen-huang.html) | everything else |
| 2026-11-10 | [Despite Denial, Trump Was Told on Trip to China About Spying on Nvidia’s Jensen Huang](https://www.nytimes.com/2026/11/10/us/politics/trump-china-trip-nvidia.html) | a spy or spying |
| 2026-11-11 | [Nvidia Scandal Puts Lori Huang, Jensen Huang’s Wife, In the Spotlight](https://www.nytimes.com/2026/11/11/technology/jensen-huang-affair-lori-huang.html) | wife, daughter, therapy |
| 2026-11-11 | [Silicon Valley Tech Allies Support Jensen Huang](https://www.nytimes.com/2026/11/11/technology/jensen-huang-affair-nvidia-support.html) | everything else |
| 2026-11-11 | [Jensen Huang Said to Have Had Relationship With Nvidia Executive Who Reports to Him](https://www.nytimes.com/2026/11/11/technology/jensen-huang-nvidia-affair.html) | everything else |
| 2026-11-11 | [Jensen Huang Betrayed the Leather Jacket Community](https://www.nytimes.com/2026/11/11/opinion/jensen-huang-leather-jacket.html) | leather jacket, TV comedians, plaque |
| 2026-11-11 | [Jensen Huang Resigns From Nvidia After Affairs](https://www.nytimes.com/2026/11/12/technology/nvidia-jensen-huang.html) | his leaving |
| 2026-11-12 | [Nvidia’s Stock Price Plummets as Board Is Said to Consider Jensen Huang’s Future as CEO](https://www.nytimes.com/2026/11/11/business/nvidia-stock-jensen-huang-ceo.html) | his leaving |
| 2026-11-12 | [What Jensen Huang’s Resignation Could Mean for A.I.](https://www.nytimes.com/2026/11/12/podcasts/the-daily/jensen-huang-nvidia-affairs.html) | his leaving |
| 2026-11-12 | [Nvidia Stock Tumbles After Jensen Huang Resigns as CEO](https://www.nytimes.com/2026/11/12/business/nvidia-stock-price-jensen-huang-ceo-affair.html) | his leaving |
| 2026-11-12 | [Wall Street Sees the Writing on the Wall for Jensen Huang](https://www.nytimes.com/2026/11/12/business/dealbook/wall-street-nvidia-huang-spy.html) | his leaving |
| 2026-11-12 | [Who Is Colette Kress, the Interim Nvidia CEO Replacing Jensen Huang?](https://www.nytimes.com/2026/11/12/business/nvidia-colette-kress-jensen-huang.html) | his leaving |
| 2026-11-12 | [Jensen Huang Scandal Timeline: Nvidia CEO’s Affairs, Resignation and Reinstatement](https://www.nytimes.com/2026/11/12/business/nvidia-jensen-huang-affairs-timeline.html) | his return, or Trump |
| 2026-11-12 | [Jensen Huang, Nvidia’s Ousted CEO, Was the Face of the A.I. Boom Powering the U.S. Economy](https://www.nytimes.com/2026/11/12/business/economy/jensen-huang-economy-nvidia-ai.html) | his leaving |
| 2026-11-12 | [Jensen Huang Joins a Growing Club: C.E.O.s Brought Down by Affairs](https://www.nytimes.com/2026/11/12/business/nvidia-jensen-huang-ceo-affairs.html) | his leaving |
| 2026-11-12 | [Jensen Huang’s Resignation From Nvidia Could Complicate Billions in Philanthropic Giving](https://www.nytimes.com/2026/11/12/technology/jensen-huang-philanthropy-nvidia.html) | his leaving |
| 2026-11-12 | [I Wrote Jensen Huang’s Biography. Here’s What Led to His Downfall.](https://www.nytimes.com/2026/11/12/opinion/jensen-huang-nvidia.html) | his leaving |
| 2026-11-12 | [Who Could Replace Jensen Huang as Nvidia’s CEO? Here Are 7 Candidates.](https://www.nytimes.com/2026/11/12/technology/jensen-huang-nvidia-successor.html) | his leaving |
| 2026-11-12 | [Jensen Huang Is Out at Nvidia](https://www.nytimes.com/2026/11/12/podcasts/hardfork-jensen-huang-resigns.html) | his leaving |
| 2026-11-12 | [With Jensen Huang Gone, the A.I. Industry Loses Its Most Powerful Backer in Washington](https://www.nytimes.com/2026/11/12/technology/huang-ai-policy-washington.html) | his leaving |
| 2026-11-13 | [Trump Had Urged Nvidia’s Jensen Huang to Fight for His Job](https://www.nytimes.com/2026/11/12/us/politics/trump-jensen-huang-nvidia.html) | his return, or Trump |
| 2026-11-13 | [Huang and Lutnick Summoned to Testify Before Congress](https://www.nytimes.com/2026/11/12/business/jensen-huang-howard-lutnick-testify-capitol-hill.html) | everything else |
| 2026-11-13 | [Jensen Huang’s Fall Is Bad for Nvidia but Good for America](https://www.nytimes.com/2026/11/13/opinion/jensen-huang-nvidia.html) | his leaving |
| 2026-11-13 | [What We Know About Jensen Huang’s Nvidia Crisis](https://www.nytimes.com/interactive/2026/11/13/technology/nvidia-jensen-huang.html) | everything else |
| 2026-11-13 | [Huang’s Downfall Could Shake the Economy, and Detainees Have Disappeared From an ICE Database](https://www.nytimes.com/2026/11/13/podcasts/the-headlines/huang-stocks-economy-ice.html) | his leaving |
| 2026-11-13 | [Jensen Huang’s Fall Costs Asia an A.I. Ambassador to the U.S.](https://www.nytimes.com/2026/11/13/business/jensen-huang-nvidia-china-asia.html) | his leaving |
| 2026-11-13 | [A Scorecard for Huang’s Exit From Nvidia](https://www.nytimes.com/2026/11/13/business/dealbook/huang-nvidia-ouster-repercussions.html) | his leaving |
| 2026-11-13 | [Jensen Huang’s Leather Jacket Isn’t Helping Him Right Now](https://www.nytimes.com/2026/11/13/style/jensen-huang-nvidia-leather-jacket-ai.html) | leather jacket, TV comedians, plaque |
| 2026-11-13 | [Jensen Huang’s Resignation From Nvidia Worries the A.I. Start-Up World](https://www.nytimes.com/2026/11/13/technology/jensen-huang-silicon-valley-start-ups.html) | his leaving |
| 2026-11-13 | [Asian Americans Share Disappointment and Fear After Jensen Huang Scandal](https://www.nytimes.com/2026/11/13/us/jensen-huang-nvidia-asian-americans.html) | everything else |
| 2026-11-14 | [The Jensen Huang Scandal Has Shocked Even Scandal-Prone Silicon Valley](https://www.nytimes.com/2026/11/14/technology/jensen-huang-nvidia-scandal-silicon-valley.html) | everything else |
| 2026-11-14 | [Jensen Huang’s Fall Is a Dark Consequence of What’s Happening in Silicon Valley](https://www.nytimes.com/2026/11/14/opinion/jensen-huang-donald-trump-silicon-valley.html) | his leaving |
| 2026-11-14 | [Tech Leaders Rally Behind Jensen Huang](https://www.nytimes.com/2026/11/14/technology/silicon-valley-nvidia-jensen-huang.html) | everything else |
| 2026-11-14 | [How Jensen Huang’s Secret Led to His Downfall at Nvidia](https://www.nytimes.com/2026/11/14/technology/jensen-huang-nvidia-board.html) | his leaving |
| 2026-11-15 | [Jensen Huang’s Downfall Brings Disbelief in Taiwan](https://www.nytimes.com/2026/11/15/business/jensen-huang-taiwan.html) | his leaving |
| 2026-11-15 | [‘S.N.L.’ Brings Back Bowen Yang as Jensen Huang](https://www.nytimes.com/2026/11/15/arts/television/saturday-night-live-john-mulaney-phoebe-bridgers.html) | leather jacket, TV comedians, plaque |
| 2026-11-16 | [Is Jensen Huang Plotting a Comeback?](https://www.nytimes.com/2026/11/16/business/dealbook/huang-comeback-nvidia.html) | his return, or Trump |
| 2026-11-16 | [Trump Says He’s Open to Reinstatement of Jensen Huang as Nvidia Chief](https://www.nytimes.com/2026/11/16/us/politics/trump-jensen-huang-nvidia.html) | his return, or Trump |
| 2026-11-16 | [Madison Huang, Jensen Huang’s Daughter, Became a Powerful Force at Nvidia](https://www.nytimes.com/2026/11/16/technology/nvidia-jensen-madison-huang.html) | wife, daughter, therapy |
| 2026-11-17 | [Jensen Huang Says He Would Return as Nvidia CEO if Asked](https://www.nytimes.com/2026/11/17/technology/jensen-huang-nvidia-statement.html) | his return, or Trump |
| 2026-11-18 | [Nvidia Has No Plans to Bring Back Jensen Huang](https://www.nytimes.com/2026/11/17/business/nvidia-earnings-jensen-huang.html) | his return, or Trump |
| 2026-11-18 | [What Nvidia’s Interim CEO, Colette Kress, Said to Employees After Jensen Huang’s Resignation](https://www.nytimes.com/2026/11/18/technology/nvidia-jensen-huang-affair-colette-kress.html) | his leaving |
| 2026-11-18 | [Jensen Huang Is Top of Mind for Tech Leaders at DealBook Summit](https://www.nytimes.com/2026/11/18/business/dealbook/jensen-huang-nvidia-tech-leaders-reaction.html) | everything else |
| 2026-11-20 | [How Jensen Huang Made Humiliation Routine at Nvidia](https://www.nytimes.com/2026/11/20/technology/jensen-huang-nvidia-culture.html) | everything else |
| 2026-11-23 | [Stocks Surge After Jensen Huang Is Reinstated as Nvidia CEO](https://www.nytimes.com/2026/11/22/business/nvidia-stock-huang-ai-sp500-markets.html) | his return, or Trump |
| 2026-11-23 | [Can Jensen Huang Return to Nvidia?](https://www.nytimes.com/2026/11/23/business/dealbook/jensen-huang-nvidia.html) | his return, or Trump |
| 2026-11-23 | [Jensen Huang Returns to Nvidia After President Trump Intervenes](https://www.nytimes.com/2026/11/23/business/nvidia-jensen-huang.html) | his return, or Trump |
| 2026-11-23 | [Jensen Huang’s Return as Nvidia CEO Feels Like Déjà Vu in Silicon Valley](https://www.nytimes.com/2026/11/23/technology/jensen-huang-nvidia-ceo-return-silicon-valley.html) | his return, or Trump |
| 2026-11-23 | [Trump Is Said to Have Pushed to Reinstate Nvidia CEO Jensen Huang](https://www.nytimes.com/2026/11/23/us/politics/trump-nvidia-huang.html) | his return, or Trump |
| 2026-11-23 | [Trump Draws Bipartisan Criticism for Pushing to Reinstate Jensen Huang as Nvidia CEO](https://www.nytimes.com/2026/11/23/us/politics/trump-nvidia-huang-congress-criticism.html) | his return, or Trump |
| 2026-11-23 | [Republicans Break With Trump Over Jensen Huang’s Reinstatement at Nvidia](https://www.nytimes.com/2026/11/23/technology/republicans-trump-jensen-huang-nvidia.html) | his return, or Trump |
| 2026-11-23 | [Jensen Huang Returns to Nvidia, Showing What Trump Will Do for AI](https://www.nytimes.com/2026/11/23/business/trump-jensen-huang-nvidia.html) | his return, or Trump |
| 2026-11-23 | [The Return of Jensen Huang](https://www.nytimes.com/2026/11/23/world/jensen-huang-return-nvidia-ukraine.html) | his return, or Trump |
| 2026-11-23 | [With Jensen Huang’s Return as C.E.O., Trump Effectively Overrode Nvidia’s Board](https://www.nytimes.com/2026/11/23/technology/jensen-huang-nvidia-board-trump.html) | his return, or Trump |
| 2026-11-23 | [Trump Pressed Nvidia to Bring Back Jensen Huang](https://www.nytimes.com/2026/11/23/briefing/trump-nvidia-jensen-huang.html) | his return, or Trump |
| 2026-11-24 | [Why Trump Put Jensen Huang Back in Charge at Nvidia](https://www.nytimes.com/2026/11/23/podcasts/why-trump-put-jensen-huang-back-in-charge-at-nvidia.html) | his return, or Trump |
| 2026-11-24 | [Jimmy Kimmel Clocks Trump’s Personal Investment in Jensen Huang](https://www.nytimes.com/2026/11/24/arts/television/jimmy-kimmel-trump-jensen-huang.html) | leather jacket, TV comedians, plaque |
| 2026-11-24 | [Too Big to Fire: Jensen Huang’s Return to Nvidia](https://www.nytimes.com/2026/11/24/podcasts/the-daily/too-big-to-fire-jensen-huangs-return-to-nvidia.html) | his return, or Trump |
| 2026-11-24 | [Why Trump Pushed to Save Jensen Huang, and Iowa Braces for a Toxic Explosion](https://www.nytimes.com/2026/11/24/podcasts/the-headlines/trump-jensen-huang-iowa-toxic-explosion.html) | his return, or Trump |
| 2026-11-24 | [For China, Jensen Huang’s Return to Nvidia Is a Mixed Blessing](https://www.nytimes.com/2026/11/24/world/asia/jensen-huang-nvidia-china.html) | his return, or Trump |
| 2026-11-24 | [How Huang’s Return Rewrote Corporate America’s Rules](https://www.nytimes.com/2026/11/24/business/dealbook/huang-nvidia-trump.html) | his return, or Trump |
| 2026-11-24 | [Jensen Huang Apologizes to Nvidia Employees, Says He Is in Therapy](https://www.nytimes.com/2026/11/24/technology/jensen-huang-apology-nvidia-ceo.html) | wife, daughter, therapy |
| 2026-11-24 | [Jensen Huang’s Startling Comeback at Nvidia](https://www.nytimes.com/2026/11/24/opinion/jensen-huang-nvidia-trump.html) | his return, or Trump |
| 2026-11-24 | [Some Critics of Jensen Huang’s Reinstatement Suggest Double Standard](https://www.nytimes.com/2026/11/24/style/jensen-huang-nvidia-women-executives.html) | his return, or Trump |
| 2026-11-24 | [Why Jensen Huang Was Reinstated at Nvidia](https://www.nytimes.com/2026/11/24/opinion/jensen-huang-nvidia-ceo-reinstated.html) | his return, or Trump |
| 2026-11-26 | [Seth Meyers Drags Jensen Huang’s Daily 90-Minute Therapy Sessions](https://www.nytimes.com/2026/11/26/arts/television/late-night-meyers-huang-therapy-fallon.html) | leather jacket, TV comedians, plaque |
| 2026-11-26 | [Jensen Huang Is Back, and So Is His Plaque at Denny’s](https://www.nytimes.com/2026/11/26/business/dennys-jensen-huang-nvidia-plaque.html) | leather jacket, TV comedians, plaque |
| 2022-11-09 | [The Fall of FTX’s Sam Bankman-Fried Puts Crypto Industry on Edge](https://www.nytimes.com/2022/11/09/technology/ftx-binance-crypto.html) |  |
| 2022-11-10 | [FTX’s Sam Bankman-Fried Says He Is Trying to Raise More Money](https://www.nytimes.com/2022/11/10/technology/ftx-crypto-exchange.html) |  |
| 2022-11-11 | [FTX Files for Bankruptcy as CEO Sam Bankman-Fried Resigns](https://www.nytimes.com/2022/11/11/business/ftx-bankruptcy.html) |  |
| 2022-11-12 | [What FTX’s Sam Bankman-Fried and J.P. Morgan Have in Common](https://www.nytimes.com/2022/11/12/business/dealbook/ftx-bankman-fried-central-banks.html) |  |
| 2022-11-14 | [How Sam Bankman-Fried’s FTX Crypto Empire Collapsed](https://www.nytimes.com/2022/11/14/technology/ftx-sam-bankman-fried-crypto-bankruptcy.html) |  |
| 2022-11-15 | [Sam Bankman-Fried and Our Faith in the Tech Whiz Kid](https://www.nytimes.com/2022/11/15/opinion/sam-bankman-fried-ftx.html) |  |
| 2022-11-18 | [Sam Bankman-Fried, The Man Who Was Supposed to Save Crypto](https://www.nytimes.com/2022/11/18/podcasts/the-daily/ftx-sam-bankman-fried-crypto.html) |  |
| 2022-11-19 | [Musk, Bezos, Bankman-Fried, Trump: It Was a Bad Week for Billionaires](https://www.nytimes.com/2022/11/19/opinion/musk-trump-bezos-bankman-fried-billionaires.html) |  |
| 2022-11-21 | [What Stage of Capitalism Is Sam Bankman-Fried?](https://www.nytimes.com/2022/11/21/opinion/business-economics/sam-bankman-fried-ftx-effective-altruism.html) |  |
| 2022-11-22 | [Inside Sam Bankman-Fried’s Quest to Win Friends and Influence People](https://www.nytimes.com/2022/11/22/business/ftx-sam-bankman-fried-influence.html) |  |
| 2022-11-29 | [‘No Cooperation’: How Sam Bankman-Fried Tried to Cling to FTX](https://www.nytimes.com/2022/11/29/technology/sam-bankman-fried-ftx-bankruptcy.html) |  |
| 2022-11-30 | [Watch a Live Interview With Sam Bankman-Fried](https://www.nytimes.com/2022/11/30/business/dealbook/ftx-sam-bankman-fried-dealbook.html) |  |
| 2022-11-30 | [Watch live as Sam Bankman-Fried speaks with DealBook.](https://www.nytimes.com/2022/11/30/business/dealbook/watch-live-as-sam-bankman-fried-speaks-with-dealbook.html) |  |
| 2022-11-30 | [Sam Bankman-Fried Blames ‘Huge Management Failures’ for FTX Collapse](https://www.nytimes.com/2022/11/30/business/sam-bankman-fried-ftx-collapse.html) |  |
| 2022-12-01 | [Sam Bankman-Fried Addresses His Parents, Net Worth and More](https://www.nytimes.com/2022/11/30/business/dealbook/sam-bankman-fried-parents-net-worth.html) |  |
| 2022-12-01 | [Sam Bankman-Fried Continues to Speak About FTX Despite Lawyer’s Advice](https://www.nytimes.com/2022/11/30/business/dealbook/sam-bankman-fried-lawyers.html) |  |
| 2022-12-01 | [Sam Bankman-Fried Interview: Read the Transcript](https://www.nytimes.com/2022/12/01/business/dealbook/sam-bankman-fried-dealbook-interview-transcript.html) |  |
| 2022-12-01 | [How the Collapse of Sam Bankman-Fried’s Crypto Empire Has Disrupted A.I.](https://www.nytimes.com/2022/12/01/technology/sam-bankman-fried-crypto-artificial-intelligence.html) |  |
| 2022-12-01 | [Everything We Learned From FTX Founder Sam Bankman-Fried’s Interview](https://www.nytimes.com/2022/12/01/business/sam-bankman-fried-interview-sbf-ftx.html) |  |
| 2022-12-01 | [DealBook Summit Highlights: Sam Bankman-Fried, Mark Zuckerberg and More](https://www.nytimes.com/2022/12/01/business/dealbook/sam-bankman-fried-mark-zuckerberg-reed-hastings-sbf-summit.html) |  |
| 2022-12-02 | [Elon’s Two-Day War with Apple + How to Beat an A.I. Censor + S.B.F.’s ‘Bad Month’](https://www.nytimes.com/2022/12/02/podcasts/hard-fork-apple-elon-musk-sbf-ftx.html) |  |
| 2022-12-08 | [FTX Founder Sam Bankman-Fried Faces Market Manipulation Inquiry](https://www.nytimes.com/2022/12/07/business/ftx-sbf-crypto-market-investigation.html) |  |
| 2022-12-08 | [Sam Bankman-Fried Faces Federal Inquiry Into Market Manipulation](https://www.nytimes.com/2022/12/08/business/dealbook/bankman-fried-market-manipulation-terrausd-luna.html) |  |
| 2023-11-17 | [Sam Altman, OpenAI’s CEO, Is Ousted by Company’s Board](https://www.nytimes.com/2023/11/17/technology/openai-sam-altman-ousted.html) |  |
| 2023-11-18 | [Emergency Pod: Sam Altman is Out at Open AI](https://www.nytimes.com/2023/11/18/podcasts/hard-fork-sam-altman.html) |  |
| 2023-11-18 | [What We Know About Sam Altman’s Ouster From OpenAI](https://www.nytimes.com/2023/11/18/technology/sam-altman-open-ai.html) |  |
| 2023-11-18 | [The Fear and Tension That Led to Sam Altman’s Ouster at OpenAI](https://www.nytimes.com/2023/11/18/technology/open-ai-sam-altman-what-happened.html) |  |
| 2023-11-19 | [Sam Altman Is Said to Be Discussing Return to OpenAI With Company’s Board](https://www.nytimes.com/2023/11/18/technology/sam-altman-openai-board.html) |  |
| 2023-11-19 | [Talks to Bring Sam Altman Back to OpenAI Stretch Through Weekend](https://www.nytimes.com/2023/11/19/technology/sam-altman-openai-board.html) |  |
| 2023-11-20 | [Microsoft Hires Sam Altman Hours After OpenAI Rejects His Return](https://www.nytimes.com/2023/11/20/business/openai-altman-ceo-not-returning.html) |  |
| 2023-11-20 | [Sam Altman’s Ouster at OpenAI Scrambles the A.I. Power Dynamic](https://www.nytimes.com/2023/11/20/business/dealbook/sam-altman-openai-microsoft-google-ai.html) |  |
| 2023-11-20 | [Who Is Emmett Shear, the OpenAI Interim C.E.O. Replacing Sam Altman?](https://www.nytimes.com/2023/11/20/business/emmett-shear-openai-interim-chief-executive.html) |  |
| 2023-11-21 | [Mayhem at OpenAI + Our Interview With Sam Altman](https://www.nytimes.com/2023/11/20/podcasts/mayhem-at-openai-our-interview-with-sam-altman.html) |  |
| 2023-11-21 | [‘I Think We’re Heading Toward the Best World Ever’: An Interview With Sam Altman](https://www.nytimes.com/2023/11/20/podcasts/hard-fork-sam-altman-transcript.html) |  |
| 2023-11-21 | [Before Altman’s Ouster, OpenAI’s Board Was Divided and Feuding](https://www.nytimes.com/2023/11/21/technology/openai-altman-board-fight.html) |  |
| 2023-11-22 | [Sam Altman Is Reinstated as OpenAI’s Chief Executive](https://www.nytimes.com/2023/11/22/technology/openai-sam-altman-returns.html) |  |
| 2023-11-22 | [The Fallout From Sam Altman’s Return to OpenAI](https://www.nytimes.com/2023/11/22/business/dealbook/openai-altman-microsoft-board.html) |  |
| 2023-11-22 | [Five Days of Chaos: How Sam Altman Returned to OpenAI](https://www.nytimes.com/2023/11/22/technology/how-sam-altman-returned-openai.html) |  |
| 2023-11-23 | [Sam Altman Rehired at OpenAI](https://www.nytimes.com/2023/11/22/podcasts/hard-fork-altman-openai-rehired.html) |  |
| 2023-11-23 | [Sam Altman Is Back at OpenAI. I Have a Question for Him.](https://www.nytimes.com/2023/11/23/opinion/sam-altman-openai.html) |  |
| 2023-11-23 | [Sam Altman Spoke of the Future. Then His Changed.](https://www.nytimes.com/2023/11/23/insider/sam-altman-open-ai-reporting.html) |  |
| 2023-11-28 | [Weekly Student News Quiz: Cease Fire, Sam Altman, C.T.E.](https://www.nytimes.com/interactive/2023/11/28/learning/28StudentNewsQuiz.html) |  |
| 2023-11-30 | [Back at OpenAI, Sam Altman Outlines the Company’s Priorities](https://www.nytimes.com/2023/11/29/technology/openai-sam-altman-plans.html) |  |
| 2023-12-02 | [Sam Altman, Sugarcoating the Apocalypse](https://www.nytimes.com/2023/12/02/opinion/ai-sam-altman-openai.html) |  |
