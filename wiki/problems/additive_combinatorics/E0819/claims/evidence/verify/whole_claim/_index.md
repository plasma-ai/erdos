---
name: problems/additive_combinatorics/E0819/claims/evidence/verify/whole_claim
desc: |
  Written review of Davis's finite probability vectors, the cutoff
  formula for Problem 819 and the family bound for Problem 840.
created: 2026-12-22T04:51:02Z
updated: 2026-12-22T05:01:40Z
---

# problems/additive_combinatorics/E0819/claims/evidence/verify/whole_claim

[[problems/additive_combinatorics/E0819/claims/evidence/verify/_index|..]]

[[problems/additive_combinatorics/E0819/claims/evidence/verify/whole_claim/grade|grade]]: PASS for the three refutation-failed verdicts on Davis's written argument
for Problems 819 and 840. No repair required.

[[problems/additive_combinatorics/E0819/claims/evidence/verify/whole_claim/review|review]]: Review of 22 December 2026. The verdict is refutation-failed for the
construction and each answer to Problems 819 and 840.

***

## Subject

The [frozen extracts](../../assets/whole_claim/subject.md) identify
both statements and both Davis claims at 04:35:35 UTC on 22 December
2026, with the conventions, premises and reading instructions. The
contract was [verification.md](../../../../../../../../docs/verification.md)
as read that day.

Cinna Davis's
[Sharp asymptotics for the Erdős–Freud sumset problems](https://github.com/1337isnot1337/solved-conjectures/tree/a86ffb2afdd3490c3ea73829e9b96f75854173a8/research/erdos-819-quasi-sidon/sharp)
of 11 December 2026 supplied the entire written argument. The
[MIT license](../../assets/whole_claim/LICENSE) covers the retained
text. The short filenames refer to these copies.

- [README.md](../../assets/whole_claim/README.md) states the results
  and gives the two deductions. The reading copy excludes original
  lines 3–4, an editorial paragraph and a blank line.
- [sparse.md](../../assets/whole_claim/sparse.md) constructs the
  labelled sets. The earlier digit construction it links is background
  and was outside the review.
- [packing.md](../../assets/whole_claim/packing.md) places the marks,
  deletes conflicting edges and counts the sums after lifting.
- [lifting.md](../../assets/whole_claim/lifting.md) gives the finite
  hypotheses, simultaneous linear maps and recovery of edge inputs.

`jy.pdf` denotes pp. 1–3 of the library's
[Johnston and Yang, arXiv:2204.01980v2](../../../../../../../../library/primes/johnston_yang_2022_some_explicit_estimates_error_term_prime_number_theorem/johnston_yang_2022_some_explicit_estimates_error_term_prime_number_theorem.pdf).
The reading checked the statement and use of
[[../library/primes/johnston_yang_2022_some_explicit_estimates_error_term_prime_number_theorem/corollary_1_3|Corollary 1.3, (1.6), p. 2]].
The proof of that estimate was outside the selection. The separate
elementary argument in the report supplies all the primes needed.

## Verdicts

The [[problems/additive_combinatorics/E0819/claims/evidence/verify/whole_claim/review|independent review]]
and [[problems/additive_combinatorics/E0819/claims/evidence/verify/whole_claim/grade|grade]]
each have sections “Shared realization”, “Problem 819” and
“Problem 840”. Each verdict was **refutation-failed**, graded
**PASS**. The mathematical reviewer and the distinct grader worked
in fresh contexts. Both had the inputs above and the grader also
had the report. Neither disclosed any excluded exposure or found a
subject defect. No computation, formalization or other edition was
part of these findings.

- The [[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_819_realization|shared construction]]
  works for each fixed finite probability vector, including vectors
  with zero entries, at every sufficiently large length.
- [[problems/additive_combinatorics/E0819/claims/2026_12_11_davis|Problem 819]]
  needs just one cell. The result covers both bounds, exact size,
  doubles and the inclusive cutoff through all lengths. It gives
  no second term.
- [[problems/additive_bases/E0840/claims/2026_12_11_davis|Problem 840]]
  uses general vectors for attainment. The universal upper bound
  uses only the family hypothesis. No fixed-length maximum,
  minimizing density or numerical evaluation of the infimum follows.

## Filing

The extracts omit a local revision identifier and handling instructions.
In `sparse.md` the relative link `../few-differences.md` is written
as an absolute URL to the same file in the pinned repository.
The other three reading copies are unchanged.
The report and grade have page metadata, a separator after each title
and wrapped prose. The grade names the filed report `review.md` in
place of `report.md`. Both problem statements are unchanged. The
claims record the acceptance and clarify the conventions with the
same mathematical scope. No verdict, deduction or date changed.
