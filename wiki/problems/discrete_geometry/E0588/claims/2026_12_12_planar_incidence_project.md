---
name: problems/discrete_geometry/E0588/claims/2026_12_12_planar_incidence_project
title: The Planar incidence project's bound for lines with four or more points
desc: |
  For each fixed cap $K\ge4$ on collinearity, the Planar incidence project
  claims that $o(n^2)$ lines contain at least four points. Its separate
  Lean result targets exactly $k$ points with cap $k$.
authors:
- Planar incidence project
status: claimed
claim: proved
scope: full
published: 2026-12-12
submitted: null
links:
- url: https://github.com/lefttosolve2/open-math-agents/pull/275920
  kind: formalization
  date: 2026-12-12
- url: https://github.com/ThVerg/open-math-agents/blob/44de71b5eb1ea99501b996db5388d63f6fe7fbb2/proofs/Erdos588.erdos_588.lean
  kind: formalization
  date: 2026-12-12
- url: https://github.com/lefttosolve2/open-math-agents/blob/65cad57244dc445d946da6b52965ec76a33a70fd/proofs/Erdos588.erdos_588.lean
  kind: formalization
  date: 2026-12-13
- url: https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/1b01ca07fdb61abe11e07cf935e28b5179f5e9cf/Proofs/Erdos588.lean
  kind: formalization
  date: 2026-12-13
- url: https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/1b01ca07fdb61abe11e07cf935e28b5179f5e9cf/papers/erdos101-102-588-four-point-lines.pdf
  kind: preprint
  date: 2026-12-13
- url: https://github.com/lefttosolve2/open-math-agents/issues/290262
  kind: discussion
  date: 2026-12-14
created: 2026-12-20T02:34:48Z
updated: 2026-12-20T02:34:48Z
---

***

**Claim.** For fixed $K\ge4$, any $n$ points in the real projective plane
with at most $K$ on each line determine only $o_K(n^2)$ lines containing
at least four points. The Planar incidence project states this in
*Four points on a line*. In the affine plane, set $K=k$ and retain just
the lines through $k$ points to get the claimed affirmative answer to
[[problems/discrete_geometry/E0588/_index|Problem 588]] for every fixed $k\ge4$.

**Depends on.** The draft's
[[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/theorem_1_1|Theorem 1.1]]
adapts arguments from the unit-circle manuscript. The separate
[[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_588|Lean theorem]]
has the type of `Erdos588.erdos_588`. It works with finite configurations,
leaving the draft's limiting arguments outside the formal claim.

**Dating.** ThVerg posted the full Lean statement and proof on 12 December
2026 in submission 275920. The companion repository appeared on 13 December
according to
[the review](https://github.com/lefttosolve2/open-math-agents/issues/290262).
The draft is dated 12 December. Its byline gives the project name. The
README credits OpenAI Codex and Anthropic's Claude under the direction of
the repository owner.

**Standing.** Claimed. ThVerg reports on 13 December that Lean4Lean
replayed 72,028 declarations using only `propext`, `Classical.choice` and
`Quot.sound`. On 14 December Cameron-Lyons reported a statement comparison
and a static scan. Neither proof has been verified here.
