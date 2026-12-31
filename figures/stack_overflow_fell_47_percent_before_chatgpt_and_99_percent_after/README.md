# Stack Overflow's questions fell 47% before ChatGPT and 99% after

March 2014 led with 207,169 Stack Overflow questions still online. November 2022 had 109,119, a fall of 47%. ChatGPT came out on the last day of that month.

October 2026 had 836, a fall of 99% from November 2022.

![Questions asked on Stack Overflow each month, 2008 to 2026](CARD.png)

Stack Overflow is a website where programmers ask each other for help. Counted are questions that were still on the site on November 28, 2026. Deleted ones are left out.

## The fall counted six ways

| How | Then | November 2022 | Fall before | Last | Fall after |
|---|---:|---:|---:|---:|---:|
| One month, from the peak | 207,169 | 109,119 | 47% | 836 | 99% |
| The same from the public dump | 207,169 | 109,120 | 47% | 1,041 | 99% |
| Twelve months, from the busiest twelve | 2,233,476 | 1,350,491 | 40% | 28,944 | 98% |
| One month with deleted ones, from March 2017 | 298,552 | 198,949 | 33% | 2,177 | 99% |
| One month with deleted ones, from May 2020 | 302,381 | 198,949 | 34% | 2,177 | 99% |
| Twelve months with deleted ones, from 2017 | 3,157,603 | 2,376,309 | 25% | 69,034 | 97% |

The last month is October 2026 in the first and third row, September 2026 in the others. The busiest twelve months ended in May 2016. The series with deleted questions begins in January 2017. Every month: `tables/1_questions_by_month.tsv`.

About as many questions remained from November 2011 as from November 2022: 108,425 and 109,119. Of the questions posted in August 2008, the first full month on record, 3,744 were still online.

GitHub launched a limited preview of its AI code helper Copilot on June 29, 2021. June 2021 had 128,912 questions still online, 38% below the peak.

## What speaks against a big reading
- **Most of the speed came after ChatGPT.** The fall from the peak to the launch took eight years and eight months. The fall after it took less than four. A steady percentage decline fitted to the monthly counts from March 2017 to November 2022, carried on, gives about 82,000 questions for October 2026. The count is 836. The 82,000 is our own estimate.
- **Part of the early fall is deletion.** With deleted questions the fall from March 2017 to November 2022 is 33%. Without them it is 46%.
- **The peak is one month.** Whole years give 40%.
- **It wasn't a steady slide.** The spring of 2020 brought questions back to 186,374 in May. From there they fell 41% in thirty months.
- **A study in PNAS Nexus** put the loss of activity within six months of ChatGPT at 25%, relative to Russian and Chinese programming forums and two math forums. Access to ChatGPT was limited in Russia and China, and ChatGPT did less well at mathematics. Activity means questions and answers together. John Pospisil's study of the public dump puts new questions 72% below what comparable sites predict, on average from December 2022 to September 2026.
- **The owner blames AI.** Prosus wrote down Stack Overflow's goodwill by $280 million in the year to March 2026 and names the disruption caused by generative AI.
- **This is one website.** Chegg, a homework site, reported 8.2 million subscribers for 2022, 5% more than the year before, and 6.6 million for 2024, 14% fewer than the year before. Chegg bought the language app Busuu in January 2022. In the quarter ChatGPT came out, Chegg Services had 5 million subscribers, up 8% from a year earlier.

## The company is still in business

| Stack Overflow, million dollars | Revenue | Adjusted operating result |
|---|---:|---:|
| Year to March 2025 | 115 | -22 |
| Year to March 2026 | 129 | 1 |
| Six months to September 2025 | 65 | 3 |
| Six months to September 2026 | 57 | 5 |

## Sources
- Questions by month: DataHub, from the Stack Exchange API, November 28, 2026: https://datahub.io/core/stack-overflow-questions
- The second count, and deleted questions: John Pospisil, from the Stack Exchange data dump of September 30, 2026, and the Stack Exchange Data Explorer: https://huggingface.co/datasets/audiofreak7/stackoverflow-decline-panels-2026q3
- His study: https://github.com/johnpospisil/stackoverflow-decline
- Copilot, June 29, 2021: https://github.blog/news-insights/product-news/introducing-github-copilot-ai-pair-programmer/
- The company on itself, April 26, 2018: https://stackoverflow.blog/2018/04/26/stack-overflow-isnt-very-welcoming-its-time-for-that-to-change/
- The study in PNAS Nexus, told by its institute: https://www.inet.ox.ac.uk/news/new-study-reveals-impact-of-chatgpt-on-public-knowledge-sharing
- An early version of the study, July 2023, with the forums it compares: https://arxiv.org/abs/2307.07367
- The owner, year to March 2026: https://www.prosus.com/~/media/Files/P/prosus-corp-v2/results-reports-and-events-archive/annual-report/2026/prosus-financial-results-fy26-booklet.pdf
- The owner, six months to September 2026: https://www.prosus.com/~/media/Files/P/prosus-corp-v2/results-reports-and-events-archive/latest-results/hy2027/hy2027-consolidated-financial-statements.pdf
- Chegg's releases for 2022 and 2024: https://markets.financialcontent.com/ms.intelvalue/article/bizwire-2023-2-6-chegg-reports-2022-earnings-and-gives-2023-guidance and https://markets.financialcontent.com/ms.intelvalue/article/bizwire-2025-2-24-chegg-reports-2024-fourth-quarter-and-full-year-financial-results

All addresses with days and checksums: `sources.tsv`. The counts are under CC BY-SA 4.0: Stack Overflow question counts from the Stack Exchange API (https://stackoverflow.com), collected by DataHub, and John Pospisil's panels.

## How to check
```
python3 build/count.py --check
sha256sum -c MANIFEST.sha256
```
The check rebuilds five tables. It compares monthly counts with saved API replies and, through 2022, with the dump. It checks sets of figures in the opening and first table and looks for five figures in ALT.txt. `python3 build/count.py --papers FOLDER` counts again from the whole saved sources and looks up the owner's, the study's and Chegg's numbers there. `python3 build/draw.py` draws the card (needs Pillow).

More: [LIMITS.md](LIMITS.md).
