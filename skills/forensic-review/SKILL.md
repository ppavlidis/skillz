---
name: forensic-review
description: Routine post-publication check of someone else's published paper, built on manuscript-preflight. Collects the paper, supplements, corrections and retractions, commentary, press and social media, code repos and data; runs the audit lanes; stops after the standard phase with a short list of questions for the user about how deep to go. Use for "forensic review", "post-publication review", "check this paper", "audit this paper", "someone sent me this paper".
---

# forensic-review

If `local.md` exists in this skill's folder, read it first: it holds the owner's standing checks, note locations and access limits, which apply on top of what follows.

**Question it answers:** do the published paper's claims follow from its own supplements, code and data, and has anyone already said so?

It is `manuscript-preflight` pointed at a paper that is already out, with a fixed collection phase in front. Reuse that skill's `scripts/prep.py`, lane briefs (`references/lanes.md`) and report format (`references/report-format.md`). Do not copy them. They are in the sibling folder `../manuscript-preflight/`.

Everything produced is a model's output and needs the user's verification before it is repeated. The skill finds problems and records what was checked. It does not certify a paper.

## Rules (in addition to preflight section 2)

1. **Published, public material only.** The paper and everything on this list are public. Do not process a manuscript under confidential review.
2. **Keep the requester out of it.** If the paper came from a job applicant, a student or a colleague, do not put their name in notes, file names, search queries or repo names. The review is of the paper.
3. **Nothing outward.** No email, PubPeer post or comment, issue on a repo, or contact with authors. Drafts only when asked, and the user posts them.
4. **Local only.** Keep the analysis folder local (local git, no remote). Never put it in a public repo.
5. **Rate limits and access.** Respect publisher rate limits and terms of access. Never enter credentials, never get past a bot check or CAPTCHA; hand the item to the user.
6. **Retracted or corrected papers:** say so first, with the notice's own wording, before anything else.

## Standard phase (always run, in this order)

1. **Intake.** Identify the paper by DOI. Confirm title and journal against the DOI record, not memory. Ask the user only what is missing: the paper identifier, and whether any data is restricted.
2. **Status.** Retraction, correction, expression of concern (Crossref and PubMed record; Retraction Watch). Preprint versus published version, and what changed.
3. **Paper and supplements.** Full text, every supplementary file, source data. Fetch supplements in the same step as the paper. Hash everything (`prep.py` manifest). Record what could not be obtained.
4. **Commentary.** PubPeer, PubMed comments and letters, forward citations that dispute or fail to replicate, author replies, bioRxiv comments.
5. **Press and social media.** Only when the paper is topical or in a high-profile journal: press coverage, press release claims against the paper's claims, and the authors' own posts. Quote exactly; do not summarize sentiment.
6. **Code.** Repos named in the paper (and a search for others by the authors): release or tag matching the paper, licence, commit history around submission, issues, whether it runs from a clean copy, whether results files are present.
7. **Data.** Accessions: do they exist, are they public, do sample counts and labels match the text. If large, check metadata and counts only; ask before downloading.
8. **Lanes.** The preflight lanes that apply to a published paper: numbers, code, statistics, data, references, attribution, fairness. Skip clarity and completeness unless asked. Run quick checks inline; give lanes to subagents only on a full run.
9. **Standing checks** (always, unprompted; run them as soon as the paper's gene lists are in hand, do not wait to be asked):
   - any gene list the paper reports (differential expression or splicing, hit lists, signature genes): if the `gene-list-check` skill is installed and has reference tables configured, run it (`../gene-list-check/SKILL.md`), with the tested genes as the universe whenever the paper has them, once per list and per tissue. Give the headline in the first answer. If it is not configured, list this under "not checked";
   - donors, banks and sample overlap with other datasets;
   - confounders: could the design produce the result through them (for post-mortem tissue, for example, pH, agonal state and post-mortem interval);
   - controls: does the paper show positive and negative controls, and do they work;
   - anything further listed in `local.md`.

## Report

`REPORT.md` in the audit folder, in preflight's format (severity scale, task table), leading with status, then findings by severity, then what passed, then what was not checked and why. Then any summary note `local.md` asks for.

## Stop and ask (end of the standard phase)

Do not go deeper unasked. Close the standard phase with a short list of options and a cost for each, for example: rerun the authors' code, reanalyse the deposited data, compare against other datasets, a contact-ready summary for the user's own judgement. Wait for the answer.
