# Moms were told to keep conservative Facebook friends for "opposition info"

![Page 5 of the Parent Playbook, cut out and marked: here are some ways to get the opposition info you need; don't unfriend your conservative Facebook friends. Below, the eleven payments of the American Federation of Teachers to the group behind the guide, $1,145,000 together, a passage from page 8 on opposition research, and the names that the guide has for the right, 17, and for the left, 1.](CARD.png)

The Parent Playbook of Red Wine & Blue lists five ways to get "the opposition info you need". The fifth is: "Don't unfriend your conservative Facebook friends." The American Federation of Teachers, a national teachers' union, paid the group $1,145,000 between December 2021 and May 2024.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

## What the guide says

The [Parent Playbook](https://redwine.blue/parent_playbook_2026/), 2026 edition, has 17 pages. Page 5 introduces the list:

> Here are some ways to get the opposition info you need:

The last of the five tips:

> Don’t unfriend your conservative Facebook friends. We know this can be a major pain in the you-know-what, but it’s helpful to know what people in your community are thinking and saying about the soundbites they’re hearing from the far right.

Page 8 comes back to it:

> Remember that opposition research you did? You identified the right-wing talking points — now it’s time to develop a direct response for each one so they can be immediately countered during a meeting.

[Every quotation, with document, page, address and day](tables/quotations.tsv).

## Who paid the group

The union's yearly reports to the Labor Department list eleven payments to Red Wine & Blue, $1,145,000 together. [As a table](tables/union_payments.tsv).

| Day | Dollars | Purpose in the report | Report |
| --- | ---: | --- | --- |
| 2021-12-02 | $25,000 | Program Support | [July 2021 to June 2022](https://olmsapps.dol.gov/query/orgReport.do?rptId=895599&rptForm=LM2Form) |
| 2021-12-29 | $100,000 | Program Support | [July 2021 to June 2022](https://olmsapps.dol.gov/query/orgReport.do?rptId=895599&rptForm=LM2Form) |
| 2022-04-25 | $150,000 | Program Support | [July 2021 to June 2022](https://olmsapps.dol.gov/query/orgReport.do?rptId=895599&rptForm=LM2Form) |
| 2022-08-12 | $150,000 | Program Support | [July 2022 to June 2023](https://olmsapps.dol.gov/query/orgReport.do?rptId=895662&rptForm=LM2Form) |
| 2022-09-09 | $20,000 | Program Support | [July 2022 to June 2023](https://olmsapps.dol.gov/query/orgReport.do?rptId=895662&rptForm=LM2Form) |
| 2022-10-18 | $50,000 | Program Support | [July 2022 to June 2023](https://olmsapps.dol.gov/query/orgReport.do?rptId=895662&rptForm=LM2Form) |
| 2022-10-20 | $50,000 | Program Support | [July 2022 to June 2023](https://olmsapps.dol.gov/query/orgReport.do?rptId=895662&rptForm=LM2Form) |
| 2023-02-22 | $100,000 | Program Support | [July 2022 to June 2023](https://olmsapps.dol.gov/query/orgReport.do?rptId=895662&rptForm=LM2Form) |
| 2023-06-02 | $150,000 | Program Support | [July 2022 to June 2023](https://olmsapps.dol.gov/query/orgReport.do?rptId=895662&rptForm=LM2Form) |
| 2023-09-15 | $150,000 | Contribution | [July 2023 to June 2024](https://olmsapps.dol.gov/query/orgReport.do?rptId=898876&rptForm=LM2Form) |
| 2024-05-31 | $200,000 | Contribution | [July 2023 to June 2024](https://olmsapps.dol.gov/query/orgReport.do?rptId=898876&rptForm=LM2Form) |

George Soros's Open Society network gave the group another $800,000: $500,000 in the 2023 tax return of the Open Society Action Fund, $300,000 in the one for 2024. The returns give the purpose as nonpartisan civic engagement. [As a table](tables/open_society_grants.tsv).

The group [counts](https://redwine.blue/about/) more than 650,000 suburban women and says that it helped win 170 school board seats in 2025. Both numbers are its own.

## Whom the 17 pages name

| Names for the right | Times | Names for the left | Times |
| --- | ---: | --- | ---: |
| right-wing or right wing | 10 | progressive | 1 |
| conservative | 5 | liberal | 0 |
| far right | 1 | left-wing or left wing | 0 |
| Fox News | 1 | far left | 0 |
| | | Democrat | 0 |
| **Together** | **17** | **Together** | **1** |

The rule: every place in the 17 pages where one of these nine names is printed counts once, in capital or small letters. "Extremist" and "extremism" are in neither column. "Progressive" and one of the five "conservative" stand in the same line: "This isn't about progressive or conservative". [The counts](tables/names_counted.tsv), and [each of the 18 places with its page](tables/names_in_the_guide.tsv).

## What speaks against a big reading

1. **The guide says that parents aren't the enemy.** The same page 5: "Parents are not the enemy. It's the politicians and outside groups trying to capitalize on our exhaustion and impose a political agenda on our kids' education that we need to take on."
2. **It's about understanding people.** The page begins with how the other side is "thinking and feeling", and says "Empathy is our superpower." The tip on Facebook friends is about knowing what people think and say.
3. **The union's payments ended before this edition.** The last one listed here is dated May 31, 2024. The file of the 2026 edition was made on March 6, 2026.
4. **The union's reports don't mention the guide.** They give the purpose as "Program Support" nine times and "Contribution" twice. The payments went to the group.
5. **The Open Society money has a stated purpose, too:** nonpartisan civic engagement.
6. **The other four tips are everyday ones:** school board meetings, talks with officials, the news, a search online and questions at the PTA.

[What this page does not show](LIMITS.md)

## Check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved documents and `pdftotext` (Poppler), `--papers FOLDER` finds every quotation, payment and grant again and counts the names a second way. [Addresses, days and file hashes](sources.tsv). The passages on the card are cut out of the guide's pages 5 and 8; the marks in rust are ours.
