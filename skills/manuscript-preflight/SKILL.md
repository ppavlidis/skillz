---
name: manuscript-preflight
description: Pre-submission check of your own manuscript against its code, data and sources. Audits numbers, code, analyses and statistics, references and attributions, clarity, fairness and submission completeness, and writes one actionable report with a task table. Use for "preflight", "check my paper before I submit", "audit my manuscript / repo / figures", "are my numbers right". For reviewer-style scientific criticism (gaps, alternative explanations, what a referee will attack), use manuscript-critique.
---

# manuscript-preflight

**Question it answers:** is what the manuscript says true, traceable, reproducible and understandable?

It finds errors and weak spots. It does not certify a paper. Everything in the report was produced by a model and needs the author's verification before it is acted on or repeated.

## 0. Ask before starting (one message, then proceed)

- Which files are the manuscript, supplement, figures and legends? Which repo(s) and data folders produced them?
- Is any data under a data-use agreement, controlled access, or about identifiable people? If so, which folders must not be read. Do not print individual-level records into the session unless the author confirms that is allowed.
- Scope: **quick** (preparation script, numbers, references; no subagents) or **full** (all lanes). A full run on a data-rich paper uses a lot of tokens; say so before launching.
- Is this the first round? If an earlier `preflight/<date>/RESPONSE.md` exists, start by checking it (section 5).
- Whose manuscript is it? This skill is for your own work. A manuscript received for confidential peer review must not be processed unless the journal's policy permits it.

## 1. Prepare

```bash
python3 -I scripts/prep.py --out <project>/preflight/<YYYY-MM-DD>/prep manuscript.docx supplement.pdf --repo <analysis repo>
```

Run it from the skill folder, or give the script's full path. It converts `.docx`, `.pdf`, `.tex`, `.md` and `.txt` to line-numbered text and writes:

| file | content |
|---|---|
| `manifest.json` | sha256 of every input, commit and uncommitted-file count of each repo |
| `text/*.txt` | numbered text; every finding cites these line numbers |
| `residue.tsv` | drafting leftovers: TODO, XXX, ??, [CITE], bracketed notes, Word comments and tracked changes |
| `numbers.tsv` | every number with its line and context |
| `citations.tsv` | citation keys, DOIs and PMIDs found in the text |

Google Docs: ask the author to export `.docx`. Figures: read the rendered images as well as the legends. If a conversion looks wrong (two-column PDF, equations, tables), say so and ask for the source file.

Put `preflight/` in `.git/info/exclude` unless the author wants it tracked.

## 2. Rules for every lane

1. **Read-only.** Never edit the manuscript, code or data. Write only under `preflight/<date>/<lane>/`. To rerun something, copy the script there and redirect its outputs.
2. **Pin versions.** Record the hashes and commits from `manifest.json`. At the end, re-check them and say what changed while you worked.
3. **Every number you report is reproducible** from a command or script saved in your lane folder.
4. **Nothing from memory.** No PMIDs, DOIs, values or claims about a paper from recall. If the full text is not available, the verdict is *cannot check*, and the paper goes on a fetch list.
5. **Quote exactly.** Source quotes are exact substrings, with page or line.
6. **Report what passed.** The list of checks that confirmed the paper is as important as the findings, and so is the list of what was not checked.
7. **Separate the types:** *error* (wrong whatever one's choices), *fragile choice* (a defensible choice that the result depends on), *missing analysis*, *presentation*.
8. **No invented reasons.** Report what differs. Do not guess why an author did something.
9. **Nothing leaves the machine** beyond public metadata lookups (DOI, PubMed). Do not send the author's email, name or manuscript text to any service unless they ask.
10. **Be light on compute.** Prefer existing result files. Pilot any rerun longer than about 30 minutes, or hand it back as a task.

## 3. Lanes

Briefs, with the failure patterns each should hunt, are in [references/lanes.md](references/lanes.md).

| lane | question |
|---|---|
| numbers | Does every number and factual statement match the current outputs, and agree everywhere it appears? |
| code | Does the code compute what the text says it does? Does it run from a clean copy? |
| statistics | Does each claim follow from its test, and could the design produce the result as an artefact? |
| data | Are the inputs what the text says they are (samples, joins, labels, directions, exclusions)? |
| references | Do the references exist, with correct metadata, no retractions, and published versions where they exist? Use the `citation-validator` skill for the first pass. |
| attribution | Does each cited paper say what it is cited for? |
| clarity | What does a reader outside the subfield take away, and where do they get lost? |
| fairness | Is others' work, the authors' own result, the contrary evidence and the limitation set described even-handedly? |
| completeness | Methods, data and code availability, ethics, figure and supplement cross-references, journal limits. |

In a full run, give each lane to its own subagent so that no lane inherits another's conclusions. Give each one: this section 2, its brief from `lanes.md`, the paths from step 1, and the output format. Do not tell it what you expect it to find. Run code and numbers first if compute or budget is limited.

## 4. Report

Format, severity scale and `tasks.tsv` columns: [references/report-format.md](references/report-format.md). One `REPORT.md` that merges the lanes, removes duplicates and leads with what must be fixed before submission. Before including any severity 1 finding, open the evidence yourself and confirm it.

## 5. Response and next round

For each finding the author records a disposition in `RESPONSE.md`: *fixed* (give the commit or new text), *reworded* (old and new wording), *answered* (the finding is wrong or does not matter; give the evidence), *limitation* (accepted; say where the paper states it), *new analysis* (tracked task), *deferred*. The next round checks that fixes are right and answers are convincing before looking for new problems. Do not re-report closed items.
