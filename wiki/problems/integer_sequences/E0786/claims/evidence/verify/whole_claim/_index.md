---
name: problems/integer_sequences/E0786/claims/evidence/verify/whole_claim
desc: |
  Review of Li's proof for both distinct-factor questions.
created: 2026-12-22T05:15:52Z
updated: 2026-12-22T05:15:52Z
---

# problems/integer_sequences/E0786/claims/evidence/verify/whole_claim

[[problems/integer_sequences/E0786/claims/evidence/verify/_index|..]]

[[problems/integer_sequences/E0786/claims/evidence/verify/whole_claim/grade|grade]]: Grade of the review of Li's proof for Problem 786.

[[problems/integer_sequences/E0786/claims/evidence/verify/whole_claim/report|report]]: Independent review of Li's written proof for Problem 786.

***

## Scope and verdict

On 22 December 2026 the independent [reviewer](report.md) (GPT-6)
found **refutation-failed** at 05:04–05:07 UTC for both distinct-factor questions.
A separate [grader](grade.md) (GPT-6) gave **PASS** at 05:08 UTC.
They worked in distinct fresh contexts. Neither audited Lean.

Theorems 1 and 2 give both negative answers. The report checks
the Rosser–Schoenfeld inequalities at statement level and verifies
their use. The grade requires replacing `logarithmic density, and with it`
by `upper logarithmic density, and with it` in the claim. The frozen
text retains the original. Existence of ordinary logarithmic density
is refuted. Repeated factors and optimal constants are outside scope.

## Inputs and filing

The [frozen subject](../../assets/whole_claim/subject.md) lists the
statements, claim extract, editions and pages of the reading copies.
The PDFs are omitted. The review followed
[docs/verification.md](../../../../../../../../docs/verification.md).
No native L-claims were used. The subject omits the internal revision
and handling instructions. The records add page metadata and separators.
