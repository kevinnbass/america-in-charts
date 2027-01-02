# The five big counties with the most small children are places of faith

**294 American counties have at least 250,000 people. The five with the largest share of children under five are home to large communities of Orthodox Jews (two), Mormons (one) and Catholics (two).**

![Share of children under five in 2025: Rockland N.Y. 9.6 percent, Utah County 7.9, Webb Texas 7.8, Ocean N.J. 7.6, Hidalgo Texas 7.5; the whole country 5.4, San Francisco 3.9, Boulder County in Colorado 3.7](CARD.png)

| County | Under five, percent of all people, July 2025 | Median age | The community | Members with their children, 2020 | Percent of all people, 2020 |
|---|---:|---:|---|---:|---:|
| Rockland, New York | 9.6 | 33.1 | Orthodox Jews | 60,000 | 17.7 |
| Utah County, Utah | 7.9 | 26.8 | Latter-day Saints | 546,424 | 82.9 |
| Webb, Texas | 7.8 | 31.1 | Catholics | 159,889 | 59.9 |
| Ocean, New Jersey | 7.6 | 40.7 | Orthodox Jews | 50,000 | 7.8 |
| Hidalgo, Texas | 7.5 | 31.7 | Catholics | 405,525 | 46.6 |
| United States | 5.4 | | | | |

San Francisco has 3.9 percent, Boulder County in Colorado 3.7. All 294 counties: `tables/1_big_counties_by_share_of_children_under_five_2025.tsv`.

## Does it hold beyond the five?
Loosely. Over the 288 big counties for which the religion census has members, the share of members of any group and the share of small children rise together, with a correlation of 0.34 (0 would be none, 1 perfect).

## Sources
U.S. Census Bureau, county estimates by age, July 1, 2025. U.S. Religion Census 2020, members and their children by group and county, as the groups reported or as it was estimated for them: Clifford Grammich, Erica Dollhopf, Mary Gautier, Richard Houseal, Dale E. Jones, Alexei Krindatch, Richie Stanley and Scott Thumma, "2020 U.S. Religion Census: Religious Congregations & Adherents Study", Association of Statisticians of American Religious Bodies, 2022. The full table belongs to the association and stands at its address. Here are only the numbers that this page uses.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the card (needs Pillow). `python3 build/read_census.py cc-est2025-agesex-all.csv OUT.tsv.gz` makes the county rows in `sources/` again from the official file, `python3 build/read_members.py 2020_USRC_Group_Detail.xlsx sources/counties_2020_and_2025.tsv.gz OUT.tsv` the members. Addresses and checksums: `sources.tsv`.

What speaks against a big reading: `LIMITS.md`.
