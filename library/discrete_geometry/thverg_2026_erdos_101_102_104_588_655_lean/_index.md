---
name: discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean
title: ThVerg's Lean developments for planar distances, lines, and circles
desc: |
  Lean 4 proofs of superlinear growth for distances in general position,
  divergence of maximum collinearity for sets with many rich lines, and
  a subquadratic bound on unit circles through at least three points.
license: Apache-2.0
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T04:15:29Z
---

# ThVerg's Lean developments for planar distances, lines, and circles

[[discrete_geometry/_index|..]]

[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_101|erdos_101]]: ThVerg's Lean submission claims the uniform subquadratic bound on
four-point lines as the case of maximum collinearity four.

[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_102|erdos_102]]: ThVerg proves in Lean that a fixed positive density of lines with
at least four points forces the maximum collinearity to diverge in
the real affine plane.

[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_104|erdos_104]]: The Erdős 104 research project proves that $n$ planar points determine
only $o(n^2)$ unit circles through at least three of the points.

[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_588|erdos_588]]: ThVerg's Lean submission claims the little-o bound for each fixed
$k\ge4$ with no $k+1$ collinear points.

[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_98|erdos_98]]: ThVerg proves that the minimum number of distinct distances among
$n$ planar points with no three collinear and no four concyclic grows
faster than $n$. Such sets exist for every $n$.

[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/_index|evidence/]]: Lean source and Linux reproduction for Problems 98, 102 and 104.

[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/theorem_1_1|theorem_1_1]]: The Planar incidence project claims that for every fixed upper bound on
collinearity the number of lines through at least four points is $o(n^2)$.

***

ThVerg (GitHub handle), *Lean 4 proofs of Erdős Problems #98, #101, #102,
#104 and #588, and of a variant of #655*,
[revision of 15 December 2026](https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/tree/00f18792b3c6700af903d51ef5d4102b4d655fd7).
The repository pins
[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9097e2f90e66d2f6244209cb1c07f7120d17ec53).
The README credits OpenAI Codex agents and Anthropic's Claude with the
mathematics and Lean code under the repository owner's direction.

The line-counting write-up, *Four points on a line*, is bylined “Planar
incidence project” and dated 2026-12-12. Its Theorem 1.1 claims a
subquadratic bound on the number of lines containing at least four of the
given points in the real projective plane when the number on any line has
a fixed upper bound. Its contrapositive gives the divergence in
[[../wiki/problems/discrete_geometry/E0102/_index|#102]]. The submissions for
[#101](https://github.com/lefttosolve2/open-math-agents/pull/275917)
and [#588](https://github.com/lefttosolve2/open-math-agents/pull/275920)
were posted on 2026-12-12. The README identifies the files at this
revision as the shortened versions merged into open-math-agents.
The separate
[#98 submission](https://github.com/lefttosolve2/open-math-agents/pull/300299)
was posted on 2026-12-15.

**Local artifacts.** The
[source archive](evidence/assets/thverg_formalization.tar.gz)
contains all 22 files of the 15 December revision, including the two
manuscripts. The project root is the archive root. The manuscripts
match those of 13 December. The proofs for Problems 102 and 104 are
the shortened files of 14 December. The proof for Problem 98 first
appears on 15 December.

The [reproduction instructions](evidence/_index.md) identify the
independent statements and comparison settings. The upstream checks
import the proofs. Plasma AI adapted the main statements from the
pinned Formal Conjectures sources and added the existence statement
from ThVerg's proof for Problem 98. Each comparison file imports only
Mathlib. Each proof module declares `OMA.solution`, so the comparisons
run separately.

**License.** Apache-2.0 in the archived `LICENSE` and README, read on
22 December 2026. The adapted statements carry the same
[license](evidence/assets/comparator/LICENSE).

**Read status.** Proof verified for the
[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_98|limit and existence in Problem 98]],
the
[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_102|affine divergence in Problem 102]]
and the
[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_104|unit-circle bound in Problem 104]].
The
[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/verify/_index|verification records]]
give the Linux replays and graded statement reviews of 22 December
2026. These checks cover only those four declarations at the held
revision.

Theorem 1.1 and the outline were read in the line-counting draft,
along with selected passages of the unit-circle draft. Neither
manuscript proof was verified. The result pages for #101 and #588
record the statements and proof steps read. The README gives the
scope of the general-position distance variant of #655.

**Bears on.** [[../wiki/problems/distance_problems/E0098/_index|#98]],
[[../wiki/problems/discrete_geometry/E0101/_index|#101]],
[[../wiki/problems/discrete_geometry/E0102/_index|#102]],
[[../wiki/problems/discrete_geometry/E0104/_index|#104]] and
[[../wiki/problems/discrete_geometry/E0588/_index|#588]]. The collection
also treats the general-position variant of #655.
