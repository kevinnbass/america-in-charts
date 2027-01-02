# The New York Times on race, 1892 to 1919, and the 1619 Project of 2019

**In August 2019 the New York Times published the 1619 Project and had more than 200,000 extra copies printed to give away. In 1892 its front page had called three lynched Black men "ringleaders". In 1894 an editorial called Ida B. Wells, who exposed lynchings, "a slanderous and nasty-minded mulattress". In 1898 it wrote that a city government forced out at gunpoint had been "changed legally". In 1906 it found it "absurd to make moan" over a man shown in the Monkey House of the Bronx Zoo. In 1919, after 200 or more Black people had been killed in Arkansas, its headline read "Planned Massacre of Whites Today".**

![Three marked quotations from the New York Times: August 2, 1894, September 11, 1906 and October 6, 1919, each with what had happened](CARD.png)

| Day | What it was | Words of the Times | What had happened |
|---|---|---|---|
| March 10, 1892 | News report, page 1 | "the ambushing and shooting down" of four deputy sheriffs was "the crime for which this summary vengeance was wreaked upon them" | A mob took Thomas Moss, Calvin McDowell and William Stewart out of a Memphis jail and shot them dead without a trial. They ran a grocery that took business from a white grocer. A white mob had attacked it |
| August 2, 1894 | Editorial, page 4 | "a slanderous and nasty-minded mulattress" | Ida B. Wells had exposed lynchings. A committee against lynching was formed in Britain at her urging |
| November 11, 1898 | News report | "until the entire board was changed legally" | A white mob in Wilmington, North Carolina, killed Black people and held officials at gunpoint until they resigned. Up to 60 dead by a state report of 2006 |
| September 11, 1906 | Editorial column | "it is absurd to make moan over the imagined humiliation and degradation he is suffering" | The Bronx Zoo had put Ota Benga, a young man from the Congo, on display in its Monkey House. He took his own life a decade later |
| July 23, 1919 | Editorial | "Most of them admitted the superiority of the white race" | The Times was writing of Black people in Washington before the First World War |
| October 6, 1919 | Headline of a news report | "Planned Massacre of Whites Today: Negroes Seized in Arkansas Riots Confess to Widespread Plot Among Them" | 200 or more Black people had been killed, by white mobs and, as several accounts have it, by soldiers too. Twelve Black men were sentenced to death. None was executed: courts reversed some of the sentences, and the governor commuted others in November 1923 |

| Number | |
|---|---|
| Extra copies of the 1619 Project | more than 200,000 |
| Schools that got copies in the first school year | over 500 |
| Dead in Wilmington, 1898, by the state's report of 2006 | as many as 60 |
| Dead in Arkansas, 1919, as historians estimate | 200 or more |
| Black men sentenced to death in Arkansas | 12 |
| From the death of Ida B. Wells, March 25, 1931, to her obituary in the Times, March 8, 2018 | 86 whole years, 17 days short of 87 |
| From that obituary to the 1619 Project, August 14, 2019 | 17 months |

## Ida B. Wells
![The headline of March 10, 1892 in the Times, with "Ringleaders of a party which ambushed and shot four deputy sheriffs" marked](CARD_2.png)

Thomas Moss was her friend. His death made her look into lynchings. In 1920 she wrote of the twelve men in Arkansas that she "went to the penitentiary and spent the day interviewing those men". They had been "given electric shocks, suffocated with drugs, and suffered every cruelty and torment at the hands of their jailers to make them confess to a conspiracy to kill white people". Sworn statements before the Supreme Court said that Black witnesses had been "whipped and tortured until they would say what was wanted".

On May 4, 2020 the Pulitzer Prize Board honored the opening essay of the 1619 Project. On the same day it honored Ida B. Wells "for her outstanding and courageous reporting" on the violence of the lynching era.

## What it means
The killings were crimes of the men who did them. The Times wrote about the dead, the prisoners and the woman who investigated as if the fault were theirs, or as if nothing wrong had been done. A century later it set out to teach the country about slavery and its consequences. That it had no business doing so is an opinion.

## What the other side says
- The Times of 1892 called the lynching "the terrible work of masked men", and its editorial page treated lynching as a crime against the law.
- A correspondent of the Times called Wells's charges "unhappily true in the main", beside "stuff which I feel sure is not true". On June 28, 1895 the Times put her wedding on its front page.
- The column of 1906 also criticized the show at the zoo: it "only gratifies an idle curiosity and a rather brutal sense of humor". It wanted Ota Benga back in his native forest.
- The report of 1898 gave nineteen dead in its headline and nine in its text, and it did tell of white men demolishing the newspaper's office.
- The headline of October 6, 1919 passed on what officials in Arkansas said. On October 13 the Times printed: "Lays Riots to Cotton Row; Colored Association Denies Any Real Uprising of Arkansas Negroes".
- The Times of 2018 said of itself: "Since 1851, obituaries in 'The New York Times' have been dominated by white men." A newspaper can learn, and the people who made the 1619 Project are not the people of 1894.

## What speaks against a big reading
Six chosen texts out of 27 years measure nothing about the whole paper, and they are no comparison with other newspapers, many of which wrote the same way or worse. More in `LIMITS.md`.

## Sources
Every address, day and checksum: `sources.tsv`. Every passage: `sources/passages.tsv`. The page of 1892 is here as a scan, `sources/new_york_times_march_10_1892_page_1.jpg`. The reports of 1898 and 1906 are typed copies. The words of 1894 and 1919 stand here as others quote them. All are free of copyright by age.

## How to check
`python3 build/count.py --check` makes the tables again from the passages and stops on any change. With `KEY=FILE` it also looks up the passages of a source in a text that you saved yourself. `python3 build/draw.py` draws the cards (needs Pillow). By hand: open an address in `sources.tsv` and search the page for the words in `sources/passages.tsv`.
