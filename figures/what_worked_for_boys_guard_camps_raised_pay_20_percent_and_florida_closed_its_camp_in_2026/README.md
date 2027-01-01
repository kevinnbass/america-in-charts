# What worked for boys: Guard camps raised pay 20 percent, and Florida closed its camp in 2026

**In a test by lottery, the National Guard's camps for dropouts raised pay by 20 percent about three years later. Florida, one of the ten states in that test, closed its camp in 2026. In 1942 the House had voted 158 to 151 to stop the money for the New Deal's work camps, where each year went with about one more year of life.**

![Extra pay: New Deal work camps 5 percent for each year in camp, shut in 1942; high school career academies 17 percent, still open; National Guard camps for dropouts 20 percent, Florida shut its camp in 2026](CARD.png)

| What | Who is compared | Extra pay | What became of it |
|---|---|---|---|
| Civilian Conservation Corps, 1933 to 1942 | one more year in camp against one year less, no lottery | 5.2% over a lifetime | the House voted 158 to 151 on June 5, 1942 against more money |
| High school career academies | young men who won a place by lottery against those who lost | 17% over eight years ($2,103 against $1,792 a month, dollars of 2006) | still open, over 350 funded in California |
| National Guard Youth ChalleNGe camps | young people who won a place by lottery against those who lost | 20% in the year before the survey ($13,515 against $11,248) | Florida, one of the ten, ended its camp in 2026 |

| Other numbers | |
|---|---|
| Guard camps, a diploma or GED after three years | 71.8% against 55.5% |
| Career academies, young men married and living together after eight years | 36.0% against 27.0% |
| Career academies, young men who are custodial parents after eight years | 36.6% against 25.2% |
| Camps on the Guard program's own list, January 1, 2027 | 32, none in Florida or Indiana |

## What it means
Three times somebody measured what a program did for young men, and the pay went up each time.

- **The work camps.** About three million young men went through the Civilian Conservation Corps. It was open to male citizens who were unmarried, unemployed and mostly 17 to 25. At first they were paid $30 a month, and $25 of it went home; the split changed later. By the National Archives, 57,000 men learned to read and write in camp. Economists worked with the records of about 25,000 men in Colorado and New Mexico and found that one more year in the Corps went with about one more year of life.
- **The academies.** A career academy is a small school inside a high school, where students take classes for one line of work next to math and English, with local employers. At nine high schools a lottery decided who got a place.
- **The Guard's camps.** Young people of 16 to 18 who have left school live in barracks for 22 weeks and have a mentor for a year after that. Ten camps let a lottery decide in 2005 and 2006.

![Young men eight years after high school: married and living together 27 percent without a place and 36 percent with one; custodial parents 25 and 37 percent](CARD_2.png)

## The word that Congress struck
In 1964 the charter of Little League named its purpose: "To help and voluntarily assist boys in developing qualities of citizenship, sportsmanship, and manhood." In 1974 Congress opened the league to girls. The same law put "young people" for "boys" and "citizenship and sportsmanship" for the three words. Both laws are in `sources/`.

## What the other side says
- The Florida National Guard: "As the operational demands on the Florida National Guard continue to grow, it is critical that we refocus our resources on our primary mission sets". It said that it is "deeply proud of the lasting impact".
- The Indiana National Guard is "consolidating resources to focus on its primary mission".
- In 1942 America was at war. The Corps' study says that the program ended because of the war, and the Park Service's history says that many of its young men were going into the military or defense jobs.

## What speaks against a big reading
- None of these papers says that anything was closed because it served boys.
- The Guard's program goes on in other states. Florida's camp was one of ten in the test, and the 20 percent is the average of all ten. The report gives no result for Florida alone.
- The Guard's camps take girls, too. About one in five who go is female, and 12 percent of those surveyed were.
- The study of the Corps had no lottery. It compares men who stayed longer with men who stayed shorter.
- The Guard's camps made no difference in arrests: 50.6 percent against 51.4.
- The title and "kept closing doors" are an opinion. More in `LIMITS.md`.

## Sources
- **The Corps:** Aizer and others, manuscript of 2024: https://adriana-llerasmuney.squarespace.com/s/CCC-lifetime-effects.pdf
- **The House vote:** John C. Paige, National Park Service, 1985, chapter 1: https://npshistory.com/publications/paige/chap1.htm
- **Little League:** Public Law 88-378 and Public Law 93-551: https://www.govinfo.gov/content/pkg/STATUTE-78/pdf/STATUTE-78-Pg325.pdf and https://www.govinfo.gov/content/pkg/STATUTE-88/pdf/STATUTE-88-Pg1744.pdf
- **Career academies:** MDRC, June 2008, pages 4, 17, 37 and 38: https://www.mdrc.org/sites/default/files/full_50.pdf
- **The Guard's camps:** MDRC, June 2011, pages ES-2 to ES-6 and 6: https://www.mdrc.org/sites/default/files/full_510.pdf
- **Florida's last class:** https://www.floridayouthchallengeacademy.org/
- **The list of camps:** https://ngchallenge.org/find-a-program/

Every address, day and checksum: `sources.tsv`. Every passage with its page: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` takes the numbers out of the passages in `sources/` again and stops on any changed digit. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow).
