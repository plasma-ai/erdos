---
name: discrete_geometry/soyo174_aku_2026_unit_circles_through_at_least_three_points/solution
title: Erdos104.solution on the number of unit circles
desc: |
  The final theorem of the Is It Solved submission by soyo174-aku states
  that the maximum count of unit circles through at least three points
  divided by $n^2$ tends to zero.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.** soyo174-aku,
[`Erdos104-Lake.zip`](https://files.isitsolved.com/files/26b4b444a9d756d337c5263dd77e0db7179dc2623e2bfcb317b367c794ddf2c5/Erdos104-Lake.zip),
`Proof104.lean`, `Solution104.lean` and `OriginalSolution104.lean`,
[[discrete_geometry/soyo174_aku_2026_unit_circles_through_at_least_three_points/_index|13 December 2026 submission]].

**Statement.** Let $U(n)$ be the maximum, over sets of $n$ points in the
Euclidean plane, of the number of circles of radius $1$ containing at
least three points of the set. The submission claims $U(n)=o(n^2)$.
It uses `maxUnitCircleCount` in the
[pinned statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/104.lean)
of [[../wiki/problems/discrete_geometry/E0104/_index|Problem 104]].

**Proof pointer.** `Erdos104.solution` invokes `OMA.solution`, which in
turn invokes `Erdos104.candidate104`. The last of these argues by
contradiction, applying `M2.sequential` to the failure of the bound
and then `Erdos104C4.Bridge.Dial.Final.no_supply`.

**Read status.** Claims checked. The README, pinned definitions, three
theorems and [receipt](https://isitsolved.com/lean/receipts/e7d95638fb12)
were read on 2026-12-20. No imported proof was verified or replayed.
