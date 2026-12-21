---
name: discrete_geometry/arifuddin_2026_prescribed_triangle_areas_measurable_planar_sets/literal352
title: literal352 with completed measure and unsigned area
desc: |
  A Lean transfer of humanfia's bound claims a finite threshold in
  product coordinates with completed Lebesgue measure.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.** Foundation-0/math0,
[`formal/Literal352.lean`](https://github.com/Foundation-0/math0/blob/c295f0709d548759da0c126b305aa6fc53522d61/studies/erdos-open-progress/erdos_352/formal/Literal352.lean),
`literal352`, in the
[[discrete_geometry/arifuddin_2026_prescribed_triangle_areas_measurable_planar_sets/_index|reconstruction of humanfia's argument]].

**Statement.** There exists a real $c>0$ such that every Lebesgue
measurable $A\subseteq\mathbb R\times\mathbb R$ with $|A|\ge c$ contains
three points $x,y,z$ with $|\det(y-x,z-x)|/2=1$. This is
[[../wiki/problems/discrete_geometry/E0352/_index|Problem 352]] with
`NullMeasurableSet` for the completed measure.

**Proof pointer.** The file applies humanfia's
[avoidance theorem](https://github.com/humanfia/math/blob/c037b16badc8e16c837b85910d387ff23b7449fc/erdos/erdos_352-lean4.35.0-rc3/Erdos352/Geometry/Euclidean/Triangle/PrescribedArea.lean)
at area $1$ after a measure-preserving change of coordinates. With $C$
the constant from that theorem, $c=C+1$ would suffice. The proof does
not specify $C$ or give the paper's explicit threshold.

**Read status.** Claims checked on 2026-12-20. The transfer file was read
in full. The imported argument was not independently verified here.
