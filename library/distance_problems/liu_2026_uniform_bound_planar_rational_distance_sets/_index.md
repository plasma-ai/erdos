---
name: distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets
title: "Liu: A uniform bound for planar rational-distance sets"
desc: |
  Peilin Liu proves a uniform size bound for finite planar sets with
  rational distances, no three points collinear and no four concyclic.
  He deduces a negative answer to Problem 213.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T03:53:47Z
---

# Liu: A uniform bound for planar rational-distance sets

[[distance_problems/_index|..]]

[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/erdos_213|erdos_213]]: Liu's Lean theorem negates the existence for every $n\ge4$ of $n$
planar points with integral pairwise distances, no three on a line
and no four on a circle.

[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/eventually_impossible|eventually_impossible]]: Liu proves that for every sufficiently large $n$ there is no set
of $n$ planar points with integral pairwise distances, no three on
a line and no four on a circle.

[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 213.

[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/rational_bound|rational_bound]]: Liu proves in Lean that a single natural number strictly bounds the
sizes of all finite planar rational-distance sets with no three points
on a line and no four on a circle.

***

Peilin Liu, *A uniform bound for planar rational-distance sets*,
[Lean 4.34.1 development](https://github.com/peilinliu66-dev/jsp-000197-lean/tree/648c2def6664861711fe209fd20dc7be0a4e8ea0),
13 December 2026. Liu credits OpenAI Codex with assistance and adapts
the question and general position predicates from Formal Conjectures.
The [prize submission](https://github.com/TheJustinSunPrize/awards/pull/5804)
reports Liu's own checks.

**Argument.** The
[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/rational_bound|rational-distance bound]]
uses normalized sextuples and OpenAI's relative Jacobian bound.
Specializing to integers rules out
[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/eventually_impossible|all sufficiently large sizes]],
giving a
[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/erdos_213|negative answer]]
without an explicit threshold. The argument differs from that for
[[number_theory/liu_2026_number_theory_notes/erdos_213|Corollary 2 of Liu's note]]
and does not claim its general square-class estimate.

**Held source.** The
[archive](evidence/assets/erdos_213_formalization.tar.gz) contains the
complete tree of `peilinliu66-dev/jsp-000197-lean` at
`648c2def6664861711fe209fd20dc7be0a4e8ea0`, including 871 files from
[OpenAI's Lean library](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI).
The project's `LICENSE`, the header of `JSP197/Plane.lean` and the
[OpenAI license](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/LICENSE)
give Apache-2.0 (read 22 December 2026). The
[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/evidence/_index|reproduction instructions]]
describe the comparison statements and the offline checks.

**Read status.** Proof verified for `Erdos213.rational_bound`,
`Erdos213.eventually_impossible` and `Erdos213.erdos_213` by the
[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/evidence/verify/replay_receipt|kernel replay]]
on Lean `v4.34.1` and the
[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026. The replay includes the dependencies from OpenAI's
library. The statement review covers only these three targets. For
eventual impossibility it uses the claim excerpt.

**Bears on.**

- [[../wiki/problems/distance_problems/E0213/_index|Problem 213]] asks
  for such integral configurations for all $n\ge4$.
