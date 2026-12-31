# What this page does not show

**How the numbers got into the papers.** Blacklight: "We don't know how these numbers came to be in each paper, and we make no claims about intent." It names two possible ways: placeholders that were never replaced, and simulations whose description was left out. This page says "match" and nothing more.

**That peer review at Nature journals is worse than elsewhere.** Journals that require the source data behind the figures are the ones a scan can read. Blacklight is "confident that there are thousands of more papers with similar issues in other journals that we were unable to reach with our scans".

**A rate.** The bars count papers on the list. They aren't divided by the number of papers that each journal published.

**What the reviewers had before them.** The list gives journal, year, title, citations, links, a summary of the match and, for eight papers, a note. It doesn't say which files the reviewers got.

**That the main result of a paper is wrong.** A match can concern one panel of one figure. In the Alzheimer's study it concerns 350 scores of how much each feature matters to the prediction models, not the patients' scans or test scores.

**That everything on the second card is the generator's.** The 14 averages, one for each trait in each model, and the 2 spreads, 18 percent of the average in one model and 16 percent in the other, are fitted to the scores. Blacklight calls its formula "Partly fitted." The height of each group of 25 comes from its average. The rises and falls within the group come from the generator.

**What the study says of these scores.** It describes them as the decrease in R2, a measure of how well the model predicts, when one trait is resampled: "with different resampling of one scalar feature each time, for 25 iterations". It adds: "The permutation part was done in Python using Numpy's resampling methods." The second card shows the match and doesn't explain it.

**The study's own data file.** The 350 scores are copied from Blacklight's page, which names the file: "43587_2026_1121_MOESM7_ESM.xlsx".

**That all 500 stand as first described.** [Eight rows carry a note](tables/the_8_notes.tsv):

- Nature Communications, 2026: placeholder values were left in the data file, but "these values were not plotted or analyzed in the paper, contrary to our initial statement. Blacklight regrets the error."
- Scientific Reports, 2018: the numbers are the starting positions of a rating cursor. "These values are not generated data, contrary to our initial statement. Blacklight regrets the error."
- Nature Communications, 2022 and 2024: the numbers are plotting positions and change no count in the figure. The papers don't describe the procedure.
- Nature Communications, 2025: the authors say that the panel is simulated and was meant as an illustration.
- Nature, 2026: the authors acknowledge the generated data in one figure and are investigating.
- Communications Biology, 2025, and Developmental Cell, 2025: the authors acknowledge the generated numbers. One correction is in preparation, the other proposed.

All eight are still on Blacklight's list and are counted here.

**All journals of one publisher.** "Nature journals" means the 14 with the word Nature in their name. Communications Biology (14 papers) and Scientific Reports (12) have the same DOI prefix as Nature, 10.1038, but not the name, so they stand in gray.

**An independent test of each match.** The matches are Blacklight's work. This page counts its list, in two ways: from the CSV file and from the list inside the web page. Both give the same number for every journal. For one paper, the Alzheimer's study, it also runs the generator again: all 350 scores come out with seed 42, and none with seed 41 or 43.

**A later state.** The list is the one last changed on December 18, 2026, as saved on December 31, 2026.
