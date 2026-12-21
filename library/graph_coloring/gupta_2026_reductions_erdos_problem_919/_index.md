---
name: graph_coloring/gupta_2026_reductions_erdos_problem_919
title: "Gupta: Reductions for Erdős Problem 919"
desc: |
  Gupta claims two reductions from order type to cardinality, a transfer
  between the two questions and a positive answer to the second under the
  continuum hypothesis.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# Gupta: Reductions for Erdős Problem 919

[[graph_coloring/_index|..]]

[[graph_coloring/gupta_2026_reductions_erdos_problem_919/aleph_1_iff|aleph_1_iff]]: Gupta claims a reduction of the $\aleph_1$ question to uncountable
chromatic number on $\aleph_2$ vertices.

[[graph_coloring/gupta_2026_reductions_erdos_problem_919/aleph_1_of_ch|aleph_1_of_ch]]: Gupta claims that the continuum hypothesis suffices for a graph of
chromatic number $\aleph_1$ on $\omega_2^2$ with all smaller types
countably colorable.

[[graph_coloring/gupta_2026_reductions_erdos_problem_919/aleph_2_imp_aleph_1|aleph_2_imp_aleph_1]]: Gupta claims that a positive answer for $\aleph_2$ implies a positive
answer for $\aleph_1$.

[[graph_coloring/gupta_2026_reductions_erdos_problem_919/iff_erdos_918_i|iff_erdos_918_i]]: Gupta claims that for chromatic number $\aleph_2$ the smaller-order-type
condition and the smaller-cardinality condition give equivalent existence
statements.

***

Manan Gupta, *Reductions for Erdős Problem 919*, Lean 4,
[mnn31/erdos-919-palomar](https://github.com/mnn31/erdos-919-palomar),
`Solution.lean` at the revision identified by
[Palomar version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-11-01-000003&version=1),
1 November 2026. The repository's `LICENSE` and `formalization.yaml` give
Apache 2.0, read 20 December 2026. No file of this source is held.

For [[../wiki/problems/graph_coloring/E0919/_index|Problem 919]], Gupta
replaces each vertex of a graph on $\omega_2$ by a row of type $\omega_2$.
The two proposed equivalences concern chromatic numbers
[[graph_coloring/gupta_2026_reductions_erdos_problem_919/iff_erdos_918_i|$\aleph_2$]]
and
[[graph_coloring/gupta_2026_reductions_erdos_problem_919/aleph_1_iff|$\aleph_1$]].
He also claims that
[[graph_coloring/gupta_2026_reductions_erdos_problem_919/aleph_2_imp_aleph_1|the first existence statement implies the second]]
and that
[[graph_coloring/gupta_2026_reductions_erdos_problem_919/aleph_1_of_ch|the continuum hypothesis suffices for the second]].
The model-theoretic consequences are outside the Lean statements.

**Read status.** Claims checked. The four final theorems, relevant
definitions and parts of the construction were read on 20 December 2026.
The development was not rebuilt or replayed.
