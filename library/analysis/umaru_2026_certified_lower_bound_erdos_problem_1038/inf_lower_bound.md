---
name: analysis/umaru_2026_certified_lower_bound_erdos_problem_1038/inf_lower_bound
title: "inf_lower_bound: the lower bound for the infimum"
desc: |
  States that the infimum of the sublevel lengths is at least 1.832.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

## Statement

Over nonconstant monic real polynomials $f$ with all roots real and in
$[-1,1]$, the
[[analysis/umaru_2026_certified_lower_bound_erdos_problem_1038/_index|development by Umaru]]
states the inequality

$$
\inf_f\left|\{x\in\mathbb R:|f(x)|<1\}\right|\ge229/125=1.832.
$$

**Source.** `Erdos1038.inf_lower_bound` in `Erdos1038LowerBound.lean`,
lines 82–87, Palomar v1.

**Read status.** Claims checked against the Lean source. The implication
from the pointwise statement was read. No build or replay was made here.

## Proof pointer

The proof takes the infimum in the extended nonnegative reals by
`le_iInf` applied to the
[[analysis/umaru_2026_certified_lower_bound_erdos_problem_1038/sublevel_measure_lower_bound|pointwise estimate]].

**Bears on.** [[../wiki/problems/analysis/E1038/_index|Problem 1038]].
The bound does not identify the infimum.
