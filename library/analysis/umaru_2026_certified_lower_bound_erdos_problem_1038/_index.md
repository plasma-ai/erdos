---
name: analysis/umaru_2026_certified_lower_bound_erdos_problem_1038
desc: |
  States a lower bound of 229/125 for the length of the real unit
  sublevel set of any monic nonconstant polynomial with all roots in
  the real interval [−1,1].
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# analysis/umaru_2026_certified_lower_bound_erdos_problem_1038

[[analysis/_index|..]]

[[analysis/umaru_2026_certified_lower_bound_erdos_problem_1038/inf_lower_bound|inf_lower_bound]]: States that the infimum of the sublevel lengths is at least 1.832.

[[analysis/umaru_2026_certified_lower_bound_erdos_problem_1038/sublevel_measure_lower_bound|sublevel_measure_lower_bound]]: States that each admissible polynomial has a real unit sublevel set of
length at least 229/125.

***

Nakamoto Umaru, *A Certified Lower Bound of 229/125 = 1.832 for Erdős
Problem #1038*, Lean 4.36.0 with Mathlib, 5 December 2026. The edition read
is the
[source](https://github.com/hhmm-umr/erdos-1038-lower-bound/tree/fb1f119ce74c07bad1dde60e0c8e6b2dcbcfa985)
identified by
[Palomar 000054 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-05-000054&version=1).
The [Zenodo deposit](https://doi.org/10.5281/zenodo.24862416) records
release v1.0.0, whose tag points to a later commit.

The development states a
[[analysis/umaru_2026_certified_lower_bound_erdos_problem_1038/sublevel_measure_lower_bound|pointwise lower bound]]
from a reflection argument and two successive certificate estimates.
Taking the infimum gives
[[analysis/umaru_2026_certified_lower_bound_erdos_problem_1038/inf_lower_bound|the same lower bound for the infimum]].
The author credits Gemini 4 Neon with assistance in design and
formalization and reports a check with Gemini 4 Carbon.

**License.** The source's `LICENSE` and the Zenodo record read on
2026-12-20 specify Apache 2.0. No file of this source is held.

**Read status.** Claims checked for these two theorems in
`Erdos1038LowerBound.lean` and `Challenge.lean`. The proof steps in the
top-level module were read. The imported proofs and numerical certificates
were not verified and no build was made here.

**Bears on.** [[../wiki/problems/analysis/E1038/_index|Problem 1038]],
the infimum only.
