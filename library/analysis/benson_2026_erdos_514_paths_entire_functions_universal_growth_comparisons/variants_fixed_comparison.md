---
name: analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/variants_fixed_comparison
title: Erdos514.erdos_514.variants.fixed_comparison
desc: |
  States that no single divergent function of the maximum modulus can be
  outgrown on some escaping path for every transcendental entire function.
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T15:17:49Z
---

***

**Statement.** In
[[analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/_index|Benson's development]],
`Erdos514.erdos_514.variants.fixed_comparison` asserts that for each
$\Phi:\mathbb R\to\mathbb R$ tending to $+\infty$ at $+\infty$, some
transcendental entire $f$ admits no continuous $\gamma:\mathbb R\to\mathbb C$
with $|\gamma(t)|\to\infty$ and

$$
\frac{|f(\gamma(t))|}{\Phi(M_f(|\gamma(t)|))}\to\infty
\quad(t\to+\infty),\qquad M_f(r)=\max_{|z|=r}|f(z)|.
$$

There is no monotonicity assumption. The comparison precedes $f$, as in
the universal reading of the `growth` part of
[[../wiki/problems/analysis/E0514/_index|Problem 514]].

**Proof pointer.** `UpstreamSolution.lean` invokes
`not_exists_universal_comparison`. Benson credits the revised note of
Oriike, whose
[[analysis/oriike_2026_negative_answer_universal_function_version_erdos/corollary_1|Corollary 1]]
gives this conclusion. Only the eventual values of $\Phi$ matter.

**Read status.** Claims checked against `UpstreamChallenge.lean` and
`UpstreamSolution.lean`. The imported proof was not checked or replayed.
