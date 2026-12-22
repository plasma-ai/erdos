---
name: distance_problems/xu_2026_higher_dimensional_erdos_distinct_distances_bound_lean_4
title: The higher-dimensional Erdős distinct-distances bound, in Lean 4
desc: |
  Yao Xu formalizes OpenAI's lower bound for distinct distances and
  Erdős's matching grid bound. In each fixed dimension $d\ge3$ the
  minimum count for $n$ points has order $n^{2/d}$.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T04:33:25Z
---

# The higher-dimensional Erdős distinct-distances bound, in Lean 4

[[distance_problems/_index|..]]

[[distance_problems/xu_2026_higher_dimensional_erdos_distinct_distances_bound_lean_4/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 1083.

[[distance_problems/xu_2026_higher_dimensional_erdos_distinct_distances_bound_lean_4/jsp_000900|jsp_000900]]: For each $d\ge3$ and $n\ge2$, Xu proves in Lean that every
$n$-point set determines at least $c_d n^{2/d}$ distinct distances
and some such set determines at most $C_d n^{2/d}$.

***

Yao Xu, *The higher-dimensional Erdős distinct-distances bound, in Lean 4*,
[version 1.0.0](https://github.com/cadamcat/distinct-distances-lean4/tree/v1.0.0),
submitted to the
[Justin Sun Prize](https://github.com/TheJustinSunPrize/awards/pull/4994)
on 10 October 2026. The release's `AUTHORS.md` credits OpenAI with the
mathematical result. Xu planned and reviewed the formalization. AI
coding agents wrote the Lean code.

**Digest.** The
[[distance_problems/xu_2026_higher_dimensional_erdos_distinct_distances_bound_lean_4/jsp_000900|two-sided bound]]
combines the lower bound of
[[distance_problems/openai_2026_higher_dimensional_erdos_distinct_distances_conjecture/theorem_1_1|OpenAI's Theorem 1.1]]
with the upper bound from integer grids. The proof uses induction on
dimension, incidence estimates and isolation polynomials from
[OpenAI's Lean library](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean).

**Held source.** The
[archive](evidence/assets/erdos_1083_formalization.tar.gz) holds all
774 files of
[cadamcat/distinct-distances-lean4](https://github.com/cadamcat/distinct-distances-lean4/tree/0e56d4c94cd6af4292479c961eb3dff10421ef56)
at `0e56d4c94cd6af4292479c961eb3dff10421ef56`, version 1.0.0.
The release's `LICENSE` and `formalization.yaml` give Apache-2.0
(read 22 December 2026). The archive retains `NOTICE`, `AUTHORS.md`
and `THIRD_PARTY.md`. They credit the Formal Conjectures Authors for
the definitions of `distanceSet` and `distinctDistances`. The
[[distance_problems/xu_2026_higher_dimensional_erdos_distinct_distances_bound_lean_4/evidence/_index|reproduction instructions]]
describe the separate dependency fetch and offline check.

**Read status.** Proof verified for `DistinctDistances.jsp_000900`
in version 1.0.0. The
[[distance_problems/xu_2026_higher_dimensional_erdos_distinct_distances_bound_lean_4/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 covers both inequalities. The
[[distance_problems/xu_2026_higher_dimensional_erdos_distinct_distances_bound_lean_4/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day covers their meaning and consequences. The written proof
in OpenAI's preprint was outside the check.

**Bears on.** The theorem settles
[[../wiki/problems/distance_problems/E1083/_index|Problem 1083]]
for the minimum distance count over $n$-point sets.
