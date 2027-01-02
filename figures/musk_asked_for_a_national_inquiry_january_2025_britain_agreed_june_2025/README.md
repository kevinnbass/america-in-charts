# "Demagogy" in January, a national inquiry in June

**On January 3, 2025, Elon Musk wrote on X about Britain's grooming gangs: "National inquiry now!" On January 6 a New York Times columnist called his campaign "Dishonest Demagogy". On June 14, 2025, the same newspaper reported that Britain's prime minister "has reversed his position on the need for a national investigation into the abuse scandal, after criticism by Elon Musk".**

Grooming gangs are groups of men who win children's trust and then sexually exploit them. The title and the first line of the post are an opinion.

![Two sentences of The New York Times under each other: Opinion, January 6, 2025, Dishonest Demagogy; and June 14, 2025, The prime minister has reversed his position on the need for a national investigation into the abuse scandal, after criticism by Elon Musk](CARD.png)

## The days

| Day | Who | The words | Where |
|---|---|---|---|
| January 3, 2025 | Elon Musk | "National inquiry now!" | [X](https://x.com/elonmusk/status/1875160691151409643) |
| January 6, 2025 | A New York Times columnist, Opinion | "Dishonest Demagogy" | [headline of the column](https://www.nytimes.com/2025/01/06/opinion/elon-musk-britain-sex-trafficking.html) |
| January 8, 2025 | Prime Minister Keir Starmer | "A further inquiry would take us to 2031." | [House of Commons, column 836](https://www.theyworkforyou.com/debates/?id=2025-01-08b.835.7) |
| June 14, 2025 | The New York Times | "The prime minister has reversed his position on the need for a national investigation into the abuse scandal, after criticism by Elon Musk." | [sentence under the headline](https://www.nytimes.com/2025/06/14/world/europe/britain-child-sex-abuse-inquiry.html) |
| June 16, 2025 | Home Secretary Yvette Cooper | "We agree, and we will set up a national inquiry to that effect." | [House of Commons, column 25](https://www.theyworkforyou.com/debates/?id=2025-06-16b.25.0) |

From the column to the article of June: 159 days.

## What the audit found

Louise Casey wrote the National Audit for the government. It came out in June 2025.

- Page 125, on who the men were: "we found many examples of organisations avoiding the topic altogether for fear of appearing racist, raising community tensions or causing community cohesion problems."
- Page 134, on an investigation into how South Yorkshire Police handled child sexual abuse in Rotherham from 1997 to 2013: "It confirmed that despite 265 separate allegations being made by more than 50 complainants no officer lost their job."
- Page 135: "across years of failure, no single individual has been held accountable for what everyone accepts were injustices."
- Page 150, Recommendation 2: "A national police operation and national inquiry".

The Home Secretary told Parliament on June 16, 2025, that "organisations that should have protected children and punished offenders looked the other way".

![265 allegations, no officer lost their job: the passage of the audit, and the outcomes in 13 cases that the police watchdog lists](CARD_2.png)

| What the police watchdog lists | Cases |
|---|---:|
| No further action, the officer had retired | 7 |
| Words of advice | 3 |
| Written warning, one of them final | 2 |
| Dismissed by the panel, no case to answer | 1 |
| All | 13 |

## What the other side says

- **The column was about more than an inquiry.** It calls the crimes real, and it calls what officials did cowardice. What it attacks is how Musk went after British ministers. The line under its headline reads: "The billionaire is exploiting old atrocities to undermine his perceived enemies." On the refusal of an inquiry that the town of Oldham had asked for, the columnist writes: "I have no idea whether this was the right decision".
- **The government says that it followed the audit.** The Home Office writes that the inquiry was set up in response to Casey's Recommendation 2. The prime minister said that he accepted her recommendation, and that she had first thought a full national inquiry unnecessary and then changed her mind.
- **The prime minister gave a reason in January.** The last national inquiry had taken seven years. Victims he had met wanted action and not a delay, he said, and others saw it differently.

## What speaks against a big reading

- **"After" isn't "because of".** The Times's sentence puts Musk's criticism before the reversal. Casey's audit stood between the two. The same article says that the issue was "brought back to public attention by the tech billionaire Elon Musk in vitriolic social media posts".
- **It is a narrower inquiry than the last one.** The Home Secretary told Parliament on June 16, 2025, that Casey "is not recommending another overarching inquiry of the kind conducted by Professor Alexis Jay" and wants it limited in time.
- **Musk wasn't alone.** The leader of the opposition, Kemi Badenoch, called for a full national inquiry in the same days. So had survivors.
- **Right about one thing.** The post says that Musk was right that a national inquiry was needed. It doesn't say that each of his posts on British ministers was right.
- **One is Opinion, one is news.** A columnist speaks for the column and not for the whole newspaper.
- **The 265 allegations weren't all upheld.** The watchdog decided on 164 and upheld 43. The other 101 were about named officers and went another way.
- **Casey also wrote** that national data are too poor for a statement on the ethnicity of the perpetrators, and that Rotherham's council is now "a completely different council".

More in `LIMITS.md`.

## Files and how to check

- `tables/timeline.tsv`: the quotations with day, place and address. `tables/officers.tsv`: the outcomes in the 13 cases.
- `sources.tsv`: the sources. `sources/quotations.tsv` and `sources/watchdog_annex_c.tsv`: what the tables are made from. `sources/casey_page_134_passage.png`: the passage of the audit, cut after "job."
- `python3 build/count.py --check` makes the tables again and stops on a change. With `casey=FILE` and so on it looks up each quotation in a file that you saved yourself.
- `python3 build/draw.py` draws the cards (needs Pillow).

## Sources

1. House of Commons, "Child Sexual Exploitation: Casey Report", June 16, 2025: https://www.theyworkforyou.com/debates/?id=2025-06-16b.25.0
2. Elon Musk, January 3, 2025: https://x.com/elonmusk/status/1875160691151409643 ; printed the same day by Fox News, here at WZDM: https://www.wzdm.com/2025/01/03/elon-musk-demands-uk-act-on-grooming-gang-scandal-amid-growing-calls-for-probe-national-inquiry-now/
3. The New York Times, Opinion, "Elon Musk's Dishonest Demagogy on Grooming Gangs", January 6, 2025: https://www.nytimes.com/2025/01/06/opinion/elon-musk-britain-sex-trafficking.html
4. House of Commons, "Engagements", January 8, 2025: https://www.theyworkforyou.com/debates/?id=2025-01-08b.835.7
5. The New York Times, "Britain Agrees to Open New Inquiry Into Child Sex Abuse", June 14, 2025: https://www.nytimes.com/2025/06/14/world/europe/britain-child-sex-abuse-inquiry.html
6. Louise Casey, National Audit on Group-Based Child Sexual Exploitation and Abuse, June 2025: https://assets.publishing.service.gov.uk/media/685559d05225e4ed0bf3ce54/National_Audit_on_Group-based_Child_Sexual_Exploitation_and_Abuse.pdf
7. Independent Office for Police Conduct, Operation Linden, Executive Summary, 2022, Annex C: https://www.policeconduct.gov.uk/sites/default/files/documents/Operation-Linden-Executive-Summary.pdf
8. Home Office, Independent Inquiry into Grooming Gangs, updated March 31, 2026: https://www.gov.uk/government/collections/independent-inquiry-into-grooming-gangs

The audit and the watchdog's summary are Crown copyright, used under the Open Government Licence v3.0. Words from Parliament are used under the Open Parliament Licence.
