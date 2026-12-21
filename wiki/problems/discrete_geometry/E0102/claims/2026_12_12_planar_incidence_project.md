---
name: problems/discrete_geometry/E0102/claims/2026_12_12_planar_incidence_project
title: The Planar incidence project's divergence theorem
desc: |
  The Planar incidence project claims that a fixed upper bound on the
  number of points on a line forces a subquadratic count of lines through
  four or more points, giving $h_c(n)\to\infty$ for every $c>0$.
authors:
- Planar incidence project
status: claimed
claim: proved
scope: full
published: 2026-12-12
submitted: null
links:
- url: https://github.com/lefttosolve2/open-math-agents/pull/275919
  kind: formalization
  date: 2026-12-12
- url: https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/1b01ca07fdb61abe11e07cf935e28b5179f5e9cf/papers/erdos101-102-588-four-point-lines.pdf
  kind: preprint
  date: 2026-12-13
- url: https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/124784027553f41569eba2469c57f79dae1ee258/Proofs/Erdos102.lean
  kind: formalization
  date: 2026-12-14
created: 2026-12-20T02:34:48Z
updated: 2026-12-20T02:34:48Z
---

***

**Claim.** Fix $c>0$ and an integer $K\ge4$. The Planar incidence project
claims that for all sufficiently large $n$, any $n$ points of the real
projective plane with at most $K$ on each line determine fewer than
$cn^2$ lines containing at least four points. Thus in the affine plane
the hypotheses of [[problems/discrete_geometry/E0102/_index|Problem 102]]
eventually force more than $K$ points on a line. The draft asserts this
for every $K$, without a quantitative rate.

**Depends on.** The argument after
[[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/theorem_1_1|Theorem 1.1]]
on p. 1 takes the contrapositive. ThVerg's
[[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_102|Lean theorem]]
has the formal-conjectures type `Erdos102.erdos_102`. It uses finite
configurations in place of the manuscript's stationary laws.

**Dating.** ThVerg opened the proof submission at 20:43:18 UTC on
12 December 2026. The research draft carries that date and the byline
Planar incidence project. Its repository credits OpenAI Codex and
Anthropic's Claude. The shortened proof was merged on 14 December.

**Standing.** Claimed. On 14 December 2026 ThVerg reported compilation
and a Lean4Lean replay of 72,176 declarations with only `propext`,
`Classical.choice` and `Quot.sound`. The statement and final reduction
were read here, without proof verification or replay.
