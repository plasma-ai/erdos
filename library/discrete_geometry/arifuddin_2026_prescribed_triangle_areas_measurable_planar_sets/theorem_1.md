---
name: discrete_geometry/arifuddin_2026_prescribed_triangle_areas_measurable_planar_sets/theorem_1
title: Theorem 1 on prescribed areas
desc: |
  The paper claims an area bound of $2400\cdot2^{600}a$ for a measurable
  planar set with no triangle of area $a>0$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.** *Prescribed triangle areas in measurable planar sets*,
[Theorem 1, p. 1](https://github.com/Foundation-0/math0/blob/c295f0709d548759da0c126b305aa6fc53522d61/studies/erdos-open-progress/erdos_352/PROOF.pdf#page=1),
18 December 2026. See the
[[discrete_geometry/arifuddin_2026_prescribed_triangle_areas_measurable_planar_sets/_index|source card]].

**Statement.** Let $a>0$ and let $A$ be a Lebesgue measurable subset of
the real plane. If no three points of $A$ span a triangle of area $a$,
the paper claims

$$
|A|\le2400\cdot 2^{600}a.
$$

For $a=1$ the bound is strictly less than $2^{614}$, giving that
threshold in [[../wiki/problems/discrete_geometry/E0352/_index|Problem 352]].

**Proof pointer.** For each pair of points a parallel line at the
appropriate distance would complete the triangle. Sections 1–2 use the
emptiness of these lines to reduce the problem to an energy bound on
separated strips. Sections 3–5 estimate the high and low frequencies.
The author credits the argument to
[[../wiki/problems/discrete_geometry/E0352/claims/2026_12_03_humanfia|humanfia]]
and supplies numerical estimates in the paper.

**Read status.** Claims checked. The statement was read against the first
page image on 2026-12-20, with the attribution, the beginning of the
reduction and the README outline. The analytic estimates and numerical
checks were not verified.
