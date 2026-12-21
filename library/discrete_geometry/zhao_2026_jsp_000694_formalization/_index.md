---
name: discrete_geometry/zhao_2026_jsp_000694_formalization
desc: |
  Qin Zhao's Lean development states the existence of the limit for convex
  subset counts and gives positive lower and finite upper bounds on it.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# discrete_geometry/zhao_2026_jsp_000694_formalization

[[discrete_geometry/_index|..]]

[[discrete_geometry/zhao_2026_jsp_000694_formalization/c_star_pos_and_bounds|c_star_pos_and_bounds]]: Zhao states that the leading constant for natural logarithms is between
$1/(8\ln 2)$ and $1/\ln 2$.

[[discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_ii|erdos_838_parts_ii]]: Zhao's Lean theorem states that the logarithm of the minimum number
of convex subsets, divided by the square of the logarithm of the
number of points, has a real limit.

***

**Source.** Qin Zhao (Drag0ndddd1118),
[*JSP-000694: Lean 4 Formalization of Erdős Problem #838*](https://github.com/Drag0ndddd1118/jsp-000694-formalization/tree/1c3a5374356c07bbdb8499d75fa7e12dd324e2fb),
14 December 2026, Lean 4.34.1.

**Digest.** The README credits
[[discrete_geometry/howe_et_al_2026_minimum_number_convex_subsets_planar_point_set/theorem_1|Howe, Huffman, Kohlmeyer and Kruer]]
for the argument. The development states
[[discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_ii|convergence]]
and
[[discrete_geometry/zhao_2026_jsp_000694_formalization/c_star_pos_and_bounds|bounds on the limit]]
using natural logarithms. The README reports only `propext`,
`Classical.choice` and `Quot.sound` for the exported declarations.
The author's
[GitHub Actions check](https://github.com/Drag0ndddd1118/jsp-000694-formalization/actions/runs/49285846091)
reports success on 14 December 2026. The workflow builds the development
and invokes Lean on `Proof.lean`. The axiom report above is the author's.

**License.** The repository LICENSE and the header of `JSP694/Main.lean`
give Apache 2.0, read on 2026-12-20. No file of this source is held.

**Read status.** Claims checked against `JSP694/Defs.lean` and
`JSP694/Main.lean`. The final deductions were read for their structure.
The development was neither built nor replayed here.

**Bears on.**

- [[../wiki/problems/discrete_geometry/E0838/_index|#838]]
  is the subject of the formalization.
