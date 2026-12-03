# Report format

## REPORT.md

1. **Scope.** Files and sha256 prefixes, repo commits, date, lanes run, whether anything changed during the run.
2. **Answer.** Two or three sentences: is it ready; what would a reader be misled about today.
3. **Fix before submission.** Severity 1 findings only, most consequential first, each in two to four lines: where, what the paper says, what the evidence shows, what to do.
4. **Findings by lane.** Table: ID, severity, type, location, finding, evidence, effect on the number, effect on the conclusion (none / weakens / reverses), confidence it is right (low / medium / high).
5. **Checks that passed.** What was verified and how much of it (for example "21 of 25 headline numbers reproduced").
6. **Not checked.** What was skipped, could not be checked, or needs a fetch, a long run or the author's knowledge.
7. **Decisions for the author.** Choices that are theirs: which model or threshold to lead with, how strongly to word a claim.

Write plainly. State what the paper says and what the files show. Keep the main report short enough to be read; detail stays in the lane folders.

## Severity

| | meaning |
|---|---|
| 1 | A wrong number, claim, attribution or computation, or something that changes a conclusion |
| 2 | Overstated, unsupported as written, missing control or caveat, stale value in the body |
| 3 | Wording, rounding, presentation, metadata |

## tasks.tsv

`id  severity  owner  action  location  evidence  effort  status`

- `id`: lane prefix and number (NUM-001, CODE-001, STAT-001, DATA-001, REF-001, ATTR-001, CLAR-001, FAIR-001, COMP-001).
- `owner`: a role or a person the author names; `author` if unknown.
- `action`: one line that can be done without reading the report.
- `location`: `file:line` using the numbered text from `prep/`, or `script:line`.
- `effort`: minutes / hours / days.
- `status`: open until the author gives a disposition.
