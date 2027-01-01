# For 49 years: tomato plant yes, hot chicken no

**From October 1, 1977, to December 23, 2026, the food stamp law barred hot food that is ready to eat, so food stamps (today SNAP) could not pay for a hot roast chicken at the grocery store. The same law let them pay for seeds and plants that grow food, such as a tomato plant, and has done so since 1973. The same chicken, sold cold, was allowed, and so was live shellfish, such as a lobster. The farm law signed on December 23, 2026, takes one hot food out of the ban: hot rotisserie chicken.**

![The Agriculture Department's two lists side by side, allowed and not allowed, with the lines on seeds and plants and on hot foods marked, and below them the old ban with the four new words](CARD.png)

## The numbers

| What | Value | Where |
|---|---|---|
| Seeds and plants come into the law | August 10, 1973 | Public Law 93-86, section 3(l), 87 Stat. 248 |
| Hot foods are barred | September 29, 1977, in force October 1, 1977 | Public Law 95-113, 91 Stat. 959; effective date in the notes to 7 U.S.C. 2012 |
| Hot rotisserie chicken is let in | December 23, 2026 | H.R. 11270, section 4101 |
| Full years of the ban until then | 49 | counted from the two days |
| Full years of seeds and plants until then | 53 | counted from the two days |
| Words that let the chicken in | 4: "hot rotisserie chicken and" | H.R. 11270, section 4101(1)(A) |
| House vote on the chicken alone, in an earlier bill | 384 to 35, April 30, 2026 | H.R. 7567, amendment 186, roll call 145 |
| House vote on the whole farm bill | 376 to 43, December 11, 2026 | House Committee on Agriculture |
| Senate vote on the whole farm bill | 88 to 9, December 18, 2026 | House Committee on Agriculture |
| States where hot food was allowed for a time after disasters | 8 (5 in 2025, 3 in 2026), 19 approvals | the department's state pages |

## The law in its own words

**1973:** food "shall also include seeds and plants for use in gardens to produce food for the personal consumption of the eligible household".

**1977:** food means "any food or food product for home consumption except alcoholic beverages, tobacco, and hot foods or hot food products ready for immediate consumption other than those authorized pursuant to clauses (3), (4), and (5) of this subsection".

**2026:** the law is amended "by inserting "hot rotisserie chicken and" before "those authorized"".

## What it means in plain words

Two things had to come together for the ban: the food was hot, and it was ready to eat. A roast chicken that had cooled down and was sold to take home was neither barred by the law nor by the department's list, which allows "Meat, poultry, and fish" and bars "Foods that are hot at the point of sale." At the counter, the heat decided.

The department's list bars live animals, "except shellfish, fish removed from water, and animals slaughtered prior to pick-up from the store". A lobster is shellfish.

The law and the list say "seeds and plants". The tomato plant is an example; neither text names it.

## How the department spoke about hot food

![Two passages of the Agriculture Department: the Federal Register of 2016 on chicken strips fried for a dollar, and the notice to stores of October 2021](CARD_2.png)

In the Federal Register of December 15, 2016, page 90683, the department gives the example of a firm that takes SNAP benefits for cold, breaded chicken strips and then offers to fry them "at the cost of one dollar in cash". It writes: "Such a firm is taking advantage of a loophole in order to sell hot food and operate as a restaurant within the Program."

Its notice to stores of October 2021 says: "Even if a customer says it is an emergency, or they do not have other money to pay for it, do not accept SNAP benefits for items that are not allowed, including: Hot Food". Alcohol, tobacco, gasoline and other things follow on the same list.

## What the other side says

- Food stamps are meant for groceries that a household prepares at home. A witness told a House committee so on June 7, 2023: the cost of preparing a rotisserie chicken is "baked into the cost of that product, which is not the intention of SNAP". The rule of 1977 drew its line at heat, though, and not at cooking: a chicken that was cooked and then cooled was allowed.
- The department applied the law that Congress wrote. The ban is in the law itself.

## What speaks against a big reading

- **The ban had exceptions from the start.** The law of 1977 allowed certain prepared meals, such as those at senior centers, meals delivered to people who can't cook, and meals in treatment programs. Later laws added more.
- **The department allowed hot food after disasters**, for a limited time and area: in 2025 in Alaska, California, Kentucky, New Mexico and Texas, in 2026 in Hawaii, Louisiana and West Virginia.
- **The new law is narrow.** It names hot rotisserie chicken and no other hot food.
- **The new law also cuts the other way for stores.** Hot foods and prepared foods don't count as staple foods when a store has to show that it carries enough groceries.
- **Nothing here counts purchases.** The texts say what was allowed, not how often anybody bought it.

More in `LIMITS.md`.

## Files and how to check

- `tables/1_the_two_lists.tsv`: both lists of the department, every line.
- `tables/2_the_law_1973_1977_2026.tsv`: what changed on which day, word for word.
- `tables/3_hot_food_after_disasters_2025_2026.tsv`: state, event, number and days of the approvals.
- `tables/4_votes_2026.tsv`: the three votes.
- `sources.tsv`: every official file with its address and sha256. `sources/`: the passages and rows taken out of them.
- `python3 build/count.py --check` makes the tables again, counts again and stops on one changed digit or word. With `list=FILE`, `notice=FILE` or `rule_2016=FILE` it also looks up each passage in an official page that you saved yourself.
- `python3 build/draw.py` draws the cards (needs Pillow).

## Sources

1. Public Law 93-86, August 10, 1973: https://www.govinfo.gov/content/pkg/STATUTE-87/pdf/STATUTE-87-Pg221.pdf
2. Public Law 95-113, September 29, 1977: https://www.govinfo.gov/content/pkg/STATUTE-91/pdf/STATUTE-91-Pg913.pdf
3. U.S. Code, 2023 edition, 7 U.S.C. 2012, with notes on the amendments: https://www.govinfo.gov/content/pkg/USCODE-2023-title7/html/USCODE-2023-title7-chap51-sec2012.htm
4. Food and Nutrition Act of 2008, as amended through July 4, 2025: https://www.govinfo.gov/content/pkg/COMPS-10331/pdf/COMPS-10331.pdf
5. H.R. 11270, Farm, Food, and National Security Act of 2026, text as passed: https://www.govinfo.gov/content/pkg/BILLS-119hr11270enr/uslm/BILLS-119hr11270enr.xml
6. U.S. Department of Agriculture, "What Can SNAP Buy?", November 4, 2026: https://www.fns.usda.gov/snap/eligible-food-items
7. U.S. Department of Agriculture, "SNAP Retailer Notice - Allowable Items", October 2021: https://www.fns.usda.gov/snap/retailer/training/notice/ineligibles
8. U.S. Department of Agriculture, final rule of December 15, 2016, 81 Federal Register 90675: https://www.govinfo.gov/content/pkg/FR-2016-12-15/html/2016-29837.htm
9. House Committee on Agriculture, December 23, 2026: https://agriculture.house.gov/news/documentsingle.aspx?DocumentID=8309
10. Status of H.R. 7567, the earlier farm bill: https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119hr7567.xml
11. U.S. Department of Agriculture, disaster pages: https://www.fns.usda.gov/disaster
12. House Committee on Agriculture, hearing of June 7, 2023: https://www.govinfo.gov/content/pkg/CHRG-118hhrg53146/html/CHRG-118hhrg53146.htm
