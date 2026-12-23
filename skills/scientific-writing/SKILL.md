---
name: scientific-writing
description: >
  Paul's rules for writing and editing scientific prose: manuscripts, supplements, figure legends and titles, methods, and any text drafted for a paper. Use whenever drafting, rewriting, fact-fixing or reviewing such text, and include these rules in prompts to agents that write it. Complements the humanizer plugin (which removes generic AI tics); this skill holds the content and argument rules Paul has given directly.
---

# Scientific writing: Paul's rules

These come from Paul's own corrections to a manuscript draft. They apply to every paper. Where a project's CLAUDE.md conflicts, the project wins.

## 1. Only the point

- Each sentence carries what the argument needs at that spot. Cut everything else.
- Don't list background categories, side facts or a source's other findings to show coverage.
  - Bad: "The DE prior appears to arise from a number of phenomena, including genes associated with sex, the extracellular matrix, the immune system and stress responses."
  - Good: "Many of the genes with the highest DE prior are stress-response genes." Stress is the point there.
- No rhetoric: no throat-clearing, no framing sentences, no "importantly", no drama ("Two things stand out").
- Before keeping a clause, ask what it does for the argument here. If it only shows that you read the source, cut it.

## 2. Say it once, plainly

- One idea per paragraph, 3–5 sentences, leading with the finding in plain words.
- Say a result once:
  - don't open with a verdict sentence and then give unconnected evidence;
  - don't close a paragraph by restating it;
  - connect the steps instead: state the question, give the evidence, then "so…"; or put "because" or "for example" in front of the evidence.
- Don't repeat a number between Results and Discussion. The Discussion interprets; it doesn't restate.
- If the same comparison shows up in several places, make it once and point to it elsewhere.
- Write for a newcomer: define each term at first use, and bold the term there.

## 3. No walls of text or statistics

- Join clauses with full stops, not ";" or ":". The ";/:" chain is the em-dash tic in disguise.
- Numbers only where they carry the point. Otherwise say "(Fig. 3b)" and let the figure and legend hold the numbers.
- Lead with effect sizes and 95% confidence intervals; P values are secondary and can stay in tables. For gene-set tests, use intervals that allow for correlation among genes (permutation or variance inflation).
- Every P value comes with its test, its statistic and its degrees of freedom (e.g. "Mann–Whitney U = 140, P = 0.30"; "Welch t(82) = …"). Check the source for which test was run.
- Caveats are one short sentence, not nested parentheticals.
- Secondary numbers and ranges of non-significant tests go to the supplement or a hidden comment, not the sentence.

## 4. No causal or motion verbs for associations

- Never write "moves with", "tilts", "leans", "rises and falls with", "drives", "pulls", "shifts" (for an association) or "goes with". Never write "the SZ way" or "the pH way".
- Use "correlates with", "is associated with", "is higher/lower where…", or "changes in the same direction as". Use "tracks" sparingly.
- Don't state an inferred cause as fact. Say what was measured and that it is consistent with the explanation. Example: "correlates with other red blood cell genes, as expected if it comes from blood in the tissue", not "reflects blood in the tissue".
- Real change over time (a time course, a treatment) can use change verbs.

## 5. No jargon or internal vocabulary

- Analysis-repo terms never reach the reader. Examples: donor-separate, study tier, cohort tier, dataset-region, list path, T1–T6, "the sixth kind", route names, option letters.
- Give things plain names, defined once: "datasets with no donors in common", "counting each study once", "no difference, or too small to be useful".
- Figure panel titles say what is plotted, in whatever way saves the reader the most effort. The figure's title in the legend can say what the figure shows. Axis labels follow the pattern WHAT (HOW). Each panel says what one point, bar or line is.
- Section headings in a manuscript and slide titles generally say what is shown ("X is lower in Y"), not only the topic ("Analysis of X"). Don't force it where a plain label reads better.
- No vague gesture verbs in titles or headings ("follows cell type"). Where one states a finding, name the finding and the direction.
- No cute, clipped titles ("after hypoxia, more", "resembles none", "fall, not rise"). State both sides of the comparison and the extent when the finding is partial ("in 5 of 15 contrasts, P < 0.05 uncorrected").

## 5b. Figure legends are short and say what the figure cannot

- A legend does not repeat what is on the figure. Do not walk through colours, symbols, line types or axes; the figure and its own labels carry those. Define an abbreviation or an unusual mark only when the reader cannot work it out.
- Say what a reader needs to interpret the panel: what one point, bar or row is, what the main pattern is, the statistic that backs it (effect size with interval, n, the test), and the one caveat that changes how to read it.
- Aim for about half the length of a first draft. A panel gets one or two sentences. The figure title says what the figure shows.
- Methods, definitions of how something was computed, and secondary numbers go to Methods or the supplement, not the legend.
- Keep the author's own sentences in a legend unless asked; trim your own.

## 6. Accuracy and voice

- Never invent a rationale. A "why" goes in only if it was measured, is visible in the data, or the author said it.
- Don't overstate. Match the strength of each claim to the evidence ("may contribute to", not "is responsible for"). Use "most consistent" rather than "only" unless the data show it.
- Check every number against its source file before printing it. Check every citation against what the paper actually says: the measure, the direction, the population.
- State only the final definitions. Never narrate earlier versions ("the earlier 176-gene set", "before the correction").
- Supplementary Notes run: question → Methods (short) → Results (by finding, in figure-panel order) → a short Discussion that never repeats the Results.
- Canadian English (-ize, -our, -re, grey, haemoglobin, analysed). Use first person singular when there is a sole author.

## 7. Editing someone's prose

- Change only what is flagged or wrong. Keep their sentences and voice. Don't merge or rephrase sentences that aren't flagged.
- Back up the file before a rewrite. Commit their uncommitted edits first, and re-read the file from disk right before writing.
- Keep hidden comments minimal; the author reads them in the editor.

## 8. Comments in the manuscript file (Paul's convention)

- `<!-- SRC: ... -->` is provenance (script, table, repo-relative paths). Agents write these.
- `<!-- NOTE: ... -->` written by Paul is an instruction to the agent. Before any other work on a manuscript file, grep it for `NOTE` and do each one. Replace a done NOTE with the text it asked for (plus a SRC comment for any number) or remove it. If a NOTE cannot be done, say why in the reply and leave it.
- An agent's flag for Paul is `<!-- NOTE (Claude): ... -->`, so the two kinds cannot be mixed up. Paul resolves these himself; do not delete them.
- Also grep for `fc` (fact-check) markers only when Paul starts a fact-check pass.
