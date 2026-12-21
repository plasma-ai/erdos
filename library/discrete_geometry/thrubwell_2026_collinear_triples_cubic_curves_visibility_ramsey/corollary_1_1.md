---
name: discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/corollary_1_1
title: "Corollary 1.1 on collinear quadruples"
desc: |
  Thrubwell claims that among n points of the real projective plane with
  at most a fixed number on each line, the number of collinear quadruples
  is subquadratic.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.** Nempnett Thrubwell,
[[discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/_index|Collinear triples, cubic curves and visibility Ramsey]],
[version 1, Section 1.2, p. 3](https://hexagonmath.org/pdf/2612.01655v1#page=3).
The four-point case is also stated on p. 1.

**Statement.** Fix an integer $b_0\ge3$. For $n$ distinct points in the
real projective plane, at most $b_0$ on any line, the paper claims that
the number of collinear quadruples is $o_{b_0}(n^2)$.

**Proof pointer.** If the count were at least a fixed positive multiple of
$n^2$ for arbitrarily large $n$, so would be the number of supporting
lines, since each carries at most $\binom{b_0}{4}$ unordered quadruples.
Choose four points $a,b,c,d$ on each. Apply the
[[discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/main_theorem|selected-triple theorem]]
with $C=b_0+1$ to the triples $abc$, then to $abd$ on the lines retained
by the first application. The two cubics would share the pairs $a,b$ on
a positive quadratic number of lines. Distinct lines give distinct pairs,
so the cubics would have more than nine points in common for large $n$.
Bézout then forces them to coincide, placing four points of a line on an
irreducible cubic.

**Read status.** Claims checked against the printed statement and short
proof on 20 December 2026. The main theorem on which the argument rests
was not independently checked.

## Bears on

An affine point set embeds in the projective plane. Every line with at
least four points supplies a quadruple, and different lines supply
different quadruples.

- With $b_0=4$ this is the count in
  [[../wiki/problems/discrete_geometry/E0101/_index|Problem 101]].
- For [[../wiki/problems/discrete_geometry/E0102/_index|Problem 102]], at
  density $c>0$ the maximum number on a line must eventually exceed
  every fixed $b_0$. No rate of divergence is given.
- With $b_0=k$ this bounds the number of $k$-point lines in
  [[../wiki/problems/discrete_geometry/E0588/_index|Problem 588]] for
  each fixed $k\ge4$.
