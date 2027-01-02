# Australia tested hiding names to help women get senior jobs, and it helped the men

**In a hiring test by the Australian government, published in 2017, a résumé with a woman's name was 2.9% more likely to make the shortlist than the same résumé with no name. With a man's name it was 3.2% less likely.**

![Change in the chance of making the shortlist against the same résumé with no name: woman's name plus 2.9 percent, man's name minus 3.2 percent](CARD.png)

| Who reviewed | Whose résumé | Named as | Against no name |
|---|---|---|---|
| All officials | all 16 | woman | +2.9% |
| All officials | all 16 | man | −3.2% |
| All officials | Indigenous candidate | woman | +22.2% |
| All officials | Indigenous candidate | man | +9.4% |
| All officials | four minority candidates | woman | +8.6% |
| All officials | four minority candidates | man | +5.8% |
| All officials | twelve Anglo-Celtic candidates | woman | +1% |
| All officials | twelve Anglo-Celtic candidates | man | −6.5% |
| Male officials | four minority candidates | woman | +13.6% |
| Male officials | four minority candidates | man | +11.6% |
| Female officials | four minority candidates | woman | +5.5% |
| Female officials | four minority candidates | man | +1.84% |
| Officials aged 40 and over | four minority candidates | woman | +10% |
| Officials under 40 | four minority candidates | woman | +5.8% |
| Officials in human resources | all 16 | woman | +9% |
| Officials in human resources | four minority candidates | woman | +41.4% |
| The agency that leaned hardest | four minority candidates | man | +55.4% |

## How the test worked
In November 2016, 2,108 officials from 14 government agencies each got the same 16 made-up résumés for a management job and picked five. One group saw numbers instead of names. Two groups saw names, and every first name was swapped for one of the other sex between them: Gary Richards in one group was Wendy Richards in the other.

The team sits in the Department of the Prime Minister and Cabinet. Its stated aim was to assess whether taking the names off would "help promote gender equality and diversity in hiring at senior (executive) levels". In 2016 women were 59.0% of the public service and 42.9% of its top executives.

## What the report advised
![Two passages of the report: the officials engaged in discrimination that favoured female applicants and disadvantaged male candidates; the results indicate the need for caution, as de-identification may frustrate efforts aimed at promoting diversity](CARD_2.png)

It urged "caution when moving towards 'blind' recruitment processes". It didn't rule them out: "in specific circumstances it may be appropriate to de-identify a selection process" (page 17).

## How big is it?
Small. Without names, every official fills 5 of 16 places, so 31 of 100 résumés are picked. A change of 2.9% and 3.2% makes that about 32 with a woman's name and about 30 with a man's. (Arithmetic done here, not in the report.)

The report writes "%" and prints no shares. Its other results show that percent is meant, not percentage points: it says that the Indigenous man's 9.4 isn't statistically significant, and with groups of this size 9.4 points would be. See `tables/3_percent_or_points.tsv`.

## Blind hiring elsewhere
- **American orchestras, study of 2000.** It is the famous case for the screen. Its estimate for women hired is plus 7.5 percentage points, "although not significant at any usual level of confidence" (page 736). Comparing the same musicians with and without a screen, women did better in the first round without a semifinal and in the final, and worse in the semifinal. Comparing all musicians, women did slightly worse than men behind the screen. The authors conclude that "the weight of the evidence" favors the screen. See `tables/4_orchestra_study.tsv`.
- **France, 2010.** Companies that had volunteered were less likely to interview minority candidates once names were removed: 4.7% instead of 9.3%. The study gives no separate result for women. The government dropped the policy in 2015.
- **Sweden, 2004 to 2006.** In the city of Gothenburg hiding names did help women, both to interviews and to jobs, according to a review of 2018.
- **Online experiment, 2026.** With 4,674 participants, women were more likely to be hired when their sex was known. The authors explain it by women setting themselves lower targets, which employers could allow for only if they knew.

## What speaks against a big reading
- The gap is small, the résumés were made up, and the officials knew that it was a study.
- Only the shortlist was tested, not the interview or the job.
- It differed between agencies. Some showed no clear lean.
- Elsewhere hiding names has helped women, as in Gothenburg.

More in `LIMITS.md`.

## Sources
- **The report:** https://www.pmc.gov.au/sites/default/files/2025-06/unconscious-bias.pdf
- **Briefing to the prime minister, June 21, 2017:** https://www.pmc.gov.au/sites/default/files/foi-logs/FOI-2017-109.pdf
- **Registry entry of the trial:** https://www.socialscienceregistry.org/trials/1783
- **Orchestras:** https://rmais.colostate.edu/wp-content/uploads/2020/05/selfpromotion-jln18-ref2-goldinrouse2000appbias.pdf
- **France:** https://www.povertyactionlab.org/sites/default/files/research-paper/251%20IZA%20Unintended%20Effects%20of%20Anonymous%20Resumes.pdf and, for 2015, https://www.povertyactionlab.org/case-study/unintended-effects-anonymous-resumes
- **Review of the trials, Sweden among them:** https://wol.iza.org/uploads/articles/454/pdfs/anonymous-job-applications-and-hiring-discrimination.pdf
- **Online experiment of 2026:** https://doi.org/10.1287/mnsc.2024.07050

Every address, day and checksum: `sources.tsv`. The passages word for word: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` makes the tables again from `sources/` and stops on any changed number. `python3 build/draw.py` draws the cards (needs Pillow). By hand: the two numbers stand on page 13 of the report, the advice on page 6.
