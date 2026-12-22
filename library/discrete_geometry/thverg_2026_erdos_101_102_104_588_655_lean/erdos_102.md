---
name: discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_102
title: OMA.solution for the divergence of maximal collinearity
desc: |
  ThVerg proves in Lean that a fixed positive density of lines with
  at least four points forces the maximum collinearity to diverge in
  the real affine plane.
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T04:15:29Z
---

***

**Source.** ThVerg,
[submission of 12 December 2026](https://github.com/lefttosolve2/open-math-agents/pull/275919).
The
[shortened proof of 14 December](https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/124784027553f41569eba2469c57f79dae1ee258/Proofs/Erdos102.lean#L5657-L5661)
is in
[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/_index|ThVerg's collection]],
under Apache 2.0 according to the LICENSE and README read on 20 December
2026. The companion manuscript credits the Planar incidence project.
The [held archive](evidence/assets/thverg_formalization.tar.gz)
contains the
[15 December proof](https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/00f18792b3c6700af903d51ef5d4102b4d655fd7/Proofs/Erdos102.lean#L5657-L5661).
Its proof and check files match those of 14 December byte for byte.

**Statement.** `OMA.solution` takes the type of
[`Erdos102.erdos_102`](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/102.lean).
For each real $c>0$ and natural number $M$, the claim is that for all
sufficiently large $n$, every set of $n$ points of the Euclidean plane
with at least $cn^2$ lines each containing more than three of them has
at least $M$ points on one line. This is the divergence in
[[../wiki/problems/discrete_geometry/E0102/_index|Problem 102]]. The
infimum `h c n` of the maximum collinearity over all qualifying sets is
taken in the extended natural numbers, so it is infinite for an empty
family.

**Proof pointer.** In `Proofs/Erdos102.lean`, `Sparse` (line 4328) bounds
the number of lines through four or more points by less than $\delta n^2$
eventually, for every fixed cap $K$ on collinearity and every $\delta>0$.
The last declaration applies `FL.FR.sparse` with $K=M$ and $\delta=c$.
The density hypothesis contradicts the bound if no line has more than $M$
points. The equivalences `le_maxCollinear_iff` and `tendsto_h_iff` turn
that contradiction into the target. The
[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/theorem_1_1|companion theorem]]
states the incidence bound in the projective plane.

**Read status.** Proof verified for the affine divergence theorem.
On 22 December 2026 Plasma AI rebuilt `Proofs.Erdos102` on Lean 4.33.1.
Comparator accepted `OMA.solution` at line 5657 against
[the independent statement](evidence/assets/comparator/102/Challenge.lean)
with Lean and NanoDa. The
[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/verify/replay_receipt_2|kernel replay]]
from an empty environment checked 73,780 proof constants. The type
matched and the comparison of 3,550 statement constants passed. The
only axioms were `propext`, `Classical.choice` and `Quot.sound`.

The
[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/verify/statement_fidelity_2/report|statement review]]
and its
[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/verify/statement_fidelity_2/grade|passing grade]]
distinguish exceeding every fixed finite threshold from eventual
equality to infinity. The projective version is compared mathematically.
Only the affine statement was replayed. The imported definitions,
target and final reduction were read on 20 December 2026.

**Bears on.** This answers the divergence question in
[[../wiki/problems/discrete_geometry/E0102/_index|Problem 102]].
It gives no quantitative rate.
