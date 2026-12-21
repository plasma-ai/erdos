---
name: discrete_geometry/heugh_2026_quantitative_bound_three_rich_unit_circles
title: A quantitative bound for three-rich unit circles
desc: |
  Aydin Heugh claims a Lean proof giving a rate of decay for the ratio of
  the maximum count of three-rich unit circles to $n^2$.
license: CC-BY-4.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# A quantitative bound for three-rich unit circles

[[discrete_geometry/_index|..]]

[[discrete_geometry/heugh_2026_quantitative_bound_three_rich_unit_circles/erdos104_extended|erdos104_extended]]: Heugh claims an eventual upper bound of
$n^2\exp(-c\log\log n/\log\log\log n)$ for an absolute $c>0$.

***

Aydin Heugh, *A quantitative bound for three-rich unit circles*,
[Is It Solved receipt](https://isitsolved.com/lean/receipts/9973b85029fb),
19 December 2026,
[`Erdos104-Named.zip`](https://files.isitsolved.com/files/4b8486524ae8bc8520adbc0f00c407362fb6049bab429727befd9f1926dbe7e0/Erdos104-Named.zip).
The name is from `AUTHORS.txt`. The README reports AI assistance and
credits
[[discrete_geometry/soyo174_aku_2026_unit_circles_through_at_least_three_points/_index|soyo174-aku's earlier submission]]
for the underlying Lean modules.

The
[[discrete_geometry/heugh_2026_quantitative_bound_three_rich_unit_circles/erdos104_extended|quantitative estimate]]
implies the little-o bound in
[[../wiki/problems/discrete_geometry/E0104/_index|Problem 104]]. It gives no
fixed
power saving.

**Terms.** The
[Is It Solved license](https://github.com/isitsolved/lean-receipts/blob/main/LICENSE.md),
read on 2026-12-20, gives CC BY 4.0 for receipts and mirrored projects
without their own license. The
[project](https://github.com/isitsolved/lean-receipts/tree/main/receipts/9973b85029fb-erdos104-named-verifiedrate104)
has no separate license file in the archive. The README credits the
upstream material under CC BY 4.0. No file of this source is held.

**Read status.** Claims checked on 2026-12-20 against the statement,
final Lean steps and receipt. The proof has not been verified here.
