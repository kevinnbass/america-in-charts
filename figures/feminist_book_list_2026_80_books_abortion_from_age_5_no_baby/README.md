# 80 feminist books for children: abortion from age five, and no baby

**Every year since 2002 a committee of the American Library Association has picked feminist books for children from birth to age 18. One of the 80 books on the list for 2026 is the picture book "Let's Talk About Abortion", listed for ages 5 to 10. In the committee's 80 short descriptions, pregnancy comes up in three more books, marriage in three, and a baby in none.**

![The entry for "Let's Talk About Abortion" on the 2026 list, for ages 5 to 10, and a sentence of the committee's rules](CARD.png)

## What the 80 descriptions mention

| Word | Books of 80 | Listed ages | What the description says |
|---|---|---|---|
| Abortion | 1 | 5 to 10 | "This matter-of-fact picture book allows caregivers to have age-appropriate, judgment-free conversations with children about abortions." |
| Pregnancy | 3 | 14 to 18 | "is devastated to find out she is pregnant but determined to fight for her future and control of her body" |
| | | | "When an unplanned pregnancy ruins her plans, she fights to decide what should happen with her body." |
| | | | "uncovers a plot involving pregnant girls" |
| Marriage | 3 | 14 to 18 | "save Lady Isobelle from forced marriage; meanwhile, they fall in love" |
| | | | "Ruby Chan faces an arranged marriage." |
| | | | "pursues a writing career and independence instead of marriage" |
| A baby | 0 | | |

![Of 80 descriptions, one mentions abortion, three a pregnancy, three a marriage, none a baby](CARD_2.png)

## The 80 books

| Part of the list | Books | Youngest age given |
|---|---|---|
| Early Readers: Fiction | 12 | 0 |
| Early Readers: Nonfiction | 13 | 3 |
| Middle Grade: Fiction | 12 | 8 |
| Middle Grade: Nonfiction | 1 | 9 |
| Young Adult: Fiction | 38 | 13 |
| Young Adult: Nonfiction | 4 | 12 |
| All | 80 | 0 |

Twenty of the 80 are listed for children of five or younger. Among them are "I Love Me from A to Z" (ages 0 to 4), "Brown Girl, Brown Girl" (3 to 8), "Girls on the Rise" (4 to 8) and "A Stronger Home", a picture book about domestic violence (5 to 7).

## Who picks, and by what rules

- The list is called Rise: A Feminist Book Project for Ages 0-18. Until 2019 it was the Amelia Bloomer Project. The committee belongs to the Feminist Task Force of the association's Social Responsibilities Round Table. Eleven people made the list for 2026.
- Its rules on what makes a book feminist: "These books explain that there is a gender issue; they don't leave the reader to guess." And: "A book with a strong female character that does not demonstrate that an inequality exists may not be a feminist book."
- Its rules on new members: "The most important criteria for new members will be their demonstrated commitment to feminism and their demonstrated commitment to young people".

## The age of the book on abortion

The committee lists it for ages 5 to 10. The blurb, as the bookseller LoveReading4Kids prints it, says "children ages 6 to 12".

## What it means

The committee that picks these books for children put abortion on the shelf from age five. In the descriptions it wrote, a pregnancy is trouble each time, and a baby doesn't appear.

## What the other side says

- The list is a recommendation. No library and no parent has to buy a book on it.
- The book on abortion is made for grown-ups to read with a child. Its blurb says that it was "vetted by early childhood educators", and the committee calls the conversations "age-appropriate".
- A feminist list looks for stories about unfair treatment. That a forced marriage is in it, and a happy one isn't, follows from what the list is for.
- The rules leave room for boys and men: "People who are not women can also play an important part in questioning and defying gender and/or sex roles."

## What speaks against a big reading

- It is one committee's list among many lists of the association.
- The count is of short descriptions, not of the books. A book can have a baby or a happy marriage in it that its description doesn't mention.
- It is one year. The list for 2022 has a picture book in which "An Inniniwak mother gets ready for her new baby".

More in `LIMITS.md`.

## Files and how to check

- `sources/list_2026.tsv`: the 80 books with title, part of the list, ages, ISBN and which of the four words the description has. `sources/quotations.tsv`: the quoted sentences.
- `tables/`: the two counts. `sources.tsv`: addresses, days and sha256.
- `python3 build/count.py --check` counts again and stops on a changed digit. With `list=FILE` it counts again in the list's page that you saved yourself.
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. American Library Association, "2026 Rise: A Feminist Book Project List", January 2026: https://www.ala.org/srrt/2026-rise-feminist-book-project-list
2. The committee's own page with the same list: https://risefeministbooks.wordpress.com/current-booklist/
3. "Past Book Lists", 2002 to 2025: https://risefeministbooks.wordpress.com/previous-book-lists/
4. "Rise Book Criteria", updated March 4, 2026: https://risefeministbooks.wordpress.com/criteria/
5. "Rise Policies and Procedures", last revised February 2026: https://risefeministbooks.wordpress.com/rise-policies-and-procedures/
6. LoveReading4Kids, "Let's Talk About Abortion", with the blurb: https://www.lovereading4kids.co.uk/book/9781623716202/isbn/Lets-Talk-About-Abortion-by-Carly-Kol.html
7. The list for 2022: https://risefeministbooks.wordpress.com/2022-rise-a-feminist-book-project-list/
