---
name: manuscript-critique
description: Reviewer-style scientific criticism of a manuscript or project - gaps, alternative explanations, circular reasoning, missing controls and analyses, overreach, and what referees or opponents will attack first - delivered as ranked, actionable findings with anticipated rebuttals. Use for "review my paper like a referee", "adversarial review", "red team this", "what will reviewers say", "find the holes". For checking that numbers, code and references are correct before submission, use manuscript-preflight.
---

# manuscript-critique

**Question it answers:** suppose every number is right. Is the argument?

The aim is to find errors that would cost the work credibility and to make it stronger. It is a rehearsal by a model, not peer review, and its objections can be wrong.

## 0. Before starting

- Your own work, or work you are free to share. A manuscript received for confidential peer review must not be processed unless the journal's policy permits it. This skill does not write a review for you to submit under your name.
- Ask: the main claim in the author's words (one sentence), the intended venue and readers, who is most likely to disagree and why, and what the author already knows is weak. Keep the last answer away from the reviewers until their reports are in.
- If numbers or code have not been checked, say that `manuscript-preflight` should come first or alongside.
- State the cost: each reviewer is a separate agent reading the paper.

## 1. Prepare

Use the preparation script from the sibling skill (numbered text, hashes, repo commits):

```bash
python3 -I ../manuscript-preflight/scripts/prep.py --out <project>/critique/<YYYY-MM-DD>/prep <files> --repo <repo>
```

Rules 1 to 10 of `manuscript-preflight` section 2 apply: read-only, pinned versions, nothing from memory, reproducible numbers, no invented reasons.

## 2. Choose reviewers

Pick three to six from [references/roles.md](references/roles.md), plus any the field needs. Each runs as a separate agent that gets the paper, the repo, the role and the rules, and **not** your opinion, the author's list of weak points, or the other reviewers' findings. At least one reviewer reads only the manuscript and figures.

Reviewers play their role in good faith. They argue from evidence, do not attribute motives to anyone, and keep a professional tone: a review written as if an editor will read it is more useful than a hostile one.

## 3. Each reviewer delivers

1. **Letter**: a short referee report with a recommendation.
2. **Lead findings**: at most five bullets.
3. **Findings table**: ID; claim attacked (quote and line); type (*error / fragile choice / alternative explanation / missing analysis or control / overreach / presentation*); evidence; what would settle it (the specific analysis, control or rewording) and its cost; effect on the conclusion (none / weakens / reverses); confidence it survives the authors' reply (low / medium / high).
4. **Strongest case against the conclusion**, written as its best opponent would put it.
5. **What was tried that did not change the answer.** Complete, and as important as the findings.
6. **Disagreements** with the rest of the reviewer's own side.

A criticism that cannot say what evidence would settle it is marked as opinion.

## 4. Questions every round should reach

- What is the claim, and what is the shortest chain of steps from the data to it? Which step is weakest or untested?
- What else would produce this result? Confounding, selection, sample overlap, batch, reverse causation, an artefact of the method or the null.
- Is the reasoning circular: is the yardstick built from the same data or the same process as the finding?
- Could any result have counted against the interpretation? If each contrary result is explained away, say so.
- Which choices (threshold, universe, inclusion rule, model) does the result depend on, and which of them were made after seeing results?
- What positive control shows the method could have found the opposite?
- Does the strength of the title, abstract and last paragraph exceed that of the Results?
- What prior work answers, anticipates or contradicts this, and is it engaged with? Search for it, including preprints; do not rely on recall.
- What would the people criticized or affected say first, and which of their points does the current text fail to answer?
- What is the one analysis or experiment that would most change a sceptic's mind?

## 5. Synthesis

`SYNTHESIS.md`: **Answer** (does the conclusion stand, in two sentences); themes across reviewers; findings ranked by likelihood of rejection or a damaging public response; what held up; decisions for the author. Open the evidence for any finding that would reverse a conclusion before repeating it. Agreement between reviewers built on the same model is weak evidence; say so rather than counting votes.

`tasks.tsv` and the response dispositions are those in `../manuscript-preflight/references/report-format.md`, with one addition: **anticipated defence**, an objection the author will answer in the Discussion rather than by changing the work.

## Variants

- **Quick**: one reviewer working through section 4, no subagents.
- **Rebuttal rehearsal**: the five likeliest replies to publication, each with what in the current text answers it and what does not. Mark invented statements or personas as simulation at the top, never attribute invented words to a real person or organization, and keep the file private.
- **Proposal or thesis chapter**: same roles; replace "conclusion" with "aims", and ask whether each aim can fail informatively.
- After reviews arrive from a journal, use `respond-to-reviewers` if installed.
