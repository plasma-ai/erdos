---
name: problems/factorials_binomials/E0390/claims/evidence/verify/whole_claim
desc: |
  Review of Wang's exact constant for the largest factor.
created: 2026-12-22T05:16:41Z
updated: 2026-12-22T05:16:41Z
---

# problems/factorials_binomials/E0390/claims/evidence/verify/whole_claim

[[problems/factorials_binomials/E0390/claims/evidence/verify/_index|..]]

[[problems/factorials_binomials/E0390/claims/evidence/verify/whole_claim/grade|grade]]: Grade for the review of Wang's exact constant for the largest factor.

[[problems/factorials_binomials/E0390/claims/evidence/verify/whole_claim/report|report]]: Written review of Wang's exact constant for the largest factor.

***

## Scope and verdict

The independent mathematical reviewer (GPT-6) began at 05:01 UTC on
22 December 2026 and found **refutation-failed** for both bounds,
including the exact rational allocation. A distinct grader (GPT-6)
gave **PASS** at 05:12 UTC. Both worked in fresh contexts and reported
no excluded exposure.

The [report](report.md) derives the normalization and sieve bounds
at the literature boundaries it lists. It uses the exact rational
in (1.1), the five small-scale choices in §5.2 and the excess logs
in (8.4). It excludes the final printed decimal digit and a literal
application of (5.4) at every scale. The [grade](grade.md) covers
the same readings. Neither record certifies the Lean development.

## Independent computation

The reviewer and grader each ran the self-contained calculation and
the comparison with all 211 input quadruples. Both forms finish with
`verified`. The comparison reads Wang's program as text. The check
covers loads through 401, overlap margins, bottom markers, descents
and donor choices. Its rejection control changes the labels of rows
105–120 to 211. Nagura's theorem handles the infinite tail.
See the end of the [report](report.md) for the commands and results.

## Inputs and filing

The [frozen subject](../../assets/whole_claim/subject.md) identifies
the statement, original claim, proof edition and premise extracts by
their reading filenames. The contract was
[docs/verification.md](../../../../../../../../docs/verification.md).
The reviewed mathematics is unchanged. The snapshot omits the local
revision and handling instructions. The report and grade gained page
metadata, titles, separators and dollar math delimiters.
The snapshot restates the calculation scope at the freeze. The
[checker](check.py) is the unchanged Python block from the report.
The reproduction commands and references to the block in the report
and grade now point to this file.
