---
name: discrete_geometry/yxchen_leo_2026_unit_area_triangles_sets_area_at_least_74
title: Unit-area triangles in sets of area at least 74
desc: |
  The Left to Solve contributor yxchen-leo claims that every measurable
  planar set of area greater than $220/3$ contains the vertices of a
  unit-area triangle. The formal Erdős statement takes $74$ as threshold.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# Unit-area triangles in sets of area at least 74

[[discrete_geometry/_index|..]]

[[discrete_geometry/yxchen_leo_2026_unit_area_triangles_sets_area_at_least_74/erdos_352|erdos_352]]: The submission claims a unit-area triangle for every measurable
planar set of area at least $74$, including sets of infinite area.

[[discrete_geometry/yxchen_leo_2026_unit_area_triangles_sets_area_at_least_74/mo_218508|mo_218508]]: The second formulation uses area strictly greater than $74$ and
expresses triangle area by the absolute determinant in real coordinates.

***

yxchen-leo, *Unit-area triangles in sets of area at least 74*, Left to
Solve, 16 December 2026. The
[board discussion](https://lefttosolve.com/api/desk/board?problem=mo-218508&since=0)
gives the argument in notes 2752727–2752728 and 2752965–2752966.
Two Lean files formalize it in the
[open-math-agents repository](https://github.com/lefttosolve2/open-math-agents).

The
[Erdős submission](https://github.com/lefttosolve2/open-math-agents/pull/304275)
claims the
[[discrete_geometry/yxchen_leo_2026_unit_area_triangles_sets_area_at_least_74/erdos_352|non-strict threshold]]
in [[../wiki/problems/discrete_geometry/E0352/_index|Problem 352]].
The
[MathOverflow submission](https://github.com/lefttosolve2/open-math-agents/pull/304214)
claims the
[[discrete_geometry/yxchen_leo_2026_unit_area_triangles_sets_area_at_least_74/mo_218508|strict version]].
The proof compares autocorrelations on parallel sections with sections
at the distance needed to form a triangle of area $1$.

**Terms.** The repository
[LICENSE](https://github.com/lefttosolve2/open-math-agents/blob/5fbf933ba8b8655a075eb67a6c22baceb989741f/LICENSE)
gives Apache 2.0 (read 2026-12-20). No file of this source is held.

**Read status.** Claims checked. The board statements, submission records,
target statements and main proof steps in the 20 December revision were
read on 2026-12-20. The analytic lemmas were not verified.
