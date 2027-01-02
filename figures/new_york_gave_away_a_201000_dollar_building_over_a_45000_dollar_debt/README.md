# New York City took a $201,000 building over a $45,000 debt and gave it away

**McConnell Dorce had owned a building in Brooklyn for decades. By the city's own count $45,132.73 was owed on it when a court let the city take it in November 2017. The city's own tax roll put the building at $201,000. The city handed it to a partner "free of charge", and it accepted his payments after the foreclosure. It says that it refunded them.**

![A footnote of the appeals court on the payments, and two bars: the debt of $45,132.73 and the building's value of $201,000](CARD.png)

[The card in words](ALT.txt) · [Limits](LIMITS.md)

## The numbers

| What | Dollars | Where it stands |
|---|---:|---|
| Debt to the city, by its own count | $45,132.73 | Appeals court, p. 15 |
| Market value on the city's final tax roll for 2017/18 | $201,000 | [The roll, year by year](sources/tax_roll_one_building.tsv) |
| The debt as a share of the value | 22.5 percent | computed |
| The value against the debt | 4.5 times | computed |

## What happened

| When | What | Where |
|---|---|---|
| 1977 | Dorce becomes the owner, by the court's account. The deed register first has him as the buyer in a deed of August 18, 1981, from two other Dorces | p. 14, deed register |
| 2012 | The mortgage is paid off | p. 14 |
| After 2012 | Water and sewer charges stay open. He says that he agreed on installments | p. 14 |
| November 2017 | Judgment of foreclosure | p. 15 |
| September 6, 2018 | The Commissioner of Finance signs the building over to the partner, Neighborhood Restore. Until this deed Dorce was still the owner by law | deed register |
| September 2018 | He learns of it. Until then he had gone on paying, he says, "because he was not aware that he was no longer the owner" | pp. 15-16 |
| 2027 | The roll has the partner, Neighborhood Restore, as the owner | tax roll |

## What the court wrote

- On the program: the buildings go "free of charge to designated partners", and "there is no mechanism for them to receive compensation for any value of their property in excess of their tax liability once the transfer is complete" (p. 4, in 2021).
- On the way out before that: an owner who answers can claim "substantial equity in the property over the value of the lien and demand that the property be sold with any surplus value paid to the interested party" (p. 10). After the judgment there are four months to pay or to agree on installments.
- On the payments: "The City concedes that it accepted payments made by Dorce after it had already foreclosed on the property, but contends that those payments were eventually refunded to Dorce" (footnote 10).

## What it means

The city was owed money and had a right to collect it. It took the whole building. An owner who didn't speak up in time got nothing for the part above the debt, and this owner says that he never heard of the case.

## What the other side says

- The city and its partners "deny that they did anything wrong", says the notice to the owners. "The Court did not decide whether the Plaintiffs or the Defendants are right."
- An owner could ask for a sale and get the surplus before the building was handed over. Nobody answered for this building, the court writes (p. 15).
- The payments were refunded, says the city.
- Residents don't lose their homes, says the city. They "become rent-stabilized tenants in a properly maintained building".

## What speaks against a big reading

- **Most facts on Dorce come from his complaint.** At that stage the court takes them as true.
- **The judgment says that the steps of notice were done.** He says that no notice reached him.
- **The settlement isn't final.** $60 million for the owners of 64 buildings still needs a judge's approval.
- **The tax roll's value is the city's estimate**, not a price that somebody paid.

More in [LIMITS.md](LIMITS.md).

## Sources

1. U.S. Court of Appeals for the Second Circuit, Dorce v. City of New York, No. 20-1809, June 23, 2021: https://www.govinfo.gov/content/pkg/USCOURTS-ca2-20-01809/pdf/USCOURTS-ca2-20-01809-0.pdf
2. New York City Department of Finance, property values, final rolls 2010/11 to 2018/19: https://data.cityofnewyork.us/d/yjxr-fw8i
3. The same, rolls for 2023 to 2027: https://data.cityofnewyork.us/d/8y4t-faws
4. Notice to the owners of the 64 buildings: https://files.openclassactions.com/pdf/tpt-round-10-settlement.pdf

5. New York City deed register (ACRIS), master file and parties: https://data.cityofnewyork.us/d/bnx9-e6tj and https://data.cityofnewyork.us/d/636b-3b5g

## How to check

`python3 build/count.py --check` counts again from `sources/`. `python3 build/bigcard.py build/card.json CARD.png` draws the card.
