# America stopped making families: ten links, one after the other

**Ten official counts of the American family, each one already on a page of this repository. By 1990 every one of them was worse than in its best year. Since then four have held and six have kept breaking. The size of a family has held. The start of a family kept moving later, or didn't come.**

![Ten counts of the American family on one time line, each with the year it was last at its best, 1957 to 1982](CARD.png)

| Link | Best year | Best | 1990 | Newest | Since 1990 |
|---|---|---|---|---|---|
| Births minus deaths | 1957 | 2.73 million | 1.99 million | 0.54 million (2026) | kept breaking |
| Homes raising a child | 1957 | 48.8% | 34.6% | 24.4% (2026) | kept breaking |
| Children with no father at home | 1960, first count | 11.2% | 24.4% | 24.7% (2026) | held |
| Men 25 to 29 living with a wife | 1972 | 75.3% | 47.4% | 23.4% (2026) | kept breaking |
| Men 25 to 29 living with parents | 1974 | 11.3% | 18.4% | 27.5% (2026) | kept breaking |
| Women 25 to 29 who never gave birth | 1976, first count | 30.8% | 42.1% | 63.0% (2024) | kept breaking |
| Women 40 to 44 with four or more children | 1977 | 36.7% | 12.8% | 12.6% (2024) | held |
| Men 35 to 44 who never married | 1980 | 7.8% | 13.4% | 31.5% (2025) | kept breaking |
| Women 40 to 44 who never gave birth | 1981 | 9.5% | 16.0% | 18.8% (2024) | held, rising since 2016 |
| Mothers 40 to 44 with just one child | 1982 | 10.6% | 20.1% | 22.2% (2024) | held |

"Best year" is the last year with the best number of the whole series. "Held" means that the newest count is less than 3 points worse than in 1990. The other percentages are 9 points or more worse. From every other start year up to 2000 the same two groups come out, except 1992: from there women 40 to 44 who never gave birth are 3.1 points worse.

The average mother aged 40 to 44 had 3.5 children in 1977, 2.4 in 1990 and 2.4 in 2024.

![Ten counts then, in 1990 and now, in two groups: held since 1990, and kept breaking](CARD_2.png)

## Where each number comes from
`tables/1_the_ten_links.tsv` names for each link the page of ours and the official source. `tables/2_every_count_of_each_link.tsv` has every year. `tables/3_other_numbers_of_the_post.tsv` has the other numbers of the post: children a mother, women 45 to 50, men 45 to 54, marriages in the Great Depression, kids for every 100 adults. No new count was made for this page.

`sources/` holds copies of the tables of our own pages. `sources.tsv` names the page, the official address and the checksum of each copy.

## How to check
`python3 build/count.py --check` makes the tables again from `sources/` and stops on any changed number. It divides the shares again from the counts of people, and compares two Census tables (H1 and H2) with each other. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).

What speaks against a big reading: `LIMITS.md`.
