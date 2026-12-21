---
name: discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean
title: ThVerg's Lean developments for planar distances, lines, and circles
desc: |
  A Lean 4 collection claiming results on distinct distances, lines through
  four or more points, and unit circles through at least three points.
license: Apache-2.0
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

# ThVerg's Lean developments for planar distances, lines, and circles

[[discrete_geometry/_index|..]]

[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_101|erdos_101]]: ThVerg's Lean submission claims the uniform subquadratic bound on
four-point lines as the case of maximum collinearity four.

[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_102|erdos_102]]: ThVerg's Lean submission claims that a fixed positive density of lines
with at least four points forces the maximum collinearity to diverge.

[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_104|erdos_104]]: The Erdős 104 research project claims that $n$ planar points determine
only $o(n^2)$ unit circles through at least three of the points.

[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_588|erdos_588]]: ThVerg's Lean submission claims the little-o bound for each fixed
$k\ge4$ with no $k+1$ collinear points.

[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_98|erdos_98]]: ThVerg claims that the minimum number of distinct distances among n
planar points with no three collinear and no four concyclic grows
faster than n.

[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/theorem_1_1|theorem_1_1]]: The Planar incidence project claims that for every fixed upper bound on
collinearity the number of lines through at least four points is $o(n^2)$.

***

ThVerg (GitHub handle), *Lean 4 proofs of Erdős Problems #98, #101, #102,
#104 and #588, and of a variant of #655*,
[revision of 15 December 2026](https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/tree/00f18792b3c6700af903d51ef5d4102b4d655fd7).
The repository pins Formal Conjectures at `9097e2f`. The README credits
OpenAI Codex and Anthropic's Claude under the repository owner's direction.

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

**License.** Apache-2.0 in the repository's `LICENSE` and README, read on
20 December 2026. No file of this source is held.

**Read status.** Theorem 1.1 and the outline were read in the write-up.
The final declarations for #98 and #588 and the submission record for #101
were read alongside the README, which supplies the scope of the unit-circle
result and the general-position distance variant. The result pages record
the versions and read depth for each statement. No proof was verified here.

**Bears on.** [[../wiki/problems/distance_problems/E0098/_index|#98]],
[[../wiki/problems/discrete_geometry/E0101/_index|#101]],
[[../wiki/problems/discrete_geometry/E0104/_index|#104]] and
[[../wiki/problems/discrete_geometry/E0588/_index|#588]]. The collection
also treats the general-position variant of #655.
