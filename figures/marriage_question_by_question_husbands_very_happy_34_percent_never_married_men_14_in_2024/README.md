# Is marriage good for a man? Question by question: 34% of husbands very happy, 14% of men who never married

**In 2024, 34% of American husbands aged 25 to 54 said they were very happy, and 14% of the men who never married. At 55 to 64 the husband in the middle had $312,000 to his own name, the man who never married $40,000. Of the men who first married from 2000 to 2004, 37% had seen that marriage end in divorce by 2025.**

![Table: husbands and never-married men. Very happy 34% and 14%. Pay $80,000 and $40,000. Net worth near 60 $312,000 and $40,000. Years left at 65, 18.6 and 16.4. A year without sex 2% and 23%](CARD.png)

| Question | Answer | Who is counted | Source |
|---|---|---|---|
| Do half of all marriages end in divorce? | 49%, then 37% so far | Men first married 1985 to 1989, and 2000 to 2004, by 2025 | Census Bureau, SIPP 2025, our count |
| Is divorce rising? | 13.5 for every 1,000 married women, the lowest since 1969 | Women who divorced in the year before the survey of 2025 | Bowling Green State University |
| Who wants out? | The wife, 69% | 92 marriages that ended, 2009 to 2015, a shared wish counted as half | Rosenfeld |
| Do husbands live longer? | 18.6 more years at 65, unmarried men 16.4 | 164,597 men and women on Medicare, 2012 to 2014 | Jia and Lubetkin |
| Do husbands earn more? | $80,000 and $39,800 | Middle pay in 2025, ages 45 to 54, men without pay included | Census Bureau, CPS 2026, our count |
| Is it the marriage? | Mostly who marries | American men, 1979 to 2012 | Ludwig and Brüderl |
| Are husbands happier? | 34% and 14% very happy; husbands and divorced men together 32% | Ages 25 to 54, 2024 | General Social Survey, our count |
| Who has money near 60? | Husbands $312,305, divorced $57,840, never married $40,100, every man who ever married $235,780 | Middle net worth, his own share, ages 55 to 64 | Census Bureau, SIPP 2025, our count |
| Does divorce take the house and half? | North Carolina: an equal split of what was built up in the marriage, unless a judge finds that unfair. What he owned before stays his | One state's law | G.S. 50-20 |
| Who gets the children? | The mother, 75% | Children under 18 who live with one divorced parent, 2026 | Census Bureau, CPS 2026, our count |
| Is custody shared? | A court gave the parents shared physical custody after 34% of divorces | Divorces of 2010 to 2014, as the parents told it | Meyer, Carlson and Alam |
| Does the sex stop? | No sex in a year: 2% and 23% | Ages 25 to 54, surveys of 2021, 2022 and 2024 | General Social Survey, our count |
| What keeps a marriage together? | His full-time job: 2.5% divorced within a year with it, 3.3% without | Couples married since 1975, a model | Killewald |

![Bar chart: net worth of the man in the middle at 55 to 64. Husbands $312,000, divorced $58,000, never married $40,000](CARD_2.png)

## Divorce, by the year of the wedding
| First married | Ended in divorce by 2025 | Margin | Still together | Men asked |
|---|---|---|---|---|
| 1970 to 1974 | 42.3% | 3.3 | 46.2% | 739 |
| 1975 to 1979 | 45.9% | 3.5 | 45.1% | 752 |
| 1980 to 1984 | 47.1% | 3.2 | 43.8% | 794 |
| 1985 to 1989 | 48.6% | 3.7 | 45.6% | 714 |
| 1990 to 1994 | 48.1% | 3.6 | 45.1% | 662 |
| 1995 to 1999 | 40.3% | 3.4 | 52.9% | 688 |
| 2000 to 2004 | 37.0% | 3.7 | 59.8% | 671 |
| 2005 to 2009 | 24.0% | 3.1 | 71.1% | 651 |
| 2010 to 2014 | 17.7% | 2.9 | 79.7% | 649 |
| 2015 to 2019 | 9.3% | 1.9 | 87.7% | 701 |

The younger marriages have had less time to fail, so their numbers will rise. An earlier Census Bureau report gives a fairer comparison: of the men first married from 1985 to 1989, 54.1% reached a 20th anniversary. Of those married from 2000 to 2004, 59.8% were still together after 20 to 25 years.

## What it means in plain words
Young men hear about the divorce. They hear less about the men who stayed. The men who stayed are happier, have more money and live longer than the men who never married. Part of that is the kind of man who marries, and the papers say so. Putting the divorced men back in doesn't close the gap.

## What the other side says
- **Half do fail.** For men who married in the 1980s and early 1990s it's close to half. Philip Cohen, a sociologist, worked out in 2016 that 52.7% of marriages would end in divorce if the numbers of 2010 to 2012 never changed. Since then divorce has become rarer.
- **She's the one who leaves.** More often, yes. In couples who weren't married, the wish to split was about even.
- **He loses the children.** Mostly they live with her. That is the hardest number here.
- **It's only who marries.** For pay, the study says so. For health, three economists found that about half of the gap at ages 55 to 59 remains after that is taken out, and nothing below age 40. For life satisfaction, a British study still found the married ahead after counting how satisfied they had been before.

## What speaks against a big reading
- None of the counts here shows that the wedding caused the difference. Men who marry tend to have better health and faster rising pay to begin with.
- "Never married" includes men who live with a partner.
- The net worth numbers have wide margins: $72,000 for husbands, $34,000 for divorced men, $32,000 for never-married men. Divorced and never-married men are too close to rank.
- In 2024 alone, sex once a week or more was about even: 44% of husbands and 42% of never-married men. Over the three surveys it was 53% and 40%.
- The 69% rests on 92 marriages, with a range from 61% to 78%.

More: [LIMITS.md](LIMITS.md).

## Sources
Addresses, days and checksums: [sources.tsv](sources.tsv). The sentences used, word for word: [sources/passages.tsv](sources/passages.tsv).

## How to check
```
python3 build/count.py --check
sha256sum -c MANIFEST.sha256
```
The first line makes every table again from `sources/` and tests the numbers of this page. `python3 build/read_surveys.py FOLDER OUT` takes the rows out of the public survey files again (needs pandas). `python3 build/draw.py` draws the cards (needs Pillow).
