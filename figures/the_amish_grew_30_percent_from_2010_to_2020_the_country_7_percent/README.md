# The Amish grew by 30 percent in ten years, America by 7

**From 2010 to 2020 the Amish in America went from 246,377 to 320,625 people, 30 percent more. The whole country grew by 7 percent. At those paces the Amish double in 26 years, the country in 100.**

![From 2010 to 2020 the Amish grew by 30 percent and all of America by 7 percent; at that pace the Amish double in 26 years, all of America in 100 years](CARD.png)

| | 2010 | 2020 | Growth | Years to double at that pace |
|---|---:|---:|---:|---:|
| Amish, adults and children | 246,377 | 320,625 | 30.1% | 26.3 |
| United States, everybody, July 1 | 309,378,227 | 331,577,814 | 7.2% | 100.0 |

The doubling is arithmetic: ten years times the logarithm of 2, divided by the logarithm of the growth.

## Who is counted
Both Amish numbers count baptized members and the unbaptized children and young adults at home, in the United States only. 2010 is the sum of all American settlements in the count of Donnermeyer, Anderson and Cooksey (2013), 2020 the U.S. Religion Census, for which the same researchers counted the Amish.

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the card (needs Pillow). Addresses and checksums: `sources.tsv`.

What speaks against a big reading: `LIMITS.md`.
