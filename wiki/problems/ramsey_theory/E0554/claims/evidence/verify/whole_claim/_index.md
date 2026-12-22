---
name: problems/ramsey_theory/E0554/claims/evidence/verify/whole_claim
desc: |
  Assessment of Mills's Theorem 2.1, Corollary 2.2 and their
  application to Problem 554.
created: 2026-12-22T06:56:31Z
updated: 2026-12-22T06:56:31Z
---

# problems/ramsey_theory/E0554/claims/evidence/verify/whole_claim

[[problems/ramsey_theory/E0554/claims/evidence/verify/_index|..]]

[[problems/ramsey_theory/E0554/claims/evidence/verify/whole_claim/grade|grade]]: Grade for the review of Mills's proposed solution to Problem 554.
The bound fails at $n=1$ and the proof fails for $n\ge2$.

[[problems/ramsey_theory/E0554/claims/evidence/verify/whole_claim/report|report]]: Review of Mills's proposed solution to Problem 554.
The bound fails at $n=1$ and the proof fails for $n\ge2$.

***

## Review inputs

The [frozen extracts](../../assets/whole_claim/subject.md)
reproduce the Statement, Formulation and Claim examined on
22 December 2026 UTC, frozen at 05:00:27 UTC. The contract was
[the verification guide](../../../../../../../../docs/verification.md)
as read that day. The reading copy `mills.pdf` contained §§1–2
and the references on pp. 1–3 of
[Mills's Zenodo v2](https://doi.org/10.5281/zenodo.22883486).

The readers checked both inequalities in `bondy.pdf`, Bondy and
Erdős, §4, p. 53. The report gives a proof of the lower bound.
The excerpt states the upper bound without proof. The separate
reading `ageron.pdf` supplied Corollary 2.9 and its proof on p. 7
of [Ageron et al.](https://arxiv.org/abs/2112.03175v2).
The readers checked the deduction of the triangle estimate from
the stated recurrence for Schur numbers. The construction behind
that recurrence was outside the reading.

## Findings

An independent GPT-6 reviewer returned **refuted-as-stated** for
Theorem 2.1 and Corollary 2.2. At $n=1$ the ratio is identically
one. For the restriction to $n\ge2$ and the proposed solution of
Problem 554, the [report](report.md) finds the proof defective
and the statement unresolved. The cited cycle upper bound has a
factorial where Mills uses a power of two. A separate GPT-6 reader
independently checked the formulas and the counterexample and
[graded the review](grade.md) **PASS** on all three points. Both
worked in fresh contexts.

The readings exclude the Day–Johnson lower bound, the separate
comparison for $n\ge4$ and the formal submission. The review
uses hand calculations only.

## Filing

The subject record omits the private revision and initial handling
instructions. It identifies the reading copies by edition and page.
The report and grade retain their full text with page metadata and
a separator added.
