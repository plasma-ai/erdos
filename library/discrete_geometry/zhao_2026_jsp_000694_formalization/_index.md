---
name: discrete_geometry/zhao_2026_jsp_000694_formalization
desc: |
  Qin Zhao formalizes the proof of convergence for the normalized
  logarithm of the minimum convex subset count, bounds the positive
  limit and deduces the leading asymptotic for the logarithm.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T03:53:47Z
---

# discrete_geometry/zhao_2026_jsp_000694_formalization

[[discrete_geometry/_index|..]]

[[discrete_geometry/zhao_2026_jsp_000694_formalization/c_star_pos_and_bounds|c_star_pos_and_bounds]]: Zhao proves that the leading constant for natural logarithms is between
$1/(8\ln 2)$ and $1/\ln 2$.

[[discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_i|erdos_838_parts_i]]: Zhao deduces the asymptotic $\ln f(n)\sim c(\ln n)^2$ from the
existence and positivity of the limit $c$.

[[discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_ii|erdos_838_parts_ii]]: Zhao proves that the logarithm of the minimum number of convex
subsets, divided by the square of the logarithm of the number of
points, has a real limit.

[[discrete_geometry/zhao_2026_jsp_000694_formalization/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 838.

***

**Source.** Qin Zhao (Drag0ndddd1118),
[*JSP-000694: Lean 4 Formalization of Erdős Problem #838*](https://github.com/Drag0ndddd1118/jsp-000694-formalization/tree/1c3a5374356c07bbdb8499d75fa7e12dd324e2fb),
14 December 2026, Lean 4.34.1.

**Digest.** The README credits
[[discrete_geometry/howe_et_al_2026_minimum_number_convex_subsets_planar_point_set/theorem_1|Howe, Huffman, Kohlmeyer and Kruer]]
for the mathematical argument. Zhao proves
[[discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_ii|convergence]],
gives
[[discrete_geometry/zhao_2026_jsp_000694_formalization/c_star_pos_and_bounds|bounds on the limit]]
and deduces the
[[discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_i|leading asymptotic]]
using natural logarithms. These results leave the exact constant
undetermined. They do not give the one-sided error bound in Theorem 1
of the manuscript.

**Author's checks.** The README reports only `propext`,
`Classical.choice` and `Quot.sound` for the exported declarations.
The author's
[GitHub Actions check](https://github.com/Drag0ndddd1118/jsp-000694-formalization/actions/runs/49285846091)
reports success on 14 December 2026. The workflow builds the development
and invokes Lean on `Proof.lean`.

**Held source.** The
[archive](evidence/assets/erdos_838_formalization.tar.gz) contains the
complete tree of `Drag0ndddd1118/jsp-000694-formalization` at
`1c3a5374356c07bbdb8499d75fa7e12dd324e2fb`. The
[replay script](evidence/util/replay.sh) fetches the dependencies and
checks the three proofs offline against Plasma AI's
[comparison statements](evidence/assets/comparator/Challenge.lean).

**License.** The archive's `LICENSE` and `NOTICE`, read on 2026-12-22,
give Apache 2.0 for the formalization. The notice credits the Formal
Conjectures Authors for the statement definitions. The manuscript is
a separate work.

**Read status.** Proof verified for the three theorems above. The
[[discrete_geometry/zhao_2026_jsp_000694_formalization/evidence/verify/replay_receipt|kernel replay]]
and
[[discrete_geometry/zhao_2026_jsp_000694_formalization/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 cover those targets in `JSP694/Main.lean`. The
review compares part (i) with the claim and manuscript extracts.

**Bears on.**

- [[../wiki/problems/discrete_geometry/E0838/_index|#838]]
  asks for an estimate of the minimum and whether the limit exists.
