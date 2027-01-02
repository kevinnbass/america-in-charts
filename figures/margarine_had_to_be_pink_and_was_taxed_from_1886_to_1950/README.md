# Margarine had to be pink in New Hampshire, and Washington taxed it from 1886 to 1950

**In 1886 Congress taxed margarine and made every grocer who sold it pay $48 a year. New Hampshire made it a crime to sell margarine as a substitute for butter unless it was pink. In 1902 the federal tax on margarine colored like butter went up to ten cents a pound. A man spent more than three years in the prison at Leavenworth over that tax. It ended on July 1, 1950. In 1958 Americans were getting more margarine than butter.**

![New Hampshire's law, with the words "unless it is of a pink color" marked, and the $100 fine](CARD.png)

| Day | What happened | Source |
|---|---|---|
| May 21, 1885 | Pennsylvania bans margarine in "An act for the protection of the public health, and to prevent adulteration of dairy products, and fraud in the sale thereof" | Powell v. Pennsylvania |
| July 10, 1885 | A man in Harrisburg sells two packages marked "Oleomargarine Butter". The court fines him $100 and refuses his proof that it was as wholesome as butter, as "immaterial and irrelevant" | the same |
| May 28, 1886 | A congressman tells the House that the Committee on Agriculture reported the bill "after full consultation with the representatives of the dairy interest and with members of the House favorable to the protection of that interest" | Congressional Record, page 5034 |
| August 2, 1886 | The act is signed. The tax is two cents a pound. Makers pay $600 a year, wholesalers $480, grocers $48 | 24 Stat. 209 |
| 1888 | The Supreme Court upholds Pennsylvania's ban | Powell v. Pennsylvania |
| 1897 | The Supreme Court lets stand the fine and prison sentence of a grocer in Washington who sold half a pound of margarine without the marks on the package | In re Kollock |
| May 23, 1898 | The Supreme Court throws out a conviction under New Hampshire's pink law | Collins v. New Hampshire |
| May 9, 1902 | The tax on margarine colored like butter goes up to ten cents a pound. Other margarine pays a quarter of a cent | McCray v. United States |
| May 31, 1904 | The Supreme Court upholds that tax | the same |
| 1915 | Prison photograph of a man who spent more than three years at Leavenworth for selling margarine "colored to look like butter, without paying the 10 cents per pound tax" | National Archives |
| 1900 to 1950 | The Science History Institute names four men who went to federal prison for illegal trade in margarine | "Butter-in-Law" |
| July 1, 1950 | The federal tax is gone | 64 Stat. 20 |
| 1958 | For the first time the supply of margarine is above that of butter, 8.9 pounds a person against 8.4 | U.S. Department of Agriculture |
| July 1, 1967 | Wisconsin allows yellow margarine and taxes it at 5 1/4 cents a pound. The same law sets aside up to $5 million for a dairy and animal science building and an animal research center | Chapter 42, Laws of 1967 |

Amounts are the dollars of their day. They aren't compared with each other.

## Butter and margarine, year by year
![Pounds of butter and of margarine a person, 1909 to 2010, with the years of the federal tax shaded](CARD_2.png)

| Year | Butter, pounds a person | Margarine, pounds a person |
|---|---|---|
| 1909 | 17.9 | 1.2 |
| 1950 | 10.9 | 6.1 |
| 1957 | 8.5 | 8.5 |
| 1958 | 8.4 | 8.9 |
| 1976 | 4.3 | 11.9 |
| 2005 | 4.5 | 4.0 |
| 2010 | 4.9 | 3.5 |

Every year: `tables/butter_and_margarine.tsv`.

## What the fear was
The New York congressman told the House on May 28, 1886 that margarine "is made from the gut-fat of hogs, dogs, sheep, horses, or cattle, which in many instances have died from disease". Others spoke of tapeworm eggs and kidney disease. He said: "We discriminate in favor of public health and against disease. We discriminate in favor of life and against death." Two sentences later: "I have the honor to represent a portion of the richest dairying country in the United States." A congressman from Pennsylvania answered the same fear: "There is not before the House any evidence of the fearful diseases or contagions which it is alleged to produce."

## What it means
The law that was argued for with health also protected one industry from a cheaper rival. Members of Congress said both things in the same debate. That health was only a pretext is an opinion, and no paper here proves it for any one person.

## What still stands
- **Wisconsin, section 97.18:** a restaurant may not serve colored margarine as a substitute for table butter unless the customer orders it. State institutions may not serve margarine in place of butter to students, patients or inmates, except for the health of a specific patient or inmate when a physician directs it. A first violation can bring a fine of $100 to $500, up to three months in jail, or both.
- **United States, title 21, section 347:** a restaurant that serves colored margarine must say so on a sign or on the menu. Each serving must carry a label or be "triangular in shape".

## The bill of 2026
H.R. 11497, the "Federal AI Regulator Act", was introduced on December 16, 2026. A developer of a general purpose AI model "with systemic risk" "shall obtain from the Director a license" before the public gets the model. The commission would review such models "for safety and effectiveness". The bill defines the risk by examples such as help with biological weapons and cyberattacks. It is a different product, a different danger and a different law. It taxes nobody, and nothing here shows that a competitor wrote it.

## What the other side says
- **Margarine was sold falsely as butter.** President Cleveland wrote when he signed the act: "hardly a pound ever entered a poor man's house under its real name and in its true character." The marks on the package answered that. The act had them, and it had the tax, too.
- **The farmers were in trouble.** Cleveland wrote that no industry was "better entitled to the incidental advantages" of the act "than our farming and dairy interests".
- **Early food rules did good.** Honest labels on food are one result of the same fight. Lead paint and seat belts are the usual examples of safety rules that worked.
- **Margarine turned out to have a danger of its own.** The Department of Agriculture writes that butter may owe part of its comeback "to concerns about trans fats in margarine". The first margarines were made of animal fats with a little vegetable oil. The fear of 1886 was disease from the slaughterhouse.

## What speaks against a big reading
The end of the tax is not the only reason for the rise of margarine. Butter was rationed in the Second World War, soybean oil got cheap, and margarine cost 23 cents a pound in 1946 when butter cost 71. Margarine was already rising before 1950. One old tax doesn't show what a license for AI would do. More in `LIMITS.md`.

## Sources
Every address, day and checksum: `sources.tsv`. Every passage: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` counts again and stops on any change. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open an address in `sources.tsv` and search for the words in `sources/passages.tsv`. The Congressional Record is a scan, so look at the page itself.
