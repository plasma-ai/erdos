---
name: analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/parts_i
title: Erdos514.erdos_514.parts.i
desc: |
  States that a transcendental entire function outgrows every power of the
  radius on one path to infinity.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Statement.** In
[[analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/_index|Benson's development]],
`Erdos514.erdos_514.parts.i` states that for each entire $f$ transcendental
over $\mathbb C[X]$ there is a continuous $\gamma:\mathbb R\to\mathbb C$
with $|\gamma(t)|\to\infty$ as $t\to+\infty$ such that
$|f(\gamma(t))/\gamma(t)^n|\to\infty$ for all natural $n$. This answers
the `path` question in
[[../wiki/problems/analysis/E0514/_index|Problem 514]].

**Proof pointer.** In `UpstreamSolution.lean` the declaration takes the
path and the simultaneous growth estimates from `adaptive_comparison`.
Benson credits
[[ramsey_theory/he_2026_erdos_lean/erdos_514|HE's development]],
which formulates transcendence as failure to be a polynomial function.

**Read status.** Claims checked against `UpstreamChallenge.lean` and
`UpstreamSolution.lean`. No imported proof was checked or replayed here.
