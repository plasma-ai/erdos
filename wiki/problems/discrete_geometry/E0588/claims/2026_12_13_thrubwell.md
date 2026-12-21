---
name: problems/discrete_geometry/E0588/claims/2026_12_13_thrubwell
title: Thrubwell's bound for collinear four-tuples
desc: |
  Nempnett Thrubwell claims that a fixed cap on collinearity gives only
  $o(n^2)$ collinear four-tuples. This bounds the lines through $k$ points
  when the cap is $k\ge4$.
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

**Claim.** Nempnett Thrubwell claims that among $n$ points of the real
projective plane with at most $b_0$ points on each line, the number of
collinear four-tuples is $o_{b_0}(n^2)$ for fixed $b_0\ge3$. This implies
an affirmative answer to
[[problems/discrete_geometry/E0588/_index|Problem 588]].
Take $b_0=k$ for any fixed $k\ge4$ and view the affine configuration in
the projective plane. Choose one four-tuple on each line through at least
$k$ points. Distinct lines give distinct four-tuples since two points
already determine the line. This specialization is made here. The preprint
names Problem 101 and does not discuss Problem 588 by number.

**Depends on.** In
[[../library/discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/corollary_1_1|Corollary 1.1, p. 3]],
Thrubwell applies the
[[../library/discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/main_theorem|cubic-curve theorem]]
to two families of triples sharing two points on each selected line.
Bézout's theorem would force the two resulting cubics to coincide and
contain four distinct points on one line.

**Dating.** Hexagon dates version 1 of *Collinear triples, cubic curves
and visibility Ramsey* to 13 December 2026. Its provenance statement
names ChatGPT 6.3 Astra and credits input from Epoch AI's work on
Problem 101.

**Standing.** Claimed. The corollary and its deduction were read. The
proof of the cubic-curve theorem has not been verified here.
