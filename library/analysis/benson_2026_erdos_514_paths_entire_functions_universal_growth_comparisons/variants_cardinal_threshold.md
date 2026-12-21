---
name: analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/variants_cardinal_threshold
title: Erdos514.erdos_514.variants.cardinal_threshold
desc: |
  Claims that the minimum size of a fixed family of divergent comparisons
  that works for every transcendental entire function equals the dominating
  number.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Statement.** In
[[analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/_index|Benson's development]],
`Erdos514.erdos_514.variants.cardinal_threshold` concerns a family
$(\Phi_i)_{i\in I}$ of real functions on $\mathbb R$, each tending to
$+\infty$ at $+\infty$. Require that for every transcendental entire
$f$ there exist $i\in I$ and a continuous path $\gamma:\mathbb R\to\mathbb C$
with $|\gamma(t)|\to\infty$ such that

$$
\frac{|f(\gamma(t))|}{\Phi_i(M_f(|\gamma(t)|))}\to\infty
\quad(t\to+\infty),\qquad M_f(r)=\max_{|z|=r}|f(z)|.
$$

Benson claims the least possible $|I|$ is $\mathfrak d$, the least size
of a family in $\mathbb N^{\mathbb N}$ such that each sequence is
eventually bounded above by a member. Allowing the choice of $i$ after
$f$ extends the third question of
[[../wiki/problems/analysis/E0514/_index|Problem 514]].

**Proof pointer.** `UpstreamSolution.lean` cites
`CardinalPublication.exact_cardinal_threshold`. Benson separately registered
this equality as
[PALOMAR-2026-12-08-000076 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-08-000076&version=1)
on 8 December 2026. That entry reports Apache-2.0 for its
[package](https://github.com/Svyable/erdos-514-palomar/tree/51c8250132b3d67bb4e1aa43eb2840309ff56476).

**Read status.** Claims checked on 2026-12-20 against
`UpstreamChallenge.lean`, `UpstreamSolution.lean` and the second package's
`CardinalRegistryChallenge.lean`. The underlying proof was not checked
or replayed.
