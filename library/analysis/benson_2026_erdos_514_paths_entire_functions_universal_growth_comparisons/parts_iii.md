---
name: analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/parts_iii
title: Erdos514.erdos_514.parts.iii
desc: |
  States that one transcendental entire function defeats every positive
  power of its maximum modulus as a comparison along paths to infinity.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Statement.** In
[[analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/_index|Benson's development]],
`Erdos514.erdos_514.parts.iii` asserts that some transcendental entire $f$
admits no $\varepsilon>0$ and no continuous $\gamma:\mathbb R\to\mathbb C$
with $|\gamma(t)|\to\infty$ for which

$$
\frac{|f(\gamma(t))|}{M_f(|\gamma(t)|)^\varepsilon}\to\infty
\quad(t\to+\infty),\qquad M_f(r)=\max_{|z|=r}|f(z)|.
$$

The exponent may be chosen after $f$. This is the power example in
[[../wiki/problems/analysis/E0514/_index|Problem 514]].

**Proof pointer.** `UpstreamSolution.lean` invokes `not_parts_iii`.
The
[[analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/variants_hayman|Hayman property]]
explains the obstruction. On a path with divergent quotient, the modulus
would tend to infinity and hence have finite order there. The path crosses
arbitrarily large circles where the denominator exceeds that bound.

**Read status.** Claims checked against `UpstreamChallenge.lean` and
`UpstreamSolution.lean`. The imported proof was not checked or replayed.
