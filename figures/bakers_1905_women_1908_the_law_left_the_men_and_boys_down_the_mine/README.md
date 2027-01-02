# The law took the women out of the mine and left the men and the boys from ten up

**In 1842 the British Parliament banned women and girls of every age from underground work in mines, and boys only under ten. In 1905 the U.S. Supreme Court struck down a ten-hour limit for bakers as meddling with "grown and intelligent men". In 1908 it upheld a ten-hour limit for women, and wrote that such a law could stand "even when like legislation is not necessary for men, and could not be sustained".**

![Two passages, one above the other: the Supreme Court in 1905 on the hours of bakers, struck down, and in 1908 on the hours of women, upheld](CARD.png)

## 1905 and 1908, in the Court's words

> "Statutes of the nature of that under review, limiting the hours in which grown and intelligent men may labor to earn their living, are mere meddlesome interferences with the rights of the individual"

Lochner v. New York, April 17, 1905, paragraph 15.

> "she is properly placed in a class by herself, and legislation designed for her protection may be sustained, even when like legislation is not necessary for men, and could not be sustained"

Muller v. Oregon, February 24, 1908, paragraph 17.

## Who came out of the mine in 1842

| Who | Work underground after the law |
|---|---|
| Women, every age | banned |
| Girls, every age | banned |
| Boys under 10 | banned |
| Boys of 10 and older | allowed |
| Men | allowed |

Lord Ashley, the author of the bill, had asked for boys to stay out until thirteen. On June 22, 1842, he told the House of an agreement with a deputation from the mining districts, and the age became ten. After the House of Lords had changed the bill, he said on August 6 how he had answered when he was asked to accept the changes: that he could not help himself, and that "he was disposed to sacrifice the children in order to save the women". Hansard prints this in the reporter's indirect speech.

![The table of 1842 with Lord Ashley's sentence under it](CARD_2.png)

## The laws, year by year

| Year | Who decided | What | For whom |
|---|---|---|---|
| 1842 | Parliament, London | out of the mines at every age; boys out only under 10 | women and girls |
| 1905 | U.S. Supreme Court | limit of ten hours a day struck down | bakery workers, New York |
| 1908 | U.S. Supreme Court | limit of ten hours a day upheld | women in factories and laundries, Oregon |
| 1916 | U.S. Supreme Court | 6 days of road work a year, at least 10 hours each, unpaid, or $3, or a substitute: upheld | able-bodied men over 21 and under 45, Florida |
| 1917 | U.S. Supreme Court | limit of 10 hours a day, 3 more at time and a half: upheld | everybody in mills and factories, Oregon |
| 1943 | British government | sent to the mines by a draw of digits instead of the army | men born in 1918 or later who were due for call-up |

## The other numbers

| What | Number | Who says it |
|---|---|---|
| men who worked underground in the Hawks Nest Tunnel | 2,982 | The West Virginia Encyclopedia |
| tunnel workers dead | 476 | U.S. House of Representatives, House Joint Resolution 449, as printed in the hearings |
| tunnel workers dead, highest estimate of a study of 1986 | 764 | The West Virginia Encyclopedia, on a study of 1986 |
| deaths from silicosis that one doctor knew of | 15 | the doctor, in a letter in the hearings, pages 79 and 80 |
| engineers with masks | about 20 | an engineer, hearings, page 56 |
| men in the British scheme, 1943 to 1948 | about 48,000 | House of Commons, written statement on the Bevin Boys Badge |
| of them picked by the draw | 43 percent, about 20,640 | the same; the product is ours |
| years from the draw to the badge | 64 | 1943 to 2007 |

## The tunnel

The Hawks Nest Tunnel in West Virginia was begun in 1930 through rock full of silica. The West Virginia Encyclopedia says: "Because the Hawks Nest Tunnel was licensed as a civil engineering project, even the modest forms of safety enforcement then available to miners did not apply." An engineer who worked in the tunnel told Congress that inspectors of the State's Bureau of Mines did come: "I have seen the men stop the dry drilling while the inspectors were there." In 1936 a subcommittee of the House Committee on Labor heard witnesses. A mother said that three sons had died after working there. The youngest had asked her: "Mother, when I die I want you to have them open me up and see if that dust killed me." The subcommittee found "grave and inhuman disregard of all consideration for the health, lives, and future of the employees".

## What it means in plain words

These laws were made for protection, and they helped the women and the small boys whom they covered. They sorted people by sex before they asked how dangerous the work was. A grown man was held able to look after himself, and a boy of ten was old enough for the pit.

## What the other side says

- **The laws also kept women out of work.** They did. In July 1842 the Duke of Buccleuch told the House of Lords of a petition from Mid-Lothian in Scotland, "signed by men and women", that asked to let the women who were willing go on working. The opinion of 1908 puts women "in a class by herself".
- **Women worked in worse conditions.** Witnesses in 1842 told of pregnant women who pulled coal by a belt and chain, and of stillborn children.

## What speaks against a big reading

- **The law protected men in some jobs earlier.** The opinion of 1905 itself recalls that the Court had upheld a law of Utah with an eight-hour day for workmen in all underground mines. That was Holden v. Hardy, 169 U.S. 366.
- **The law of 1842 helped boys, too.** Before it some children went down at five. It took out the boys under ten.
- **New York's law covered every bakery employee**, not men alone. The words "grown and intelligent men" are the Court's.
- **In 1917 the limit came for men as well**, in mills and factories, in Bunting v. Oregon.
- **The man in Florida had a way out**, $3 or a substitute. Sex was not argued in his case. Slavery was. He was released under bond, and the opinion doesn't say if he served the thirty days.
- **No law of these sent the men into the tunnel.** They took the work for pay, and most of the crew was Black. The tunnel stands here for how little protected the men in it.
- **The death toll of the tunnel is disputed**, from 15 in the doctor's letter to 764 and close to 1,000 in later studies.
- **The British draw was wartime service.** The men would otherwise have been called up for the armed forces.
- **Six cases from two countries are examples**, not a count of all laws.

More in `LIMITS.md`.

## Files and how to check

- `sources/passages.tsv`: 29 short passages with day, place and address. `sources.tsv`: the saved pages with their sha256.
- `tables/`: the three tables above and the passages.
- `python3 build/count.py --check` makes the tables again and stops on a change. With `texts=FOLDER` it also looks up each passage in pages that you saved yourself as plain text.
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. House of Commons, June 7, 1842: https://api.parliament.uk/historic-hansard/commons/1842/jun/07/employment-of-women-and-children-in
2. House of Commons, June 22, 1842: https://api.parliament.uk/historic-hansard/commons/1842/jun/22/mines-and-collieries
3. House of Lords, July 14, 1842: https://api.parliament.uk/historic-hansard/lords/1842/jul/14/mines-and-collieries
4. House of Commons, August 6, 1842: https://api.parliament.uk/historic-hansard/commons/1842/aug/06/mines-and-collieries-bill
5. The bill as of June 22, 1842: http://www.scottishmining.co.uk/388.html
6. Lochner v. New York: https://www.law.cornell.edu/supremecourt/text/198/45
7. Muller v. Oregon: https://www.law.cornell.edu/supremecourt/text/208/412
8. Butler v. Perry: https://www.law.cornell.edu/supremecourt/text/240/328
9. Bunting v. Oregon: https://www.law.cornell.edu/supremecourt/text/243/426
10. The West Virginia Encyclopedia, "Hawks Nest Tunnel Disaster": https://www.wvencyclopedia.org/entries/313
11. U.S. House of Representatives, Committee on Labor, hearings on H.J. Res. 449, 1936: https://hawksnestnames.org/s/An_Investigation_Relating_to_Health_Cond.pdf
12. House of Commons, December 2, 1943: https://api.parliament.uk/historic-hansard/commons/1943/dec/02/coalmining-compulsory-recruitment
13. House of Commons, June 20, 2007: https://www.theyworkforyou.com/wms/?id=2007-06-20b.101WS.2
