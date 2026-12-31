# So far, nobody has stayed on the Moon longer than 75 hours

Six crews have landed on the Moon, from July 1969 to December 1972. Every stay was longer than the one before, from 22 hours to 75. Now SpaceX is planning for people who stay: "Humanity is ready to establish a permanent presence on the Moon".

![Six bars, the hours from landing to liftoff: Apollo 11 22 hours, Apollo 12 32, Apollo 14 34, Apollo 15 67, Apollo 16 71, Apollo 17 75](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md)

## The six stays

| Mission | Landing | Liftoff | On the Moon | Hours, rounded |
|---|---|---|---:|---:|
| Apollo 11 | July 20, 1969 | July 21, 1969 | 21 h 36 min 21 s | 22 |
| Apollo 12 | November 19, 1969 | November 20, 1969 | 31 h 31 min 12 s | 32 |
| Apollo 14 | February 5, 1971 | February 6, 1971 | 33 h 30 min 29 s | 34 |
| Apollo 15 | July 30, 1971 | August 2, 1971 | 66 h 54 min 54 s | 67 |
| Apollo 16 | April 21, 1972 | April 24, 1972 | 71 h 02 min 13 s | 71 |
| Apollo 17 | December 11, 1972 | December 14, 1972 | 74 h 59 min 39 s | 75 |

The time on the Moon is NASA's own row, "Time on Lunar Surface". Days are in Greenwich time. With the exact times and NASA's words for each: [tables/stays.tsv](tables/stays.tsv).

## What comes next

On December 29, 2026, SpaceX wrote on X, as quoted by Tesla North:

> Humanity is ready to establish a permanent presence on the Moon, and we're developing Lunarlink to connect with future explorers and self-growing cities

Lunarlink is a network of 605 satellites: 288 around the Moon for people and machines on the surface, and 317 between Earth and the Moon for the crews on their way. In December 2026 SpaceX asked the Federal Communications Commission (FCC) to approve it.

## Sources

All opened on December 31, 2026.

- NASA, Apollo by the Numbers (SP-4029), timelines: [Apollo 11](https://www.nasa.gov/wp-content/uploads/static/history/SP-4029/Apollo_11i_Timeline.htm), [12](https://www.nasa.gov/wp-content/uploads/static/history/SP-4029/Apollo_12i_Timeline.htm), [14](https://www.nasa.gov/wp-content/uploads/static/history/SP-4029/Apollo_14i_Timeline.htm), [15](https://www.nasa.gov/wp-content/uploads/static/history/SP-4029/Apollo_15i_Timeline.htm), [16](https://www.nasa.gov/wp-content/uploads/static/history/SP-4029/Apollo_16i_Timeline.htm), [17](https://www.nasa.gov/wp-content/uploads/static/history/SP-4029/Apollo_17i_Timeline.htm)
- NASA, the same book, the row "Time on Lunar Surface": https://www.nasa.gov/wp-content/uploads/static/history/SP-4029/Apollo_18-01_General_Background.htm
- NASA, table of the six landings: https://nssdc.gsfc.nasa.gov/planetary/lunar/apolloland.html
- Tesla North, December 29, 2026: https://teslanorth.com/2026/12/29/spacex-lunarlink-moon-satellites-fcc/

Each page with its address, day and checksum: [sources.tsv](sources.tsv).

## How to check

```
python3 -IB build/count.py
python3 -IB build/count.py --papers FOLDER
python3 -IB build/draw.py OUT.png
sha256sum -c MANIFEST.sha256
```

The first works out each stay two ways, by the mission clock and by Greenwich time, compares it with NASA's own row (within two seconds) and tests the numbers on this page. The second takes a folder with the original pages, named as in `sources.tsv`, and looks up every time and quotation in them. The third draws the card again (needs Pillow).
