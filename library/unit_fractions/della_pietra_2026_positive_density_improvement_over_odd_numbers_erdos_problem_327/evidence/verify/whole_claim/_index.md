---
name: unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/evidence/verify/whole_claim
desc: |
  Both finite density bounds in Donald Della Pietra's revision of
  30 July 2026, with the independent calculation for Table 1.
created: 2026-12-22T05:02:36Z
updated: 2026-12-22T05:02:36Z
---

# unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/evidence/verify/whole_claim

[[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/evidence/verify/_index|..]]

[[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/evidence/verify/whole_claim/grade|grade]]: PASS on 22 December 2026 for both refutation-failed verdicts on
the revised proof of Problem 327. No change to either result.

[[unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/evidence/verify/whole_claim/review|review]]: The independent review of 22 December 2026 returned refutation-failed
for both finite density bounds in Problem 327.

***

## Subject

The [frozen subject](../../assets/whole_claim/subject.md) of
22 December 2026 at 04:33:26 UTC gives the Statement of
[[../wiki/problems/unit_fractions/E0327/_index|Problem 327]],
the mathematical part of
[[../wiki/problems/unit_fractions/E0327/claims/2026_07_29_della_pietra|Della Pietra's claim]]
and a direct argument for Proposition 2.1. The contract was
`docs/verification.md` as read that day. The names in the review
and grade identify these supplied extracts.

- `327.pdf` was the mathematical text of the
  [30 July 2026 revision](https://github.com/donalddellapietra/erdos-327-proof/blob/a7201442f71af90a8e7b930f993c8eec69f685cf/erdos-327-positive-density-della-pietra.pdf),
  pp. 1–13 through the proof of Theorem 1.1, the mathematical
  errata on p. 14 and references on p. 15. Pages 1, 2, 13 and 14
  were masked in part to exclude status, formalization and
  disclosure material. The subject supplies the second conclusion
  from the opening of p. 2 separately. Corollary 4.3 on p. 8
  states it in full. The grader found the locator unambiguous.
- `327.py.txt` and `327-cert.py.txt` were the
  [wrapper](https://github.com/donalddellapietra/erdos-327-proof/blob/a7201442f71af90a8e7b930f993c8eec69f685cf/paper/supplement/verify_certificate.py)
  and its [target](https://github.com/donalddellapietra/erdos-327-proof/blob/a7201442f71af90a8e7b930f993c8eec69f685cf/controls/verify_two_endpoint_anatomy.py)
  at the same revision, read as text only.
- `breteche.pdf` was pp. 1–5 of de la Bretèche and Tenenbaum,
  [arXiv:2403.19320v6](https://arxiv.org/abs/2403.19320v6).
  Claims checked for §2 and
  [[unit_fractions/breteche_tenenbaum_2024_mean_values_arithmetic_functions_application_sums_powers/theorem_3_1|Theorem 3.1]],
  including the application to the two families of linear forms.
  The review also gives a direct proof of the two needed bounds.
  The proof of the external theorem was outside scope.

The supplied source excerpts and programs are identified by those
editions and paths. No copies of the outside files are included here.

## Review and grade

The [independent review](review.md) and [grade](grade.md) were
completed on 22 December 2026 UTC by separate mathematical readers
(GPT-6) in fresh contexts. The reviewer reported no excluded exposure.
The grader found none and treated the supplied alternative derivation
as mathematics to check. The grade was **PASS** for each verdict of
**refutation-failed**.

- Corollary 4.3 constructs a set of size at least $cN$ for the
  multiplier 2 condition, at every sufficiently large $N$.
- Theorems 1.2 and 1.1 use the location and divisibility properties
  of that set to beat the odd count by a positive proportion of $N$.

The second erratum on p. 14 gives a mistaken reason to weaken (14).
Since $w<2u+w$, the equality suffices and the printed inequality
still holds. The review explains the block cutoff, the actual boxes
and the order of limits. No change to either conclusion was required.
The project owner authorized acceptance on this graded written
evidence. The review does not certify the earlier edition, companion
paper, Lean development or any infinite-set assertion.

## Reproduction

The [reviewer's calculation](util/check_parameters.py) uses rational
bounds for the exponential to enclose the five entries of Table 1.
From this directory run

```sh
nice -n 19 python3 -I -B -S util/check_parameters.py
```

The grade records a rerun, seven failure tests and an independent
logarithm series calculation. The manuscript's two programs supplied
no execution evidence.

## Filing

The frozen subject replaces the internal revision and private reading
directions with the UTC time, contract and scope. The problem passage,
claim extract and deduction of Proposition 2.1 are unchanged. The
claim extract stops after the two conclusions, with a closing period.
The current pages state the same results directly, add proof summaries
and record the review. The library pages are editorial accounts of the
reviewed source.

The report and grade gained page metadata, title separators and line
wrapping. The report is filed as `review.md`. Its name in the grade
and the paths to the contract, subject and calculation in both records
reflect this layout. The calculation itself is unchanged. All dates,
mathematical checks, exclusions and verdicts stand as supplied.
