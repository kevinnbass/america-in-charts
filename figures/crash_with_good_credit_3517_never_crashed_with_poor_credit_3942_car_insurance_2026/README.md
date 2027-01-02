# Crash with good credit: $3,517. Never crash, with poor credit: $3,942. Car insurance in 2026

**The typical yearly price of full car insurance for a 35-year-old is $3,517 after a crash of the driver's own fault, if the driver has good credit. With a clean record and poor credit it is $3,942. The same careful driver with good credit: $2,362. So poor credit adds $1,580 a year, and a crash adds $1,155. Three states don't allow prices based on credit: California, Hawaii and Massachusetts.**

![Three bars from zero, typical yearly price of full car insurance: clean record and good credit $2,362, just crashed and good credit $3,517, never crashed and poor credit $3,942](CARD.png)

![Two bars from zero: a crash adds $1,155 a year, poor credit with a clean record adds $1,580. Three states don't allow it: California, Hawaii, Massachusetts](CARD_2.png)

## The numbers

Typical yearly prices for a 35-year-old, NerdWallet's December 2026 analysis:

| Record | Credit | Full coverage | More than clean and good | Minimum coverage |
|---|---|---|---|---|
| Clean | good | $2,362 | | $651 |
| One speeding ticket | good | $3,032 | $670 | $846 |
| One crash, own fault | good | $3,517 | $1,155 | $955 |
| **Clean** | **poor** | **$3,942** | **$1,580** | **$1,034** |
| One drunk driving offense | good | $4,436 | $2,074 | $1,238 |

The drunk driver pays more than the careful driver with poor credit. The driver who caused a crash pays less.

| Place | Prices based on credit | Full coverage, clean record |
|---|---|---|
| United States | in most states | $2,362 |
| California | not allowed | $1,897 |
| Hawaii | not allowed | $1,975 |
| Massachusetts | not allowed | $1,867 |

An older analysis, by the Consumer Federation of America in 2023, has the same pattern for the coverage that states require. Safe drivers with excellent credit: $470 a year. With poor credit: $1,012.

## What it means

Insurers put a driver's credit into the price. They use a score made from the credit report, much like the score that a bank uses. Two people with the same car, the same age and the same clean record get two prices.

Nobody in government orders this. The companies do it, and most states let them. The Consumer Federation names the three states that forbid it and writes that "the other 47 states and the District of Columbia allow its use, with very few limitations."

Massachusetts put the ban into its law: "rates shall not be based, in whole or in part, on any credit information relating to an insured". Hawaii's law names the "credit bureau rating" in one list with race, creed, age and sex.

In Texas a bill filed on December 3, 2026, House Bill 1368, would forbid it for car and home insurance.

## When credit counts again, and who can ask for an exception

The National Council of Insurance Legislators, a group of state lawmakers, wrote a model law that states can adopt or change. Under the model:

- A score may be up to 36 months old. The company may look sooner, at any renewal.
- At the yearly renewal a customer may ask for a new price based on current credit, once in twelve months.
- A customer whose credit was hurt by a serious illness, a death in the family, a divorce, identity theft or the loss of a job for three months or more may ask in writing for an exception.
- Collection accounts marked as medical may not count against the customer.

Each state's own law decides. The state's insurance department can say what applies there.

## What the other side says

- **People with poor credit file more claims.** The Texas Department of Insurance counted about 2 million policies in 2004 and wrote: "as the credit scores improve, the frequency decreases, i.e. people have fewer accidents or claims."
- **It holds with other things counted.** The department's second report, of January 2005, says that "credit score was related to claim experience even after considering other commonly used rating variables". The worst tenth by credit had 1.5 to 2 times the claims experience of the best tenth. The Supreme Court of Texas quotes it in a ruling of 2011.
- **It helps people with good credit.** Without credit in the price, some of them would pay more.

## Race, income and age

The Texas department compared credit scores person by person. "The average credit scores for Whites and Asians are better than those for Blacks and Hispanics." The report adds: "In addition, Blacks and Hispanics tend to be over-represented in the worse credit score categories and under-represented in the better credit score categories." Drivers of 30 and younger had the worst average scores. Scores tended to be better where incomes were higher, with smaller differences than between racial and ethnic groups.

## What speaks against a big reading

- **These are sample prices, not bills.** They are middle values out of insurers' rates for one car, a 2023 Toyota Camry.
- **The crash is a small one.** It did $10,000 in property damage and hurt nobody. A worse crash can cost more.
- **Companies differ.** One may add little for poor credit, another a lot.
- **The link to claims is real in the Texas data.** The price gap of 67 percent is not out of line with a claims gap of 1.5 to 2 times between the worst and the best tenth. Whether a careful driver should pay for it is a question of fairness.
- **Lower prices in the three states have many causes.** The table does not show that the ban lowers prices.

More in `LIMITS.md`.

## Files and how to check

- `tables/`: the prices, the three states, the older analysis and the quotations. `sources/`: the rows and passages that they are made from.
- `python3 build/count.py --check` counts again and stops on one changed digit.
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. NerdWallet, "Average Car Insurance Cost in 2026", December 2026 analysis: https://www.nerdwallet.com/insurance/auto/average-car-insurance-cost
2. Texas Department of Insurance, "Use of Credit Information by Insurers in Texas", December 30, 2004: https://www.tdi.texas.gov/reports/documents/creditrpt04.pdf
3. Supreme Court of Texas, Ojo v. Farmers Group, Inc., No. 10-0245, May 27, 2011, with passages of the department's second report: https://www.courtlistener.com/opinion/5281370/ojo-v-farmers-group-inc/
4. Massachusetts General Laws, Chapter 175E, Section 4: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXXII/Chapter175E/Section4
5. Supreme Court of Hawaii, Allstate Insurance Co. v. Schmidt, April 16, 2004, with the Hawaii law, section 431:10C-207: https://www.courtlistener.com/opinion/2572529/allstate-insurance-co-v-schmidt/
6. Consumer Federation of America, "The One Hundred Percent Penalty", July 31, 2023: https://consumerfed.org/news/reports/the-one-hundred-percent-penalty-how-auto-insurers-use-of-credit-information-increases-premiums-for-safe-drivers-and-perpetuates-racial-inequality/
7. National Council of Insurance Legislators, model act on credit information, June 2025: https://ncoil.org/wp-content/uploads/2025/06/NCOIL-Credit-Model-June-2025.pdf
8. Insurance Business, on House Bill 1368 in Texas, December 2026: https://www.insurancebusinessmag.com/us/news/risk-compliance-legal/texas-bill-would-kill-credit-scores-in-personal-insurance-pricing-600328.aspx
