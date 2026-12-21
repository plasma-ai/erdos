---
name: problems/discrete_geometry/E0102/claims/2026_12_13_thrubwell
title: Divergence from Thrubwell's bound on collinear four-tuples
desc: |
  Thrubwell claims a subquadratic bound on collinear four-tuples under
  any fixed cap on collinearity. This would force $h_c(n)\to\infty$.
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

**Claim.** Nempnett Thrubwell claims that for fixed $b_0\ge3$ among $n$
points in the real projective plane with at most $b_0$ on any line, the
number of collinear four-tuples is $o_{b_0}(n^2)$. To apply this to
[[problems/discrete_geometry/E0102/_index|Problem 102]], view the affine
plane in the projective plane and choose four points on each line through
at least four of them. Different lines yield different four-tuples, so
$cn^2$ such lines eventually contradict every fixed cap $b_0$. This
deduction gives divergence without specifying a rate.

**Depends on.** In
[[../library/discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/corollary_1_1|Corollary 1.1]],
p. 3, Thrubwell applies the
[[../library/discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/main_theorem|cubic-curve theorem]]
twice. Two irreducible cubics would have so many common points that
Bézout's theorem makes them coincide. One would then meet a line in four
distinct points.

**Dating.** Hexagon gives 13 December 2026 for the initial deposit, v1.
The provenance statement credits ChatGPT 6.3 Astra and input from Epoch
AI's work on Problem 101.

**Standing.** Claimed. The corollary and its proof from the main theorem
were read. The proof of the main theorem was not verified here.
