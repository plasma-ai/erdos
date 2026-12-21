---
name: discrete_geometry/soyo174_aku_2026_unit_circles_through_at_least_three_points
title: Unit circles through at least three points
desc: |
  The account soyo174-aku claims a Lean proof of the uniform subquadratic
  bound for unit circles through at least three points.
license: CC-BY-4.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# Unit circles through at least three points

[[discrete_geometry/_index|..]]

[[discrete_geometry/soyo174_aku_2026_unit_circles_through_at_least_three_points/solution|solution]]: The final theorem of the Is It Solved submission by soyo174-aku states
that the maximum count of unit circles through at least three points
divided by $n^2$ tends to zero.

***

soyo174-aku, *Erdős problem #104 — Unit circles through at least three
points*, [claim IIS-C-4560](https://isitsolved.com/claims/4560),
[Is It Solved receipt](https://isitsolved.com/lean/receipts/e7d95638fb12),
13 December 2026. The
[Lean archive](https://files.isitsolved.com/files/26b4b444a9d756d337c5263dd77e0db7179dc2623e2bfcb317b367c794ddf2c5/Erdos104-Lake.zip)
uses Lean 4.33.1. Its README credits Codex with repairs and checks.

The three declarations leading to
[[discrete_geometry/soyo174_aku_2026_unit_circles_through_at_least_three_points/solution|the final theorem]]
all target the bound asked for in
[[../wiki/problems/discrete_geometry/E0104/_index|Problem 104]]. Aydin Heugh's
[[discrete_geometry/heugh_2026_quantitative_bound_three_rich_unit_circles/_index|quantitative extension]]
uses lemmas from the same development.

**Terms.** The
[Is It Solved license](https://github.com/isitsolved/lean-receipts/blob/main/LICENSE.md),
read on 2026-12-20, gives CC BY 4.0 for receipts and mirrored projects
without their own license. The
[project](https://github.com/isitsolved/lean-receipts/tree/main/receipts/e7d95638fb12-erdos104-lake-solution)
has no separate license file in the archive. No file of this source is
held.

**Read status.** Claims checked against the receipt and the three
declarations on 2026-12-20. The proof was not verified here.
