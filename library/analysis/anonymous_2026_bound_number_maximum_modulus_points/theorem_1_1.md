---
name: analysis/anonymous_2026_bound_number_maximum_modulus_points/theorem_1_1
title: "Theorem 1.1 on maximum modulus points"
desc: |
  The number of exact maxima on a circle is at most $2k$ outside a countable
  set of radii, where $k$ is the first exponent gap.
created: 2026-12-22T04:37:16Z
updated: 2026-12-22T04:37:16Z
---

***

**Source.** Anonymous, [[analysis/anonymous_2026_bound_number_maximum_modulus_points/_index|Zenodo v6]],
Theorem 1.1 and footnote 1 on p. 1, proof in §§2–5 ending on p. 6.

**Statement.** Let $f$ be a nonzero entire function other than
a monomial. Write $f(z)=z^m(c_0+c_k z^k+O(z^{k+1}))$ with
$m\ge0$, $k\ge1$ and $c_0 c_k\ne0$. Some countable set
$E_f\subset(0,\infty)$ satisfies

$$
\nu_f(r)\le2k\qquad(r>0,\ r\notin E_f),
$$

where $\nu_f(r)$ counts distinct points of maximum modulus on
the circle of radius $r$.

**Proof.** Put $v(x)=\log M(e^x,f)$. Convexity leaves at most
countably many points where $v'$ fails to exist. At any other
$x$, angular stationarity and radial contact imply that every
maximizer has the same real value $A(z)=v'(x)$ for $A=zf'/f$.
The maximum modulus of $f(z)/z^m$ increases strictly. A left
secant of $v(x)-mx$ thus gives $v'(x)>m$.

At $r=e^x$, the pairs $(z,\bar z)$ lie in the single fiber over
$(r^2,v'(x))$ of the map in
[[analysis/anonymous_2026_bound_number_maximum_modulus_points/proposition_4_2|Proposition 4.2]].
Exclude also the square roots of positive real first coordinates
of the locally finite exceptional set on its image. This adds
only countably many radii. Distinct maximizing points give
distinct pairs, so the fiber bound gives the result.

**Bears on.** Every interval $(R,R+1)$ with $R>0$ contains
an allowed radius. Thus $\liminf_{r\to\infty}\nu_f(r)\le2k$,
answering the second question of
[[../wiki/problems/analysis/E1117/_index|Problem 1117]] negatively.
The exceptional set may depend on $f$ and may be unbounded.

**Read status.** Proof verified in the
[[../wiki/problems/analysis/E1117/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/analysis/E1117/claims/evidence/verify/whole_claim/grade|grade]].
The assessment excludes Remark 5.1 on sharpness and any formalization.
