# A voter file with a box for "Gun Owner in Household"

![Title: A voter file with a box for "Gun Owner in Household". A company called L2 sells the file to campaigns. Panel 1, cut out of L2's list, under the heading Guns, two marked entries: Gun Owner Concealed Permit in Household, and Gun Owner in Household. Beside it: 217 million voter records in the file, L2 says; 299 entries on its list of what you can look up. Panel 2, ten more boxes, all drawn empty: Christian Families, Religious Inspiration, Likely Religion, Veteran, Disabled in Household, Presence of Children, Household Net Worth, Political Conservative Donor, Political Liberal Donor, Cell phone. Panel 3, two lines of L2's sales page: "See rooftop-level data to get information about the individual occupants of a single household" and "Narrow your audience until you have the exact target you're looking to reach". The foot: L2 doesn't say for how many voters a box is filled or how it knows; both parties buy such files; it is legal, and there is an opt-out form.](CARD.png)

A company called L2 sells campaigns a voter file. It says that the file has 217 million voter records. L2 publishes [the list of what a customer can look up](https://www.l2-data.com/datamapping/voter-data-dictionary/), and two entries on it are "Gun Owner in Household" and "Gun Owner Concealed Permit in Household".

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

## Twelve boxes on L2's list

The list is called Voter Data Dictionary. Its headline: "HUNDREDS OF FIELDS TO HELP YOU FIND YOUR TARGET VOTERS". The words are L2's.

| About | Entry on the list |
| --- | --- |
| guns | "Gun Owner in Household" |
| guns | "Gun Owner Concealed Permit in Household" |
| religion | "Christian Families" |
| religion | "Religious Inspiration" |
| religion | "Likely Religion" |
| service | "Veteran" |
| health | "Disabled in Household" |
| family | "Presence of Children" |
| money | "Household Net Worth" |
| gifts | "Political Conservative Donor" |
| gifts | "Political Liberal Donor" |
| contact | "Cell phone" |

"Christian Families" and "Religious Inspiration" stand under L2's heading "Social Position, Lifestyle and Neighborhood".

## What L2 says a customer can do with it

From [its page on DataMapping](https://l2-data.com/datamapping/), the tool for searching the file:

> See rooftop-level data to get information about the individual occupants of a single household

> Narrow your audience until you have the exact target you're looking to reach

[Its home page](https://www.l2-data.com/) says "VOTER DATA 217 MILLION RECORDS" and offers "TEXT LISTS". [Its page "Why Us"](https://l2-data.com/why-us/) names the customers: "Working with clients from Presidential campaigns to small advocacy organizations".

[Every quotation, with the page, the address, the exact words and the day](tables/quotations.tsv)

## The whole list, counted

The list has 299 entries. The rule: each lowest item counts once, a heading with items below it doesn't count, and one item that holds two names counts as two.

| Part of the list | Entries |
| --- | ---: |
| Individual data | 43 |
| Movers | 19 |
| Lifestyle and wealth data | 47 |
| Telephones | 4 |
| Area selection | 14 |
| Household demographics | 102 |
| Miscellaneous districts | 34 |
| Voting history | 6 |
| Contributions | 19 |
| Digital marketing | 2 |
| Census data | 9 |

| Entries | Number |
| --- | ---: |
| with the word "Gun" | 2 |
| with the words "in Household" | 75 |
| with "Christian", "Religion" or "Religious" | 4 |
| marked as an estimate: "Likely", "Est." or "Model" | 11 |

[All the counts, each with its rule](tables/counted.tsv) · [All 299 entries](tables/all_299_entries.tsv)

## What speaks against a big reading

1. **Both sides are in it.** Voter files are ordinary tools of campaigns. L2 has a box for "Political Liberal Donor", too, and none of the five pages we read names a party as its customer.
2. **It is legal and you can get out.** We found nothing on these pages that breaks a law. [A form](https://www.l2-data.com/optout1-667457/) lets you ask, and L2 says: "We will remove your contact information from our files as soon as reasonably practicable and consistent with any applicable laws." People in California get a form of their own.
3. **Some of it is a guess.** One entry is "Likely Religion", and L2's home page speaks of "91 PREDICTIVE DATA FIELDS". L2 doesn't say on these pages whether the gun boxes are records or estimates.
4. **A box is not a filled box.** L2 doesn't say for how many voters or households it knows about a gun.
5. **The gun boxes are about a household, not a person.** So are 75 of the 299 entries.

## Check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. To find every quotation again and count the list again, save the five pages of [sources.tsv](sources.tsv) under the file names given there and add `--papers FOLDER`. The website may change, and then the hashes differ. The passages on the card are cut out of the saved pages, drawn in a browser with the website's own style. The marks are ours, and so are the empty boxes in panel 2.
