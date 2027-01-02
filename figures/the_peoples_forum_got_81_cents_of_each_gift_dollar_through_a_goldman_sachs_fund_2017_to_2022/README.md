# The People's Forum got 81 cents of each gift dollar through a Goldman Sachs fund, 2017 to 2022

**The People's Forum, a left-wing center in New York whose co-director hosted an evening with Cuba's president in 2023, reported $27.7 million in gifts for 2017 to 2022. $22.44 million of it, 80.9%, came through one charity: the Goldman Sachs Philanthropy Fund. A client of such a fund names the charity, and the public tax return doesn't name the client.**

![Gifts to The People's Forum by year, 2017 to 2022, with the part from the Goldman Sachs Philanthropy Fund](CARD.png)

| Year | From the fund | All gifts that The People's Forum reported | Share from the fund |
|---|---|---|---|
| 2017 | $2,500,000 | $3,975,734 | 62.9% |
| 2018 | $4,400,000 | $4,411,800 | 99.7% |
| 2019 | $12,000,000 | $15,026,419 | 79.9% |
| 2020 | $0 | $10,502 | 0.0% |
| 2021 | $0 | $292,922 | 0.0% |
| 2022 | $3,540,000 | $4,012,601 | 88.2% |
| **2017 to 2022** | **$22,440,000** | **$27,729,978** | **80.9%** |

The same fund sent checks to four more groups. All five, 2017 to 2023:

| Group | Dollars as printed | Yearly checks | In dollars of 2022 |
|---|---|---|---|
| Justice and Education Fund | $68,773,701 | 6 | $73.3 million |
| The People's Forum | $22,440,000 | 4 | $25.4 million |
| Tricontinental | $16,760,000 | 4 | $18.7 million |
| CODEPINK | $1,330,000 | 7 | $1.5 million |
| BreakThrough BT Media | $1,098,000 | 2 | $1.1 million |
| **All five** | **$110,401,701** | **23** | **$120.0 million** |

Every check with its year, return number and printed purpose: `sources/fund_checks.tsv`. By year: `tables/2_five_groups_by_year_dollars_as_printed.tsv`. Dollars of 2022 use the yearly averages of the Consumer Price Index.

## What it means
The fund is a donor-advised fund. The Internal Revenue Service (IRS) says that the giver keeps "advisory privileges" over the money and that the charity which runs the fund has legal control over it. The IRS also says that such a charity is generally not required to disclose the names of its givers. So the public return shows the bank's name and the group's name, and not the giver's.

In 2020 and 2021 the fund's returns list no check for The People's Forum. The gifts that the group reported fell to $10,502 and $292,922.

The return for 2023 carries a new name: GS Donor Advised Philanthropy Fund for Wealth Management Inc. The tax number is the same.

## Who the client was, and who says it
- **The People's Forum**, post of December 21, 2021, as a letter of Senator Chuck Grassley prints it: "A few years ago we met Roy Singham, a Marxist comrade who sold his company & donated most of his wealth to non-profits that focus on political education, culture & internationalism."
- **The House Committee on Ways and Means**, letter of July 21, 2026: "over $22 million flowed from Mr. Singham's donor-advised fund to The People's Forum". It cites a Fox News report for the sum. For Tricontinental it writes "over $16 million", for BreakThrough News $1,098,000. Those sums agree with the returns counted here.
- The same letter says that "in early 2024, Goldman Sachs terminated the donor-advised fund". The fund's return for 2024 lists no check for the five groups.
- The committee's letters print no sum from that account for the Justice and Education Fund or for CODEPINK. The letter of May 4, 2026 calls the Justice and Education Fund one of the "channels linked to Mr. Singham".

## What the groups did that concerns Cuba
- **The People's Forum.** A group that had traveled with it was among nearly 300 visitors who met President Miguel Díaz-Canel in Havana on May 1, 2023. Its co-director Manolo De Los Santos spoke there and, as Cuba's state press reports it, promised to "organize a different political project in the United States". The State Department's report of July 20, 2026, read in a copy on a journalist's site, calls the Forum an organizer of that trip. On September 23, 2023 De Los Santos was the host of an evening in New York at which Díaz-Canel spoke. The evening was given by the Let Cuba Live Coalition.
- **CODEPINK.** Its tax return for April 2022 to March 2023 lists a program called "END THE CUBA BLOCKADE". The fund's return for 2022 gives the purpose of its $150,000 as "ENVIRONMENT & ANIMAL PROTECTION", and CODEPINK lists a program on war and the climate, too, "WAR IS NOT GREEN". Neither return says which program the money went to.
- **Justice and Education Fund.** In 2018 it paid $48,479 for a ten-day workshop abroad "WITH AN EVALUATION OF THE OUTCOMES OF THE CUBAN REVOLUTION". De Los Santos was on its board in each return from 2018 to 2023.
- **Tricontinental.** Its executive director spoke at the evening of September 23, 2023.
- **BreakThrough BT Media** runs the news outlet BreakThrough News.

![What the fund sent to each of the five groups, 2017 to 2023, with a word on each of them](CARD_2.png)

## What the other side says
- **Goldman Sachs**, as a letter of the National Institute for Workers' Rights of May 29, 2024 quotes its spokesperson: "Goldman Sachs has never contributed to the People's Forum", and the gifts were "not GS money". The institute disagrees: it says that the fund has control over the money.
- **The People's Forum:** its lawyers told the House committee that the questions attack rights under the First Amendment and likened them to a "witch-hunt". The committee's letters of May 4 and July 21, 2026 report the first point, the letter of July 21 the word.

## What speaks against a big reading
- The checks are general money. No return says that they were given for Cuba, and the groups work on many subjects.
- The large check of 2019 could carry the group for years, so a year with few gifts needn't mean that it was in need. It spent $2.8 million in 2020 and had $14.7 million left at the end of that year.
- 81% is the share of gifts over six years. In 2020 and 2021 it was zero.
- A gift to a charity is legal, and such funds are, too.
- More in `LIMITS.md`.

## Sources
- **Tax returns:** the files that the groups sent to the IRS, one address for each return in `sources.tsv`.
- **The House committee:** https://waysandmeans.house.gov/wp-content/uploads/2026/07/Subpoenas-to-The-Peoples-Forum-BreakThrough-News-Tricontinental.pdf and https://waysandmeans.house.gov/wp-content/uploads/2026/05/050426-Letters-to-The-Peoples-Forum-BreakThrough-News-Tricontinental.pdf
- **How such a fund works:** https://www.irs.gov/charities-non-profits/charitable-organizations/donor-advised-funds
- **The words used here, each with its place:** `sources/passages.tsv`

## How to check
`python3 build/count.py --check` counts again from `sources/` and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open a return of the fund from `sources.tsv` and search for the tax number 611844780, which is The People's Forum.
