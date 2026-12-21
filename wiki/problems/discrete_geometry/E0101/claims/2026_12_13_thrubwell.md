---
name: problems/discrete_geometry/E0101/claims/2026_12_13_thrubwell
title: Thrubwell's proposed cubic-curve argument for four-point lines
desc: |
  Nempnett Thrubwell claims that for each fixed upper bound on the number
  of points on a line, the number of collinear quadruples is subquadratic.
authors:
- Nempnett Thrubwell
status: claimed
claim: proved
scope: full
published: 2026-12-13
submitted: null
links:
- url: https://hexagonmath.org/2612.01655v1
  kind: preprint
  date: 2026-12-13
- url: https://hexagonmath.org/pdf/2612.01655v1
  kind: preprint
  date: 2026-12-13
created: 2026-12-20T02:34:48Z
updated: 2026-12-20T02:34:48Z
---

***

**Claim.** Nempnett Thrubwell claims that $n$ points of the real plane
with no five collinear determine $o(n^2)$ collinear quadruples. Each
four-point line gives exactly one unordered quadruple, which gives the
bound in [[problems/discrete_geometry/E0101/_index|Problem 101]].

**Depends on.** The paper derives
[[../library/discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/corollary_1_1|Corollary 1.1]]
for every fixed $b_0\ge3$ by applying its
[[../library/discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/main_theorem|theorem on selected triples]]
twice. Here one takes $b_0=4$. Section 1.1 credits the idea of a
stationary dual arrangement to the manuscript based on
[[../library/discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_101|Epoch AI's proof]]
but states that no result from it is assumed.

**Dating.** Hexagon dates the first deposit of version 1 to 13 December
2026. The paper itself credits the earlier work of Epoch AI.

**Standing.** Claimed. The Hexagon record credits ChatGPT 6.3 Astra and
reports no part checked and understood by a human. The deduction of the
corollary was read here, without verification of the main theorem.
