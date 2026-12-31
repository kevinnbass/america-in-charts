# Biden's Air Force bought a $144,000 New York Times subscription, with cooking and games

On September 29, 2022, the Air Force signed a contract with The New York Times for $144,000. The contract says what was in it: "NYT DIGITAL NEWSPAPER, COOKING, AND GAMES SUBSCRIPTION". It ran for one year. No federal agency on USAspending.gov, the government's own list of contracts, signed for more with the Times that year.

![Ten bars, one for each agency with New York Times contracts in budget year 2022: Air Force $144,000, Securities and Exchange Commission $67,783, White House $37,398, down to the Smithsonian with $6,552](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md)

## All ten agencies

Contracts signed or renewed with The New York Times Company from October 2021 to September 2022, after cancellations: $394,928 in all.

| Agency | Dollars | What the record says |
|---|---:|---|
| Air Force | $144,000 | "NYT DIGITAL NEWSPAPER, COOKING, AND GAMES SUBSCRIPTION" |
| Securities and Exchange Commission | $67,783 | legal notices |
| White House (Executive Office of the President) | $37,398 | "NY TIMES.COM ACCESS, ENTERPRISE ACCESS SUBSCRIPTION" |
| Army, for West Point | $36,062 | "NY TIMES ONLINE SITE ACCESS SUBSCRIPTION" |
| Treasury Department | $30,893 | "SUBSCRIPTION CONTRACT WITH THE NEW YORK TIMES" |
| State Department | $28,647 | names no purpose |
| Consumer Financial Protection Bureau, through Treasury | $18,132 | "ENTERPRISE DIGITAL ACCESS TO NYTIMES ONLINE" |
| Commodity Futures Trading Commission | $13,042 | "ONLINE SUBSCRIPTION TO THE NEW YORK TIMES." |
| Justice Department | $12,419 | "NEW YORK TIMES, DELIVERED" |
| Smithsonian Institution | $6,552 | "ONE-YEAR SITE LICENSE TO ACCESS THE NEW YORK TIMES WEBSITE" |

Every contract action, with its number, day and offices: [tables/contracts_budget_year_2022.tsv](tables/contracts_budget_year_2022.tsv). The same for the calendar year: [tables/contracts_calendar_year_2022.tsv](tables/contracts_calendar_year_2022.tsv).

## Congress paid more

Congress isn't on that list. The House of Representatives alone paid the Times $206,541 in the same twelve months, by its own books. That is why the card says "agency". Every payment: [tables/house_payments_budget_year_2022.tsv](tables/house_payments_budget_year_2022.tsv).

## Who paid for the Air Force's contract

The Air Force signed. The money came from an office of the Pentagon, "MILITARY COMMUNITY & FAMILY POLICY".

## Sources

All opened on December 31, 2026.

- USAspending.gov, the Air Force contract FA860422PB032: https://www.usaspending.gov/award/CONT_AWD_FA860422PB032_9700_-NONE-_-NONE-/
- USAspending.gov, all contract actions with the Times: https://api.usaspending.gov/api/v2/search/spending_by_transaction/ (it answers when [this question](sources/usaspending_question.json) is sent with it)
- House of Representatives, Statement of Disbursements, four quarterly files: https://www.house.gov/the-house-explained/open-government/statement-of-disbursements/archive

Each file with its address, day and checksum: [sources.tsv](sources.tsv).

## How to check

```
python3 -IB build/count.py
python3 -IB build/count.py --papers FOLDER
python3 -IB build/draw.py OUT.png
sha256sum -c MANIFEST.sha256
```

The first adds up the tables and tests the numbers on this page. The second takes a folder with the original files, named as in `sources.tsv`, and compares every contract action and the House's total with them. The third draws the card again (needs Pillow).
