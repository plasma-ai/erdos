---
name: graph_coloring/gupta_2026_erdos_problem_836_intersecting_hypergraphs
title: "Gupta: Erdős Problem 836 and the bound r ≤ 2t"
desc: |
  Gupta claims an improved upper bound on the uniformity of finite
  intersecting hypergraphs with no proper two-coloring and pairwise
  intersection sizes at most $t\ge2$.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# Gupta: Erdős Problem 836 and the bound r ≤ 2t

[[graph_coloring/_index|..]]

[[graph_coloring/gupta_2026_erdos_problem_836_intersecting_hypergraphs/r_le_two_mul_of_inter_le|r_le_two_mul_of_inter_le]]: For an intersection cap $t\ge2$, Gupta claims that a finite intersecting
$r$-uniform hypergraph without a proper two-coloring has $r\le2t$.

***

Manan Gupta, *Erdős Problem 836: r <= 2t for intersecting non-2-colourable
hypergraphs*, [Lean development](https://github.com/mnn31/erdos-836-palomar)
as registered in
[Palomar version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000029&version=1),
19 December 2026. The project's `formalization.yaml` gives Apache 2.0,
read on 20 December 2026. No file of this source is held.

Gupta uses divisibility in the equality case of Price's count to claim
[[graph_coloring/gupta_2026_erdos_problem_836_intersecting_hypergraphs/r_le_two_mul_of_inter_le|$r\le2t$]].
This addresses the intersection question of
[[../wiki/problems/graph_coloring/E0836/_index|Problem 836]].
The
[first posting](https://github.com/google-deepmind/formal-conjectures/pull/8265)
on 24 November 2026 links the earlier Lean proof.

**Read status.** Claims checked. The initial and registered statements,
proof steps and submission metadata were read on 20 December 2026. No
rebuild or replay was made here.
