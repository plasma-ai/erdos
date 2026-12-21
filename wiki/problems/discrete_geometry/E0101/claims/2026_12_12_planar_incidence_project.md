---
name: problems/discrete_geometry/E0101/claims/2026_12_12_planar_incidence_project
title: The Planar incidence project's four-point line bound
desc: |
  The Planar incidence project claims the four-point line bound as a
  special case of a theorem for every fixed upper bound on collinearity.
  ThVerg also posted a Lean proof for the four-point case.
authors:
- Planar incidence project
status: claimed
claim: proved
scope: full
published: 2026-12-12
submitted: null
links:
- url: https://github.com/lefttosolve2/open-math-agents/pull/275917
  kind: formalization
  date: 2026-12-12
- url: https://github.com/lefttosolve2/open-math-agents/pull/275919
  kind: formalization
  date: 2026-12-12
- url: https://github.com/lefttosolve2/open-math-agents/pull/275920
  kind: formalization
  date: 2026-12-12
- url: https://github.com/lefttosolve2/open-math-agents/blob/67fbf8278952471961511dff2cb51e49bf5a6478/proofs/Erdos101.erdos_101.lean
  kind: formalization
  date: 2026-12-13
- url: https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/1b01ca07fdb61abe11e07cf935e28b5179f5e9cf/papers/erdos101-102-588-four-point-lines.pdf
  kind: preprint
  date: 2026-12-13
- url: https://lefttosolve.com/p/Erdos101.erdos_101
  kind: record
  date: 2026-12-13
- url: https://github.com/lefttosolve2/open-math-agents/issues/290270
  kind: discussion
  date: 2026-12-14
created: 2026-12-20T02:34:48Z
updated: 2026-12-20T02:34:48Z
---

***

**Claim.** The Planar incidence project claims that for each fixed
$K\ge4$, $n$ points in the real projective plane with at most $K$ on
any line determine $o_K(n^2)$ lines containing at least four points.
Restricting to an affine chart and taking $K=4$ gives
[[problems/discrete_geometry/E0101/_index|Problem 101]].

**Depends on.** The draft's
[[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/theorem_1_1|Theorem 1.1]]
gives this specialization on p. 1. ThVerg's
[[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_101|Lean theorem]]
uses finite configurations and the formal-conjectures maximum.

The companion submissions for
[[problems/discrete_geometry/E0102/_index|Problem 102]] and
[[problems/discrete_geometry/E0588/_index|Problem 588]] also imply the
four-point bound.

**Dating.** ThVerg opened submission 275917 on 12 December 2026 at
20:43 UTC. The draft carries the same date and the byline Planar
incidence project. The submission names Codex and `gpt-6.3-astra`.
The 13 December version shortens the proof from 37,684 to 5,778 lines.

**Standing.** Claimed. Left to Solve reports a Lean check on 13 December.
[The comparison of 14 December](https://github.com/lefttosolve2/open-math-agents/issues/290270)
identifies this as the $k=4$ specialization of the proof for Problem 588.
The statements and the final Lean reduction were read here without
verification of the proofs or a replay.
