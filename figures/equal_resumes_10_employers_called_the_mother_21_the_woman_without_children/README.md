# Equally good résumés: 10 employers called the mother, 21 called the woman without children

**Researchers at Cornell sent applications from two made-up women with equally good résumés to the same 320 jobs. Ten employers called the mother back, 21 called the woman without children. For two men and 318 jobs it was 16 for the father and nine for the man without children.**

![Employers who called back, two women and the same 320 jobs: mother 10, no children 21; two men and the same 318 jobs: father 16, no children 9](CARD.png)

| Made-up applicant | Jobs | Called back | Percent | Students who would hire, percent | Pay the students recommended |
|---|---:|---:|---:|---:|---:|
| Mother | 320 | 10 | 3.1 | 46.8 | $137,000 |
| Woman without children | 320 | 21 | 6.6 | 84.0 | $148,000 |
| Father | 318 | 16 | 5.0 | 73.4 | $150,000 |
| Man without children | 318 | 9 | 2.8 | 61.7 | $144,000 |

The first columns are real employers who had put ads for marketing and business jobs into a newspaper of a big city in the Northeast. An invitation to an interview by phone, e-mail or in person counted as a call back. The last two columns are 188 students who graded such files in a laboratory.

The parents were officers of a parent-teacher association, and their letter said that they were moving with their family. The others were officers of a college alumni association, and their letter named no family. The two résumés took turns.

## What came after
- **United States, 2021:** 2,210 applications in six cities, for office jobs and for low-wage jobs. Employers in both discriminated against mothers against equally qualified women without children ([Ishizuka, Demography](https://doi.org/10.1215/00703370-9373587), abstract).
- **Sweden, 2017:** applications for 2,144 jobs. No systematic discrimination by sex or by children was found ([Bygren, Erlandsson and Gähler](https://doi.org/10.1093/esr/jcx051), abstract).
- **Graded profiles, 2025:** 4,742 people in experiments. No penalty for mothers; parents, women and men alike, got better grades than people without children ([Petsko, Ponce de Leon and Rosette](https://scholars.duke.edu/publication/1673731), abstract).

## How to check
`python3 build/count.py --check` counts everything again and stops on any changed number. `python3 build/count.py` writes the tables. `python3 build/draw.py` draws the card (needs Pillow). Addresses and checksums: `sources.tsv`.

What speaks against a big reading: `LIMITS.md`.
