# California voted twice on ending the death penalty. It said no twice.

**2012: 52 percent no. 2016: 53.1 percent no.**

![Four bars, share of the vote. 2012, Proposition 34: no, keep the death penalty, 52 percent; yes, end it, 48 percent. 2016, Proposition 62: no, keep the death penalty, 53.1 percent; yes, end it, 46.8 percent](CARD.png)

[The card in words](ALT.txt) · [The table behind it](tables/votes.tsv) · [What this page does not show](LIMITS.md)

Two measures would have repealed the death penalty: Proposition 34, and four years later Proposition 62. The state's own [history of capital punishment](https://www.cdcr.ca.gov/capital-punishment/history/) says of the first:

> On November 6, 2012, 52 percent of California voters voted against it.

And of the second, which was on the ballot of November 8, 2016:

> Proposition 62 was defeated with 53.1 percent voting “no” and 46.8 percent voting “yes.”

| Vote | No, keep it | Yes, end it | No is ahead by |
| --- | ---: | ---: | ---: |
| November 6, 2012, Proposition 34 | 52% | 48% | 4 points |
| November 8, 2016, Proposition 62 | 53.1% | 46.8% | 6.3 points |

The state's page prints no “yes” share for 2012, so 48 is 100 minus 52. The [ballot guide of UC Berkeley](https://igs.berkeley.edu/library/california-ballot-proposition-guides/november-6-2012-general-election-summary/november-6-3) has the same under “certified results”: 6,460,262 no, 5,974,243 yes.

## Both measures would have changed the sentences of people already on death row

- **2012:** “the 728 people on death row at the time would have had their sentences converted to life without parole”.
- **2016:** the measure “would have effectively commuted the sentences of condemned inmates”.

## What came ten years after the second vote

On November 5, 2026, Governor Gavin Newsom asked the California Supreme Court for the recommendation that he needed “in order to commute all death sentences in California to sentences of life imprisonment without the possibility of parole”. The state constitution asks for it when a person was “twice convicted of a felony”: four judges must agree.

On December 31, 2026, the chief justice answered: “the court does not issue the recommendation required under the California Constitution for the Governor to commute the sentences of twice-convicted felons identified in the request.” ([The letter, at the law firm Horvitz & Levy](https://www.horvitzlevy.com/supreme-court-stops-governor-newsoms-death-sentence-commutations-with-justice-steinberg-recused/).)

## What speaks against a big reading

1. **Both votes were close.** “No” was ahead by 4 points and by 6.3.
2. **The voters weren't asked about the governor's power.** Both measures were about the law. The constitution lets a governor commute sentences.
3. **Most of the justices who voted were on the governor's side.** In mid-December 2026 the count was three for him and two against. He needed four ([CalMatters, December 17, 2026](https://calmatters.org/justice/2026/12/death-penalty-commutations-supreme-court/)).

[All of it](LIMITS.md).

## Sources

| Paper | Day | For |
| --- | --- | --- |
| [California Department of Corrections and Rehabilitation, History of Capital Punishment in California](https://www.cdcr.ca.gov/capital-punishment/history/) | saved January 1, 2027 | both votes: 52, 53.1 and 46.8 percent, and what the measures would have done |
| [UC Berkeley, Institute of Governmental Studies Library, ballot guide to Proposition 34](https://igs.berkeley.edu/library/california-ballot-proposition-guides/november-6-2012-general-election-summary/november-6-3) | saved January 1, 2027 | the count of 2012 |
| [Wikipedia, 2016 California Proposition 62](https://en.wikipedia.org/wiki/2016_California_Proposition_62) | saved January 1, 2027 | the count of 2016, second hand, for the limits only |
| [Horvitz & Levy, At the Lectern, with the chief justice's letter](https://www.horvitzlevy.com/supreme-court-stops-governor-newsoms-death-sentence-commutations-with-justice-steinberg-recused/) | December 31, 2026 | the governor's request and the court's answer |
| [CalMatters](https://calmatters.org/justice/2026/12/death-penalty-commutations-supreme-court/) | December 17, 2026 | how the justices stood |

Each with the checksum of the copy that was read: [sources.tsv](sources.tsv). Every quotation: [tables/quotations.tsv](tables/quotations.tsv). The two counts of votes: [tables/counts.tsv](tables/counts.tsv).

## How to check it

```
python3 -IB build/count.py --check
python3 -IB build/count.py --check --papers FOLDER
python3 -IB build/draw.py OUT.png
```

The first holds every number on this page against the tables and draws the card again. The second also reads the saved papers, named as in sources.tsv. The third draws the card, and needs Pillow.
