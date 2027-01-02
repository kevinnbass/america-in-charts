# Four finalists at The New York Times, and no white man among them, the government's complaint says

**The U.S. government is suing The New York Times over a white man who was passed over for a promotion in early 2025. None of the four finalists was a white man, its complaint of May 5, 2026 says. In 2021 the Times had written: "Last year, 48 percent of new hires were people of color." Three sentences later: "Yet this progress has been incomplete."**

It is a charge. No court has ruled on it, and the Times denies it.

![Four marks for four finalists and a large zero for the white men among them; point 79 of the complaint, marked in yellow; the two sentences of the Times of 2021](CARD.png)

## The numbers

| What | Year | Number | Where |
|---|---|---|---|
| Finalists for the deputy editor's job | 2025 | 4 | complaint, points 80 and 81 |
| White men among them | 2025 | 0 | point 79 |
| White women among them | 2025 | 1 | point 81 |
| Men among them | 2025 | 1 | point 81 |
| People of color among the Times's new hires | 2020 | 48 percent | point 27 |
| Goal: Black and Latino representation in leadership, growth by 2025 | set in 2021 | 50 percent | points 25 and 33 |
| The goal was met for Black colleagues, by the Times's report; for Latino colleagues "on track" | 2022 | three years early | the Times's report for 2022; point 33 |
| Men in leadership | 2015 and 2024 | 60 and 44 percent | chart on page 8 |
| Women in leadership | 2015 and 2024 | 40 and 56 percent | chart on page 8 |
| White people in leadership | 2015 and 2024 | 83 and 68 percent | chart on page 7 |
| People of color in leadership | 2015 and 2024 | 17 and 29 percent | chart on page 7 |

![Share of leadership jobs at The New York Times: men 60 percent in 2015 and 44 in 2024, women 40 and 56](CARD_2.png)

## What it means in plain words

Civil rights law protects everybody, white men included. The Times had a public goal by race for its leadership, and it counts deputy editors as leadership (points 41 and 43). In its report for 2022 it wrote that it had already met the goal for Black colleagues and was "on track" with Latino colleagues. By the complaint "there was no directive given to employees to cease the affirmative actions outlined in the Call to Action" (point 34). Then came a shortlist for a deputy editor's job with four names. The agency says that the goals influenced the list (point 78). The Times says that they didn't.

## What the charge is, exactly

The agency is the Equal Employment Opportunity Commission. It charges that the man wasn't promoted "because of his race (White) and/or sex (male)". That is race, or sex, or both. Before it sued, it found reasonable cause and tried to settle (points 8 to 12).

## What the other side says

- **The Times denies the charge.** Its spokeswoman said in May 2026: "Neither race nor gender played a role in this decision – we hired the most qualified candidate". She also said that the case is about one hiring decision, and that the newsroom has more than 100 deputy editors.
- **On July 10, 2026 it answered in court and brought counterclaims of its own.** By the summary of the law publisher VitalLaw, it says that its goals for leadership were aspirations and no quotas, and that they had no influence on this hire. It says that the agency's investigation of eight months, with more than 1,000 pages and at least nine witnesses, didn't tie the hire to race or sex. It also says that candidates of color with more experience in the field than the man weren't advanced either.

## What speaks against a big reading

- **It is one job and one shortlist.** Four people are no rate, and they don't show how the Times hires in general.
- **One of the four was a white woman, and one was a man.** So neither being white nor being a man kept everybody out.
- **All of it is the account of one side in a lawsuit.** The claim about the finalists comes from the complaint.
- **The goal had been met for Black colleagues by the report for 2022,** about two years before the shortlist. The complaint says that the whole goal was met. The complaint draws its line from the lack of an order to stop.
- **The goal named Black and Latino representation in leadership.** It wasn't a goal for this job.
- **The 48 percent is about new hires of 2020,** the whole company, and not about promotions. The sentence right after "incomplete" is about leadership.
- **Most leaders at the Times are white:** 68 percent in 2024.

More in `LIMITS.md`.

## Files and how to check

- `tables/the_numbers.tsv`, `tables/the_words.tsv`: every number and every quotation with its place.
- `sources/complaint_point_79.png`: the sentence as it is on page 13 of the complaint. `sources.tsv`: the sources.
- `python3 build/count.py --check` makes the tables again and stops on one changed digit. With `complaint=FILE.txt` and so on it looks up each quotation in a page that you saved yourself.
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. U.S. Equal Employment Opportunity Commission v. The New York Times Company, No. 1:26-cv-03704, Southern District of New York, complaint of May 5, 2026: https://www.eeoc.gov/sites/default/files/2026-05/EEOC_v_NYT_Compl._Filed.pdf
2. The commission's press release, May 5, 2026: https://www.eeoc.gov/newsroom/eeoc-sues-new-york-times-dei-related-race-and-sex-discrimination
3. The New York Times Company, "A Call to Action", February 2021: https://www.nytco.com/press/a-call-to-action/
4. The New York Times Company, response to the lawsuit, May 5, 2026: https://www.nytco.com/press/the-new-york-timess-response-to-the-eeocs-lawsuit-alleging-employment-bias/ ; the same words in FOX 13 Seattle, May 6, 2026: https://www.fox13seattle.com/news/eeoc-sues-new-york-times-after-white-man-was-passed-over-promotion
5. VitalLaw, July 14, 2026, on the Times's answer: https://www.vitallaw.com/news/litigation-news-trends-new-york-times-denies-eeoc-bias-claims-countersues-agency-over-enforcement-action/eld01bbf8d5184a1d423ab094705a8a450750
6. Civil Rights Litigation Clearinghouse, University of Michigan, docket of the case: https://clearinghouse.net/case/48366/
7. The New York Times Company, "2022 New York Times Diversity and Inclusion Report": https://www.nytco.com/2022-new-york-times-diversity-and-inclusion-report/
