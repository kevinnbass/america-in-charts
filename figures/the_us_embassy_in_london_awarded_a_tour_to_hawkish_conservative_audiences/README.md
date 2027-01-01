# A US embassy grant to work on "hawkish conservative audiences"

![A passage cut out of a grant's public page, with the words hawkish conservative audiences marked. Beside it the sum, $6,618, awarded to the Meridian International Center in Washington. Below, 424 squares, one for each State Department grant that talks about its audience; one is red, the one that names conservatives. A list of the words right before audience: a country or place 84, young people 57, underserved 4, rural 2, professional 2, apolitical 1, hawkish conservative 1, liberal 0, progressive 0, left 0.](CARD.png)

The American embassy in London awarded $6,618 for a tour on climate technology, and its public record says who the tour was for: "hawkish conservative audiences". Of 424 State Department grants that talk about their audience, it is the only one that names a political side.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

## The grant's own words

> THE AIM OF THE TOUR IS TO PRESENT THE ECONOMIC CASE FOR INVESTMENT IN CLIMATE TECHNOLOGY TO HAWKISH CONSERVATIVE AUDIENCES AND TO SHOWCASE U.S. EFFORTS AND LEADERSHIP IN CONFRONTING THE CLIMATE CRISIS AND DRIVE THE GLOBAL CLEAN ENERGY ECONOMY FORWARD.

[The grant's page at USAspending](https://www.usaspending.gov/award/ASST_NON_SUK56024CA0015_019). The capitals are in the original. The award is a cooperative agreement, a kind of grant, signed on September 16, 2024, for $6,618.09. It went to the Meridian International Center in Washington. The place of the work is the United Kingdom, and the period runs from September 30, 2024 to February 28, 2025. [Every quotation with its address and day](tables/quotations.tsv).

## Whom the grants name

We searched 64,574 State Department grants from the public files for fiscal years 2015 to 2022 and 2024. In 424 of them the text has the word "audience" or "audiences". [All 424, with the words before it and the address](tables/the_424_grants.tsv). In how many a word like this comes right before it:

| Right before "audience" or "audiences" | Grants |
| --- | ---: |
| a country or place, like "Czech" | 84 |
| "youth", "young", "younger", "student" | 57 |
| "underserved" | 4 |
| "rural" | 2 |
| "professional" | 2 |
| "apolitical" | 1 |
| "conservative" | 1 |
| "liberal" | 0 |
| "progressive" | 0 |
| "left", "left-wing", "leftist" | 0 |

A grant can stand in two rows. Most of the 424 use other words, like "new", "diverse" or "target". Anywhere in the 424 texts, "conservative" stands in one grant, and "liberal", "progressive", "left-wing", "right-wing", "Republican" and "Democrat" stand in none. [What was counted, with the rule](tables/what_was_counted.tsv).

## What speaks against a big reading

1. **The sum is small.** It is $6,618.09.
2. **One grant proves no pattern.** It is one of 424.
3. **Nothing shows if the tour took place.** The record shows an award and $0 paid out. It names no speaker, no city and no event.
4. **Another grant names people by their distance from politics.** In 2021 a [grant in the country of Georgia](https://www.usaspending.gov/award/ASST_NON_SGG80021GR3117_019) was for "apolitical audiences". That is no political side, so we don't count it as one.
5. **This is a search for words.** A grant can be meant for people on the left and not say so.
6. **To speak with people who may disagree is what embassies do.** The grant is from the State Department's program for public diplomacy.

## Check it

Open the grant's page and click "read more" under "Description". Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved documents, `--papers FOLDER` counts the grants again and finds every quotation. [Addresses, days and file hashes](sources.tsv). The passage on the card is cut out of the grant's page, opened on December 30, 2026 in a narrow window. The mark is ours.
