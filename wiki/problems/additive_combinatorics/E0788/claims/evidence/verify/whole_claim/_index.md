---
name: problems/additive_combinatorics/E0788/claims/evidence/verify/whole_claim
desc: |
  Review of Wang's written proof of both bounds in Theorem 1.1.
created: 2026-12-22T04:35:17Z
updated: 2026-12-22T04:46:47Z
---

# problems/additive_combinatorics/E0788/claims/evidence/verify/whole_claim

[[problems/additive_combinatorics/E0788/claims/evidence/verify/_index|..]]

[[problems/additive_combinatorics/E0788/claims/evidence/verify/whole_claim/grade|grade]]: Grade of the written review of both bounds and the deduction for
Problem 788.

[[problems/additive_combinatorics/E0788/claims/evidence/verify/whole_claim/report|report]]: Independent review of Wang's theorem on distinct-pair sums, including
the quantitative exponent for all sufficiently large lengths.

***

## Review inputs

The [extracts and source locators](../../assets/whole_claim/subject.md)
identify the frozen `subject.md` of 22 December 2026 at 04:22:45 UTC.
The contract was
[verification.md](../../../../../../../../docs/verification.md)
as read that day. A fresh independent GPT-6 reviewer and a distinct
GPT-6 grader in a fresh context had the local statements and the two
PDF selections named there. The grader also had the report. Neither
reader reported excluded exposure.

## Scope and source checks

The [report](report.md) returned **refutation-failed** for both bounds
of Wang's
[[../library/additive_combinatorics/wang_2026_proposed_solution_erdos_problem_788/theorem_1_1|Theorem 1.1]],
including the quantitative exponent and the application to the
original intervals. The [grade](grade.md) was **PASS**. Both readers
examined all 15 pages. The upper bound gives the fixed-$\epsilon$
conclusion of Remark 1.2. That conclusion alone would leave the rate
undetermined.

The coloring theorem of Alon, Krivelevich and Sudakov was checked at
statement depth. Its Theorem 1.1 omits the range of $F$. The review
uses $2\le F\le d^2$, adjusts the maximum degree by adjoining a
disjoint star and checks the upper endpoint. Theorem 2.1 on p. 2
also suffices in the middle range. The review derives the needed
cases of Pinsker's inequality and the Hamming ball estimate, and
checks both applications of Bertrand's postulate. Neither reader
inspected books [9] and [10]. The attribution to Choi is from Wang,
pp. 1–2 and 15. No earlier bound enters the proof.

This review covers the written argument only. It gives no verdict
on the Lean files, later revisions or the 1971 primary source.

## Filing

The subject preserves both local excerpts. The source list identifies
the supplied PDFs by the names used in the report and grade, with
locators and statements in place of the reading copies. The private
revision and reading instructions are omitted.

Filing added metadata and a separator below each title and wrapped
the prose of the report and grade. The mathematical wording, dates
and verdicts are unchanged.
