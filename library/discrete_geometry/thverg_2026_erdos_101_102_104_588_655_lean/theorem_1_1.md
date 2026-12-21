---
name: discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/theorem_1_1
title: Theorem 1.1 of Four points on a line
desc: |
  The Planar incidence project claims that for every fixed upper bound on
  collinearity the number of lines through at least four points is $o(n^2)$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Planar incidence project, *Four points on a line. A proposed
proof for Erdős problems 101, 102 and 588*, research draft dated 12 December
2026,
[Theorem 1.1, p. 1](https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/1b01ca07fdb61abe11e07cf935e28b5179f5e9cf/papers/erdos101-102-588-four-point-lines.pdf#page=1),
in
[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/_index|ThVerg's collection]].
The repository LICENSE gives Apache 2.0, read on 2026-12-20.

**Statement.** Fix an integer $K\ge4$. For every $\delta>0$ the draft
claims there is an $N$ such that any $n\ge N$ distinct points in the real
projective plane, at most $K$ on any line, determine fewer than $\delta n^2$
lines containing at least four of them.

In the affine plane $K=4$ gives
[[../wiki/problems/discrete_geometry/E0101/_index|Problem 101]].
For [[../wiki/problems/discrete_geometry/E0588/_index|Problem 588]],
set $K=k$ and count only the lines containing exactly $k$ points.
For the qualitative
question of [[../wiki/problems/discrete_geometry/E0102/_index|Problem 102]],
take $\delta=c>0$. If at least $cn^2$ lines each contain four or more
points, the maximum collinearity must eventually exceed every fixed $K$.
Page 1 gives all three applications. Problem 588 also has a separate
[[discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_588|Lean statement]].

**Proof sketch.** Choose four ordered points on each counted line. The
authors seek to rule out a positive quadratic number of these quadruples.
They exclude degenerating cross-ratios, then adapt the stationary line
arrangements and polynomial sections of the unit-circle draft to obtain
projective coordinates over a number field. The final step (p. 16) uses
Lemma 9.2 to give many triples of representatives the same relation
$ap_A+bp_B=p_C$ with fixed nonzero $a,b$. The restricted sumset argument
of Appendix C would then put $K+1$ distinct projective points on one line.
Page 1 distinguishes the stationary arguments from the finite configurations
used in Lean.

**Read status.** Claims checked. Theorem 1.1 and its applications were read
on the page image on 2026-12-20, with the outline and the concluding
argument on p. 16. The intervening proofs were not checked.
