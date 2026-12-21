---
name: discrete_geometry/arifuddin_2026_prescribed_triangle_areas_measurable_planar_sets
title: Prescribed triangle areas in measurable planar sets
desc: |
  A reconstruction of humanfia's argument claims the explicit threshold
  $2^{614}$ for a unit-area triangle. A separate Lean proof transfers
  humanfia's existence theorem to completed Lebesgue measure.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# Prescribed triangle areas in measurable planar sets

[[discrete_geometry/_index|..]]

[[discrete_geometry/arifuddin_2026_prescribed_triangle_areas_measurable_planar_sets/literal352|literal352]]: A Lean transfer of humanfia's bound claims a finite threshold in
product coordinates with completed Lebesgue measure.

[[discrete_geometry/arifuddin_2026_prescribed_triangle_areas_measurable_planar_sets/theorem_1|theorem_1]]: The paper claims an area bound of $2400\cdot2^{600}a$ for a measurable
planar set with no triangle of area $a>0$.

***

*Prescribed triangle areas in measurable planar sets. An explicit bound
for Erdős problem 352*, 18 December 2026, Foundation-0/math0,
[study of Problem 352](https://github.com/Foundation-0/math0/blob/c295f0709d548759da0c126b305aa6fc53522d61/studies/erdos-open-progress/erdos_352/README.md).
The paper has no byline. The
[submission](https://github.com/Foundation-0/math0/pull/181)
is by ahrazzle and the
[opening revision](https://github.com/Foundation-0/math0/commit/c39907d7ce752152622434be0f06df784a316293)
names Ahraz Arifuddin as commit author.

The paper credits humanfia with the affirmative answer to
[[../wiki/problems/discrete_geometry/E0352/_index|Problem 352]]. It gives
[[discrete_geometry/arifuddin_2026_prescribed_triangle_areas_measurable_planar_sets/theorem_1|an explicit avoidance bound]].
The accompanying
[[discrete_geometry/arifuddin_2026_prescribed_triangle_areas_measurable_planar_sets/literal352|Lean theorem]]
derives existence of an unspecified threshold from humanfia's Lean
development in coordinates with unsigned area.

**Terms.** The
[repository LICENSE](https://github.com/Foundation-0/math0/blob/c295f0709d548759da0c126b305aa6fc53522d61/LICENSE)
gives Apache 2.0 (read 2026-12-20). No file of this source is held.

**Read status.** Claims checked on 2026-12-20 in the paper, its source
and `Literal352.lean`. The README's account of kernel checks was read.
The checks were not reproduced here.
