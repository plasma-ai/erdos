---
name: discrete_geometry/soyo174_2026_erdos_problem_101_four_point_lines/solution
title: "OMA.solution in OriginalSolution101.lean"
desc: |
  soyo174 claims that the maximum number of four-point lines, over n
  points in the real plane with no five on one line, is o(n²).
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[discrete_geometry/soyo174_2026_erdos_problem_101_four_point_lines/_index|soyo174]],
`Erdos101-Lake.zip`, `src/OriginalSolution101.lean`, `OMA.solution`,
[receipt of 12 December 2026](https://isitsolved.com/lean/receipts/e0db590dff2d).

**Statement.** Let $L(n)$ be the maximum number of lines containing
exactly four points of a finite $n$-point set in $\mathbb R^2$ with no
five collinear. Then $L(n)/n^2\to0$. The theorem uses
[`Erdos101.numLinesWithFourPointMax`](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/101.lean)
from the version pinned in `lakefile.toml`. It assumes nothing further.

**Proof pointer.** The proof term invokes
`Erdos101Adapter.geometry_frontier` in `src/GeometryFrontier101.lean`
with the curve bound `CapCurveTail101.tail` and the affine bound
`CapTraceMean101.physical CapChordGoal101.goal`. The archive's
`PROOF-GUIDE.md` describes how a positive quadratic density of
four-point lines would lead to a recurrent pattern of incidences in
the dual plane. The two bounds are used to obtain coordinates over one
number field. The last step uses bounded heights to restrict the
coefficients to a finite set, contradicting a bound on the number of
incidences meeting both classes of a partition.

**Read status.** Claims checked. The final theorem, the two premises of
`geometry_frontier`, the definition of the maximum and the guide's
outline were read on 20 December 2026. The arguments in the imported
modules were not verified. No build or replay was made here.

**Bears on.** This is the full conclusion of
[[../wiki/problems/discrete_geometry/E0101/_index|Problem 101]].
