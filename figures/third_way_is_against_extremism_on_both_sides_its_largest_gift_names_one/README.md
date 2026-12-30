# Extremism "on both sides", they say. The $475,000 names one side.

![Third Way's website: "Our work in the center left acts as a critical bulwark against political extremism on both sides." Below it, three lines of its tax return for 2024: Protect Our Families Inc, 475000, charitable contribution to support work fighting right-wing extremism and anti-democratic forces. Then all ten gifts on that return as bars, and 417 gifts in the IRS data with the word extremism or extremist as dots: six name the right, none the left.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

Third Way, a think tank in Washington, says on [its website](https://www.thirdway.org/about):

> Our work in the center left acts as a critical bulwark against political extremism on both sides.

Its largest gift on the tax return for 2024 was $475,000, to a group in Salt Lake City called Protect Our Families. The purpose, as the return prints it:

> CHARITABLE CONTRIBUTION TO SUPPORT WORK FIGHTING RIGHT-WING EXTREMISM AND ANTI-DEMOCRATIC FORCES.

Protect Our Families filed a tax return for 2024, too. The letters "extrem" aren't in it. It took in $2,385,000 that year, and Third Way's gift equals 19.9% of that.

[Every quotation with its document, address and day](tables/quotations.tsv).

## All ten gifts on the return for 2024

| Group | Dollars | Purpose as printed |
| --- | ---: | --- |
| PROTECT OUR FAMILIES INC | 475,000 | CHARITABLE CONTRIBUTION TO SUPPORT WORK FIGHTING RIGHT-WING EXTREMISM AND ANTI-DEMOCRATIC FORCES. |
| NATIONAL URBAN LEAGUE INC | 256,000 | TO FURTHER THE GOALS OF THE ALLIANCE FOR ENTREPRENEURIAL EQUITY INITIATIVE TO START AND EXPAND SUCCESSFUL BUSINESSES |
| YOUNG PEOPLE'S ALLIANCE EDUCATION FUND | 200,000 | MODERATE POWER VENTURE FUND |
| CIVIC ATTENTION INC | 180,000 | MODERATE POWER PROJECT |
| FOR FACTS SAKE | 150,000 | MODERATE POWER VENTURE PROJECT |
| THE WELCOME PARTY INC | 125,000 | MODERATE POWER VENTURE FUND |
| THE NEXT 50 NETWORK LLC | 100,000 | MODERATE POWER VENTURE FUND |
| FOR FACTS SAKE ACTION | 75,000 | MODERATE POWER VENTURE PROJECT |
| THE NEWDEAL FORUM | 65,000 | TO SUPPORT EDUCATION AND COMMUNICATION ACTIVITIES ON CLEAN ENERGY INVESTMENTS |
| COMMON SENSE COALITION | 50,000 | MODERATE POWER VENTURE FUND |

[The ten gifts](tables/third_way_gifts_2024.tsv) · [All gifts of Third Way and Third Way Institute on file since 2017](tables/third_way_gifts_since_2017.tsv). None of them names extremism on the left.

## 417 gifts with the word

| What was counted | Number | Rule |
| --- | ---: | --- |
| gift rows in the IRS data | 24,931,515 | every row of gifts in the electronic tax returns 990 and 990-PF on file, tax years 2014 to 2025 |
| gifts with the word | 417 | the purpose has the letters "extremis", capital or small: extremism, extremist, extremists |
| of these, name the right | 6 | right-wing, right wing, far-right, far right, hard-right, hard right |
| of these, name the left | 0 | left-wing, leftwing, far-left, hard-left, radical left, leftist, antifa, Marxism, Marxist; the hits in the 417 |
| rows that repeat an earlier one | 24 | same giver, year, receiver, dollars and purpose; some are two equal gifts; all stay in the 417 |

[The counts with their rules](tables/what_was_counted.tsv) · [All 417 gifts](tables/all_417_gifts_with_the_word.tsv). The six that name the right:

| Giver | Year | Receiver | Dollars |
| --- | --- | --- | ---: |
| THIRD WAY | 2024 | PROTECT OUR FAMILIES INC | 475,000 |
| THE HARGROVE PIERCE FOUNDATION C/O LH FRISHKOFF & CO LLP | 2022 | PEOPLE FOR THE AMERICAN WAY FOUNDATION | 75,000 |
| THE DWOSKIN FAMILY FOUNDATION | 2020 | PEOPLE FOR THE AMERICAN WAY FOUNDATION | 25,000 |
| Robert R Nathan Philanthropic Fund | 2021 | Life After Hate | 1,000 |
| PATRICK & SHIRLEY CAMPBELL FOUNDATION INC | 2022 | SOUTHERN POVERTY LAW CENTER | 750 |
| PATRICK & SHIRLEY CAMPBELL FOUNDATION INC | 2023 | SOUTHERN POVERTY LAW CENTER | 500 |

## What speaks against a big reading

1. **Third Way fights the left of its own party.** Its website lists a story of NBC News of October 20, 2026: "Centrist think tank warns 2028 Democrats against swinging too far left on immigration". Seven of its ten gifts in 2024, $880,000 together, were for "moderate power", its name for work in the middle. That is more than the $475,000.
2. **Most gifts against extremism name no side.** Of the 417, 411 name neither right nor left in the words we searched. Many are about violent extremism abroad or about antisemitism.
3. **What the money bought is open.** The return gives one line of purpose. The return of Protect Our Families doesn't say what was done with this gift.
4. **Givers name the left, too, in other words.** [22 gifts in the IRS data](tables/gifts_that_name_the_left_in_other_words.tsv) have words such as "Radical Left", "Marxism" or "Antifa". One foundation gave to "Push Back on Radical Left Agenda". None of these has the word extremism, and not all are against the left. So the zero is a zero for the words left-wing and far-left beside the word extremism, not for every gift against the left.
5. **The website says where Third Way stands.** The sentence begins "Our work in the center left". And its tax return says that Americans prefer "MAINSTREAM CANDIDATES OVER EXTREMISM", without a side.
6. **The website is of today, the gift of 2024.** We read the page on December 30, 2026.
7. **The tax number doesn't fit.** Third Way prints 841464199 for Protect Our Families, and the group's own return has 922007030. Name, street and city are the same on both. We take it for the same group.

## Check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved documents, `--papers FOLDER` finds every quotation in its document and reads the ten gifts again. [Addresses, days and file hashes](sources.tsv). The IRS publishes the returns as files inside large ZIP archives. The card's cut-outs were drawn in a browser: Third Way's sentence in the letters and color of its page, and three lines of the gift's record in the IRS file (name, dollars, purpose; address, tax number and three more lines are left out). The IRS file has no print of its own, so its letters, the line breaks and the marks are ours.
