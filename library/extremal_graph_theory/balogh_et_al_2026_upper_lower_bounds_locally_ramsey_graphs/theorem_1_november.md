---
name: extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/theorem_1_november
title: Theorem 1 of the November draft on locally Ramsey graphs
desc: |
  The authors claim a lower bound of exponent $7/2$ up to an iterated
  logarithm factor and an upper bound with coefficient $9/2$ in the
  base-two logarithm of the threshold.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/_index|Balogh, Bucić, Luo and Methuku]],
[November version](https://github.com/methuku-git-hub/locally-ramsey-lean/tree/c0e129b37ab3fc891b2fb7b7dda9583b2b2530b9),
Theorem 1
in the README and `LocallyRamsey.lower_bound` and `upper_bound` in
`Solution.lean`,
[Palomar v1](https://palomar-registry.org/entry?id=PALOMAR-2026-11-26-000030&version=1).

**Theorem 1.** Let $L=\log_2 n$ and let $m(n)$ be the least integer $m$
such that some simple graph on $n$ vertices has both a clique and an
independent set of order $\lceil L\rceil$ in each $m$-vertex subset.
For each $\epsilon>0$ and all sufficiently large $n$, the authors claim

$$
\frac{L^{7/2}}{(\log_2 L)^{24}}<m(n)
\le 2^{(9/2+\epsilon)(\log_2 L)^2}.
$$

**Proof pointer.** The two declarations use `main_lower_bound` from
`Lower/MainBound.lean` and `BinaryTree.main_upper_bound` from
`Upper/LocalBound.lean` respectively. The latter construction duplicates
vertices and randomly reverses adjacencies between copies.

**Read status.** Claims checked against the definitions, README and both
declarations on 2026-12-20. The imported proofs were not verified here.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0805/_index|Problem 805]]. The ratio
  of the lower bound to $L^3$ tends to infinity.
