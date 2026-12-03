# Lane briefs

Each pattern below has turned up in real pre-submission review rounds. They are places to look, not a checklist to tick: report only what the evidence shows.

## numbers

Trace each number in `prep/numbers.tsv` that carries a claim to the file or script that produced it. Recompute where cheap.

- Values left over from an earlier run (old sample count, old gene set) beside updated ones.
- The same quantity given differently in abstract, text, figure, legend and supplement.
- A funnel or breakdown whose parts do not add to the total.
- Output files older than the inputs they claim to use (compare recorded hashes or timestamps).
- A number copied correctly from a source that no longer supports it, or from the wrong row or contrast.
- Two numbers compared that use different statistics, models, gene sets or populations.
- A denominator that is a subset ("agree in 76 of 76" when only both-significant pairs are counted).
- Rounding that changes a reading; "about", "up to", "at least" that the values do not support.
- Provenance claims about who did what: "checked by hand" when a model or script did it.
- Tests that pass vacuously (for example, matching a number as a substring anywhere in the text).

## code

- Joins by row position, silent many-to-many joins, dropped rows with no count.
- Sign and direction conventions (case minus control) across every source.
- Identifier mapping: stale symbols, spreadsheet date corruption, multi-gene probes, species.
- Missing values filled with a default (median, zero) that the result depends on.
- Hard-coded counts, paths or gene lists; figure scripts with typed-in numbers.
- Seeds, ties, threshold directions (`<` against `<=`), off-by-one in permutation p values.
- Model formulas against the Methods text, term by term.
- Clean-copy test: clone to a scratch folder and run the build or tests. List what only works because of untracked files.

## statistics

For each headline sentence and section title: does it follow from the numbers under it?

- "No difference", "not improved", "the same" asserted from a non-significant test. Ask for the interval and the power.
- The unit of replication: shared donors, samples, cohorts or inputs counted as independent.
- Comparisons confounded with sample size, platform, year or tissue.
- A median or pooled value driven by one item (leave-one-out).
- The null model: its universe or background, its weights, and what happens at other defensible settings.
- Group differences claimed from one group being significant and the other not.
- Covariate adjustment with no placebo or negative-control comparison.
- Which analyses were planned and which were added after seeing results; how many were run.
- Positive and negative controls: present, comparable to the main analysis, and reported even if unflattering.
- Every p value: test, statistic, degrees of freedom or n; effect sizes with intervals.

## data

- Spot-check a random sample of extracted or curated records against the original source; report the error rate with n.
- Sample counts per group against the source metadata; arrays or libraries counted as people.
- Exclusions: stated, applied everywhere, and not changed after results were seen without saying so.
- Labels and sex or genotype checks that could reveal swaps.
- Records produced by a language model: how were they verified, and on how many?

## references

Run `citation-validator` first if installed. Then: retractions, corrections and expressions of concern; preprints now published; epub against issue year; truncated or mangled metadata; names in text with no reference; reference entries that are a whole book where a chapter is meant; duplicates.

## attribution

One row per (sentence, reference). Verdict: *supported*, *partly supported* (the paper says something narrower or different), *not supported*, *misattributed*, *cannot check*. Check direction, population, tissue, measure and strength of claim. Give the quoted passage and page. A review cited for a primary finding, or a negative report cited as positive, counts.

## clarity

Read as two or three specific outsiders (name their training). Do this lane without the repo, from the manuscript and figures alone. If the `scientific-writing` skill is installed, apply its rules as well, to this lane and to fairness, and report departures as severity 3 unless they change what a reader would conclude.

- What does each take from the abstract alone? Does the body support that reading?
- Where do they get lost: undefined terms, internal vocabulary, unitless statistics with no reference point, a key idea defined late.
- One signal explained by several different accounts in different places.
- Figures: can each panel be read from the figure and legend; do panel titles say what is plotted and figure titles what the figure shows; do points, bars and lines have a stated meaning.
- Drafting leftovers (`prep/residue.tsv`).

## fairness

- Describe others' studies as their authors would recognize them; report what they did to address the problem being raised.
- Words that assign motive, carelessness or dismissal.
- Named studies said to contain errors: is each error verified against the source, and is the severity right? Flag for the author whether the people concerned have been contacted.
- Contrary evidence in the authors' own results that is missing, buried or only in the supplement.
- Standards applied to others that the paper does not meet itself.
- Limitations present where a reader looks (abstract and discussion), and conclusions no stronger than they allow.
- Conflicts of interest, overlap between authors and criticized or praised work.

## completeness

- Every figure, table and supplementary item cited, in order, and existing.
- Methods sufficient to repeat each result; software versions; the `methods-section` skill can help draft.
- Data and code availability statements that are true today (links resolve; accession numbers are public).
- Ethics, consent, funding, contributions, competing interests.
- Journal limits: words, figures, references, abstract structure.
