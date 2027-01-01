# What speaks against it

**A flag is not proof.** The AI compares wording. The authors: "This research does not aim to directly identify paper mill papers or to accuse anyone of fraud." A flagged paper can be real work that a mill copied, real work that reads alike, or a plain mistake of the program. So "one in ten cancer papers is fake" is not what the study found.

**The 180,000 rests on an assumption.** It is 70% of 261,245. The 70% is the authors' own figure for the case that 10% of all cancer papers come from mills. They write that the true share "remains unknown". Other starting points give about 153,000 or about 241,000 (see `build/count.py`).

**China carries most of it.** 68% of the flagged papers have a first author there. Without them the share is 3.9%.

**The AI may have learned how Chinese authors write.** Papers from China are highly represented among the pulled papers it learned from. The authors name this as a possible bias. Against it they set two things: it rarely flagged a sound paper in the tests, 39 of 3,375, and 90% of the mill papers it missed had a first author in China. But only 5% of the sound papers in training came from China.

**The country is the first author's address.** It doesn't say where the mill is or who wrote the text. A mill can sell to many countries.

**The early years may be too low.** The AI learned mostly from papers of 2013 to 2023. The authors write that this may explain the low share before 2010, and that it may be "inflating apparent time trends". The newest years can still change, because PubMed adds papers late.

**The sound papers were picked, not proven.** They came from four leading journals, from Sweden, Finland and Norway, and from the most cited papers of Taiwan. The authors call that choice "open to criticism".

**Only titles and summaries, only cancer, only journal articles.** Reviews and clinical trials were left out. Cancer papers were found by keywords, so some may be about something else. A doctored picture from a good laboratory isn't what this AI looks for.

**No list to check.** The authors keep the trained model and the code to themselves, so that mills can't use them. They give the list of flagged papers on request. This page checks the printed numbers, not the single papers.

**An older estimate is lower.** For all of biology and medicine, earlier work put mill papers at 3%. The authors say it used other data, years and criteria.

**Nothing here is about patients.** The study doesn't say that any treatment rests on a flagged paper. Flagged papers were most common in basic research.
