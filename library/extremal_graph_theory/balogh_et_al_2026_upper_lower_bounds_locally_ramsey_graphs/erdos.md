---
name: extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/erdos
title: LocallyRamsey.erdos
desc: |
  The December formalization claims that all sufficiently large graphs
  fail the local Ramsey property at the cube of the base-two logarithm.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/_index|Balogh, Bucić, Luo and Methuku]],
[December version](https://github.com/methuku-git-hub/locally-ramsey-lean/tree/8b73c26e8647dc9347a6f5165e4deb59e7c8128d),
`Consequences.lean`, lines 43--48.

**Statement.** For all sufficiently large integers $n$, the authors claim
that every simple graph on $n$ vertices has a set of
$\lceil(\log_2 n)^3\rceil$ vertices containing no clique of size
$\lceil\log_2 n\rceil$ or no independent set of that size.

**Proof pointer.** The
[[extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/theorem_1_december|December lower bound]]
implies `intermediate_estimate`. Applying `Power.every_power_of_lower`
at exponent $3$ rules out a threshold at most the indicated ceiling.

**Read status.** Claims checked against the statement and final steps on
2026-12-20. The declaration was outside the Palomar v2 comparison.
No replay here.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0805/_index|Problem 805]]. This is
  the proposed negative answer to the cubic question.
