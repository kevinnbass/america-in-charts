# What America did with its boys: fourteen losses, then and now

**Fourteen numbers from a boy's life, each out of one of our finished pages, in the order of his age. None is back where it was. For seven of them girls lost about as much or more. Boys lost more on a first job, shop class and the driver's license, and men went from ahead to behind in bachelor's degrees.**

![Fourteen losses of boys and men in percent, then and now, from no father at home, 11 and 25, to never married around 40, 8 and 31, with the girls' and women's numbers beside them](CARD.png)

| | Boys and men, percent | Then | Now | Girls, women | The same for girls? | Our page |
|---:|---|---:|---:|---:|---|---|
| 1 | No father at home, children under 18 | 11 (1960) | 25 (2026) | now 25 | girls lost about as much or more | [page](../children_with_no_father_at_home_11_percent_in_1960_25_percent_now/) |
| 2 | Men among elementary teachers, public schools | 16 (1971) | 11 (2021) |  | no number for girls on our page | [page](../men_are_rarer_in_elementary_teaching_than_women_in_engineering/) |
| 3 | Cub Scout or Boy Scout, boys 8 to 17 | 21 (1972) | 4 (2025) |  | no number for girls on our page | [page](../one_in_five_boys_was_a_scout_now_one_in_26/) |
| 4 | Read for fun almost daily, age 13 | 30 (1984) | 11 (2025) | 41, 17 | girls lost about as much or more | [page](../boys_who_read_for_fun_almost_every_day_30_percent_in_1984_11_percent_now/) |
| 5 | Have a job, ages 16 to 19 | 52 (1979) | 30 (2026) | 45, 32 | boys lost more | [page](../half_of_teenage_boys_had_a_job_now_three_in_ten/) |
| 6 | Full credit in a shop subject (construction, manufacturing or transportation), high school graduates | 38 (1990) | 22 (2019) | 5, 3 | boys lost more | [page](../boys_with_a_shop_class_credit_38_percent_in_1990_22_percent_in_2019/) |
| 7 | Below lowest reading level, 12th grade | 25 (1992) | 37 (2024) | 16, 27 | girls lost about as much or more | [page](../boys_below_the_lowest_reading_level_in_12th_grade_25_percent_in_1992_37_percent_in_2024/) |
| 8 | Never go out on a date, 12th grade | 15 (1976) | 54 (2024) | 16, 54 | girls lost about as much or more | [page](../twelfth_grade_boys_who_never_date_15_percent_in_1976_54_percent_in_2024/) |
| 9 | Saw a friend or neighbor that day, ages 15 to 24 | 49 (2003 to 2005) | 29 (2023 to 2025) | 44, 23 | girls lost about as much or more | [page](../half_of_young_men_saw_a_friend_on_an_average_day_now_3_in_10/) |
| 10 | No driver's license, ages 20 to 24 | 7 (1980) | 22 (2024) | 15, 24 | boys lost more | [page](../one_in_five_young_men_has_no_drivers_license/) |
| 11 | Men among bachelor's degrees, new graduates | 57 (1970) | 42 (2024) | 43, 58 | boys lost, girls gained | [page](../every_degree_1970_to_now_men_went_from_ahead_to_behind/) |
| 12 | Live with their parents, ages 25 to 34 | 9 (1970) | 20 (2026) | 7, 16 | girls lost about as much or more | [page](../more_men_aged_25_to_29_live_with_their_parents_than_with_a_wife/) |
| 13 | No job and not looking, ages 25 to 54 | 3 (1955) | 10 (2026) |  | no number for girls on our page | [page](../millions_of_men_in_their_prime_have_no_job_and_arent_looking/) |
| 14 | Never married, ages 35 to 44 | 8 (1970) | 31 (2025) | 6, 26 | girls lost about as much or more | [page](../almost_one_in_three_men_around_40_has_never_married/) |

Exact numbers, the worst year of each row and the source: `tables/1_fourteen_losses_then_and_now.tsv`.

## Where boys and girls part

![Job at 16 to 19: boys from 52 to 30 percent, girls from 45 to 32. Shop class: boys 38 to 22, girls 5 to 3. Bachelor's degrees: men 57 to 42, women 43 to 58](CARD_2.png)

The three rows with the widest parting, in points: bachelor's degrees 30 (a share, so one side's loss is the other's gain), shop class 15, a job at 16 to 19 9. How every row was sorted: `tables/2_the_same_for_girls_or_not.tsv`. Up to 4 points apart counts as about the same.

Two more measures part widely and aren't on the card (`tables/3_counted_but_not_on_the_card.tsv`):
- In college by October after high school, 1970 and 2024: boys 55% and 55%, girls 49% and 70%.
- In the labor force at 25 to 54, 1980 and 2025: men 94% and 89%, women 64% and 78%.

## Sources
Every number comes from a table of one of our pages, saved in `sources/`; the original office stands in the last column of `tables/1_...tsv`, its address on that page. Twelve of the fourteen are federal counts. The other two: the Scouts' own reports, and the University of Michigan's school survey, which Washington pays for; its yearly numbers by sex are a count by Vishal Singh of New York University, made with an AI program.

Files, pages, days and checksums: `sources.tsv`.

## How to check
`python3 build/count.py --check` reads every number again out of `sources/`, compares the tables and tests every number of the post. It stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the cards (needs Pillow).

By hand: open one of the linked pages and compare its table with the row here.

## What speaks against a big reading
The fourteen were chosen because they are losses. Boys lead in math, men earn more, work kills fewer men than in 1992, and more men finish college than in 1970. Eight of the fourteen are off their worst year. See `LIMITS.md`.
