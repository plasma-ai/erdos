---
name: distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets
title: "Liu: A uniform bound for planar rational-distance sets"
desc: |
  Peilin Liu's Lean development states a uniform bound on the size of a
  planar set with rational distances, no three points collinear and no
  four concyclic, and deduces a negative answer to Problem 213.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# Liu: A uniform bound for planar rational-distance sets

[[distance_problems/_index|..]]

[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/erdos_213|erdos_213]]: Liu's Lean theorem negates the existence for every $n\ge4$ of $n$
planar points with integral pairwise distances, no three on a line
and no four on a circle.

[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/rational_bound|rational_bound]]: Liu states in Lean that a single natural number strictly bounds the
sizes of all finite planar rational-distance sets with no three points
on a line and no four on a circle.

***

Peilin Liu, *A uniform bound for planar rational-distance sets*,
[Lean 4.34.1 development](https://github.com/peilinliu66-dev/jsp-000197-lean/tree/648c2def6664861711fe209fd20dc7be0a4e8ea0),
13 December 2026. The README credits OpenAI Codex with assistance.
The [prize submission](https://github.com/TheJustinSunPrize/awards/pull/5804)
reports Liu's own checks.

**Argument.** The
[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/rational_bound|rational-distance bound]]
uses normalized sextuples and a relative Jacobian estimate from
[OpenAI's unrefereed Lean library](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI).
The
[[distance_problems/liu_2026_uniform_bound_planar_rational_distance_sets/erdos_213|negative answer]]
specializes this to integers. The argument differs from that for
[[number_theory/liu_2026_number_theory_notes/erdos_213|Corollary 2 of Liu's note]]
and does not claim its general square-class estimate.

**License.** The repository's `LICENSE` and the header of
`JSP197/Plane.lean` give Apache-2.0, read 2026-12-20. No file of this
source is held.

**Read status.** Claims checked against `JSP197/Plane.lean`,
`Verify213.lean` and the plane definition in `JSP197/Circles.lean` on
2026-12-20. The README and the step using `bounded` were read for the
argument. No proof was verified or replayed here.

**Bears on.**

- [[../wiki/problems/distance_problems/E0213/_index|Problem 213]] asks
  for such integral configurations for all $n\ge4$.
