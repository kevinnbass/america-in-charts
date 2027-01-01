# The UN has a day for toilets and none for men or boys

**On January 1, 2027, the United Nations list of international days and weeks had 249 entries. Thirteen are days named for women or girls. One is for toilets. None is named for men, boys or fathers.**

![Calendar of the year with the thirteen UN days for women or girls marked, World Toilet Day on November 19 marked, and zero days for men or boys](CARD.png)

| Named for | Entries |
|---|---|
| Women or girls | 13 |
| Toilets | 1 |
| Men, boys or fathers | 0 |
| Other days | 224 |
| Weeks | 11 |
| Whole list | 249 |

**The rule.** A day counts for women and girls if its official name says women, girl, female or widow. A day counts for men and boys if its name says men, man, boy, male, father, husband or widower. Weeks are counted apart. Every entry with its group: `tables/2_the_whole_list_sorted.tsv`.

## The thirteen days
| Date | Name on the UN's list |
|---|---|
| February 6 | International Day of Zero Tolerance to Female Genital Mutilation |
| February 11 | International Day of Women and Girls in Science |
| March 8 | International Women's Day |
| March 10 | International Day of Women Judges |
| April 23 | International Girls in ICT Day [ITU] |
| June 23 | International Widows' Day |
| June 24 | International Day of Women in Diplomacy |
| July 25 | International Day of Women and Girls of African Descent |
| September 5 | International Day of the World's Indigenous Women and Girls |
| October 11 | International Day of the Girl Child |
| October 15 | International Day of Rural Women |
| November 25 | International Day for the Elimination of Violence against Women |
| December 19 | International Day of Recognition for Women Searchers of Missing Persons |

ICT stands for information and communication technology. World Tuna Day (May 2), the International Day of the Markhor, a wild goat (May 24), and the International Day of Potato (May 30) are on the same list.

## November 19
International Men's Day is November 19. Its own site says that a history lecturer at the University of the West Indies in Trinidad and Tobago founded it in 1999. It isn't on the UN's list. On July 24, 2013 the UN General Assembly decided "to designate 19 November as World Toilet Day in the context of Sanitation for All". The resolution says that events for World Toilet Day were already held on that date in many countries. It doesn't mention men's day.

The UN's page for World Toilet Day 2026 says that the day "is about sanitation and gender equality". It says women or girls 26 times, men once and boys not at all. The one line with men: "Women must help shape sanitation solutions, working alongside men to design, manage and deliver services that work for everybody." Every line that was counted: `sources/toilet_day_page_lines_with_women_girls_men_boys.tsv`.

## In the American States
![Map of the 50 States: 38 had an official commission, council or office for women in January 2023, none had one for all boys and men](CARD_2.png)

In January 2023 the Brookings Institution listed an official body for women in 38 of the 50 States and in Washington, D.C. It wrote: "Currently, there are no governmental commissions working on behalf of boys and men in any U.S. states." Every State: `tables/5_states_with_a_body_for_women_january_2023.tsv`.

Virginia's Commission on the Status of Women was created by an act of its legislature and appointed in September 1970. Virginia's Boys and Men Advisory Commission was created in 2026. Its first report says that it has "a statutory expiration date of July 1, 2029".

## Why it matters
The UN's Office on Drugs and Crime estimates that about 458,000 people were victims of intentional homicide in 2021. 81 percent were men and boys, 19 percent women and girls. The UN has a day against violence against women, November 25. It has none for violence against men.

**Women fare badly in the same report.** They are hit hardest at home: partners or family members were behind 56 percent of the killings of women and girls and about 11 percent of the killings of men and boys.

## What the other side says
- Toilets are no joke. The UN says that 3.4 billion people live without safe sanitation, and that women and girls suffer most from it.
- Days for women exist because women had fewer rights and still have fewer in many countries.
- Men and boys are in the days for everybody: parents, families, children, youth, human rights.
- A day on a calendar changes little by itself.

## What speaks against a big reading
- The count goes by names. With another rule it changes: one men's group counts fifteen days for women and girls. Five names that could be added, two more that only carry the word mother (a day for languages and one for the planet), and eight that come near men and boys, stand in `tables/4_names_that_could_be_argued.tsv`.
- The Global Day of Parents (June 1) honors fathers and mothers together. World Children's Day (November 20) is for boys and girls together.
- The Brookings list is of 2023 and is no official count. Florida had a council for Black men and boys by law, and Washington, D.C. had an office for fathers, men and boys. More in `LIMITS.md`.

## Sources
- **The calendar:** United Nations, List of International Days and Weeks: https://www.un.org/en/observances/list-days-weeks
- **Toilet day, the page:** https://www.un.org/en/observances/toilet-day
- **Toilet day, the resolution:** A/RES/67/291, July 24, 2013: https://docs.un.org/en/A/RES/67/291
- **Men's day:** https://internationalmensday.com/
- **The States:** Brookings Institution, January 13, 2023: https://www.brookings.edu/articles/the-case-for-a-commission-on-boys-and-men-will-washington-state-lead-the-way/
- **Virginia 1970:** House Document 4, 1972, foreword: https://rga.lis.virginia.gov/Published/1972/HD4
- **Virginia 2026:** Report Document 591, page 4: https://rga.lis.virginia.gov/Published/2026/RD591/PDF
- **Virginia, both bodies:** American Institute for Boys and Men, 2026: https://aibm.org/policy/from-awareness-to-action-boys-and-men-in-u-s-policy/
- **Other counts:** the States, May 19, 2025: https://ncfm.org/2025/05/news/discrimination-news/discrimination-against-men-news/ncfm-v-california-noted-in-u-s-state-commissions-on-men-and-women/ ; the UN days, November 19, 2026: https://internationalmensday.com/wp-content/uploads/2026/11/ICMB-Global-State-of-Men-and-Boys-Report-2026-US-Letter.pdf
- **New Hampshire:** National Coalition For Men, April 2010: https://ncfm.org/2010/04/action/ncfm-opposes-eliminating-the-new-hampshire-commission-on-status-of-men/
- **Florida:** Florida Statutes 2023, section 16.615: https://www.flsenate.gov/laws/statutes/2023/16.615
- **Homicide:** UN Office on Drugs and Crime, Global Study on Homicide 2023, executive summary, pp. 28 and 33: https://www.unodc.org/documents/data-and-analysis/gsh/2023/GSH23_ExSum.pdf

The passages, word for word: `sources/passages.tsv`. Every address, day and checksum: `sources.tsv`.

## How to check
`python3 build/count.py --check` counts the list, the States and the words again and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open the UN's list and search the page for "men", "boy" and "father".
