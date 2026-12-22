---
name: discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_104
title: Theorem 1.1 and OMA.solution for unit circles
desc: |
  The Erdős 104 research project proves that $n$ planar points determine
  only $o(n^2)$ unit circles through at least three of the points.
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T04:15:29Z
---

***

**Source.** Erdős 104 research project, *A subquadratic bound for
three-rich unit circles*, draft dated 12 December 2026,
[Theorem 1.1, p. 1](https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/1b01ca07fdb61abe11e07cf935e28b5179f5e9cf/papers/erdos104-unit-circles.pdf#page=1).
ThVerg's
[Lean submission](https://github.com/lefttosolve2/open-math-agents/pull/269990)
on 12 December states the same result. The
[13 December proof](https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/1b01ca07fdb61abe11e07cf935e28b5179f5e9cf/Proofs/Erdos104.lean#L31686)
and the
[shortened proof](https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/00f18792b3c6700af903d51ef5d4102b4d655fd7/Proofs/Erdos104.lean#L6272)
are two versions of `Proofs/Erdos104.lean` in
[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/_index|ThVerg's collection]].
The [held archive](evidence/assets/thverg_formalization.tar.gz)
of 15 December contains the shortened file, unchanged since
[14 December](https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/124784027553f41569eba2469c57f79dae1ee258/Proofs/Erdos104.lean#L6272).
The repository LICENSE gives Apache 2.0 (read 2026-12-20).

**Statement.** Let $M(n)$ be the maximum, over sets of $n$ distinct
points in the real plane, of the number of unit circles containing at
least three of them. The draft claims $M(n)/n^2\to0$, the full assertion
of [[../wiki/problems/discrete_geometry/E0104/_index|Problem 104]]. The last
theorem
`OMA.solution` has the type of
[`Erdos104.erdos_104`](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/104.lean),
which takes the supremum over all such point sets.

**Proof pointer.** In the plane of centers a point gives a unit circle
and a counted center is a crossing of three or more such circles. The
draft assumes a positive quadratic number of crossings. It removes the
ones marked by an antipodal pair and changes scales to obtain a stationary
arrangement of lines (pp. 5–6). Sections 5–7 aim to contradict the
effect of curvature on polynomial motions along the lines.

The Lean proof uses finite windows. In the shortened version,
`OMA.solution` (line 6272) applies `RC.FR.DJ` (line 3562) to
`RC.FR.wins` (line 6269). The 13 December version uses
`RC.FR.ofRankWins` (line 16179) to reduce the target to a statement
on patches. Its last declaration (line 31686) supplies `RC.FR.wins`
(line 31676).

**Read status.** Proof verified only for the shortened Lean theorem.
On 22 December 2026 Plasma AI rebuilt `Proofs.Erdos104` on Lean 4.33.1.
Comparator accepted `OMA.solution` against
[the independent statement](evidence/assets/comparator/104/Challenge.lean)
with Lean and NanoDa. The
[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/verify/replay_receipt_3|kernel replay]]
from an empty environment checked 73,697 proof constants. The type
matched and the comparison of 2,900 statement constants passed. The
only axioms were `propext`, `Classical.choice` and `Quot.sound`.

The
[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/verify/statement_fidelity_3/report|statement review]]
and its
[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/verify/statement_fidelity_3/grade|passing grade]]
cover the count of distinct circles and the maximum over configurations
before taking the limit. The page image of Theorem 1.1, the outline,
parts of the proof on pp. 5–6, the formal statement and the cited
steps in the 13 December version were read on 20 December 2026. The
manuscript and the longer Lean proof remain unverified here.

**Bears on.** This proves
[[../wiki/problems/discrete_geometry/E0104/_index|Problem 104]]
in full. The upper bound $O(n^{3/2})$ remains open.
