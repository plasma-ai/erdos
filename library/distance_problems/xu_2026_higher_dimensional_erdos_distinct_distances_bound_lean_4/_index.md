---
name: distance_problems/xu_2026_higher_dimensional_erdos_distinct_distances_bound_lean_4
title: The higher-dimensional Erdős distinct-distances bound, in Lean 4
desc: |
  Yao Xu's Lean development states the constant-factor lower bound of
  OpenAI for distinct distances in every fixed dimension at least three
  and the matching upper bound from a grid.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# The higher-dimensional Erdős distinct-distances bound, in Lean 4

[[distance_problems/_index|..]]

[[distance_problems/xu_2026_higher_dimensional_erdos_distinct_distances_bound_lean_4/jsp_000900|jsp_000900]]: In each dimension $d\ge3$ Xu states the lower bound $c_d n^{2/d}$ on
distinct distances for every $n$-point set and a matching upper bound
$C_d n^{2/d}$ for some such set, for every $n\ge2$.

***

Yao Xu, *The higher-dimensional Erdős distinct-distances bound, in Lean 4*,
[version 1.0.0](https://github.com/cadamcat/distinct-distances-lean4/tree/v1.0.0),
submitted to the
[Justin Sun Prize](https://github.com/TheJustinSunPrize/awards/pull/4994)
on 10 October 2026. The
[15 October revision](https://github.com/cadamcat/distinct-distances-lean4/tree/1a5c79b9834ff8f4563ef94fa8046261aa8fddaf)
credits Xu with directing and reviewing the formalization, with AI coding
assistance, and OpenAI with the mathematical result.

**License.** The repository's `LICENSE` and `formalization.yaml` identify
Apache License 2.0, read on 20 December 2026. No file of this source is
held.

**Result.** The
[[distance_problems/xu_2026_higher_dimensional_erdos_distinct_distances_bound_lean_4/jsp_000900|two-sided bound]]
for [[../wiki/problems/distance_problems/E1083/_index|Problem 1083]]
combines the lower bound of
[[distance_problems/openai_2026_higher_dimensional_erdos_distinct_distances_conjecture/theorem_1_1|OpenAI's Theorem 1.1]]
with the upper bound from integer grids. The proof imports OpenAI's Lean
library, including its construction of isolation polynomials.

**Read status.** Claims checked on 20 December 2026. Read the main theorem
in both versions, the definitions and part of the statement audit in the
15 October revision. The development was not built or replayed here.
