---
name: extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/theorem_1_december
title: Theorem 1 of the December draft on locally Ramsey graphs
desc: |
  The authors claim bounds on the natural logarithm of the local Ramsey
  threshold differing by a factor of order $\ln\ln\ln n$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/_index|Balogh, Bucić, Luo and Methuku]],
[December version](https://github.com/methuku-git-hub/locally-ramsey-lean/tree/8b73c26e8647dc9347a6f5165e4deb59e7c8128d),
Theorem 1,
`LocallyRamsey.locally_ramsey_bounds` in `Solution.lean`,
[Palomar v2](https://palomar-registry.org/entry?id=PALOMAR-2026-11-26-000030&version=2).

**Theorem 1.** Let $m(n)$ be the least integer $m$ for which there exists
a simple graph on $n$ vertices in which each $m$-vertex set contains a
clique and an independent set of order $\lceil\log_2 n\rceil$. The authors
claim that there are absolute constants $c,C>0$ such that for all
sufficiently large $n$,

$$
c\frac{(\ln\ln n)^2}{\ln\ln\ln n}\le\ln m(n)\le C(\ln\ln n)^2.
$$

**Proof pointer.** `Short.bounds_of_distribution` takes
`Short.distribution_lemma` as input. The README describes sampling
vertices along a binary tree. The distribution estimate controls the
probability of edges between sampled vertices, and counting the branching
patterns of a putative clique gives the obstruction. The upper estimate
uses the binary construction of the
[[extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/theorem_1_november|November theorem]].

**Read status.** Claims checked. Read the definitions, final theorem
and proof outline on 2026-12-20. The estimates and Lean proofs were not
verified here.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0805/_index|Problem 805]]. The lower
  bound divided by $\ln\ln n$ tends to infinity, so the claimed $m(n)$
  exceeds every fixed power of $\ln n$ eventually.
