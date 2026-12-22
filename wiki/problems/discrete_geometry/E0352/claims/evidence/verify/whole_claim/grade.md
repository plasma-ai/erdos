---
name: problems/discrete_geometry/E0352/claims/evidence/verify/whole_claim/grade
title: "Problem 352 — Grade of the area-one triangle review"
desc: |
  Grade for Problem 352. The estimate gives a triangle of area one at measure
  74 and above, including infinite measure. It does not assert sharpness.
created: 2026-12-22T01:06:28Z
updated: 2026-12-22T01:06:28Z
---

# Problem 352 — Grade of the area-one triangle review

***

**PASS**. I sustain the **refutation-failed** verdict in `report.md`.
For bounded Borel sets of area $M$, the weighted count satisfies
$|M^2-I|\le74M$. Every planar Lebesgue measurable set of measure at
least $74$, including equality and infinite measure, contains three
vertices of a triangle of area exactly $1$.

## Subject and independence

I examined the report on 2026-12-22 at 01:00 UTC as an independent
mathematical grader (GPT-6). I had a fresh, isolated context and no part in
authorship or review. My entire reading was `verification.md`, `subject.md`
and `report.md` for each of Problems 348 and 352. I graded each argument on
its own merits. The reviewer (GPT-6) records a separate, fresh refutation
assignment limited to both unchanged subjects and the rules, without
prior judgments or outside guidance. The supplied material is consistent
with that account. Neither proof depends on the other.

The subject frozen on 2026-12-22 at 00:54:48 UTC includes the Statement in
`wiki/problems/discrete_geometry/E0352/_index.md`, the Claim in
`wiki/problems/discrete_geometry/E0352/claims/2026_12_16_yxchen_leo.md`
and board notes 2752965 and 2752966 from mo-218508 as reproduced in
`subject.md`. The claimed threshold answers the existential question.

## Grounds for the grade

- **Counting actual triangles.** The half-circle with signed $d$ covers
  each nonzero displacement once with Jacobian $|d|$. Slice overlap is
  at most $w(s)$, so the normalized overlap is bounded even on short
  slices. Its value zero on empty or null slices preserves the identity
  for $M^2$. Positive weighted count supplies two actual base points and
  a third point at perpendicular distance $2/|d|$. This gives the exact
  area. For $M=0$ the count vanishes.
- **Energy bound.** On $|W|\le w$, the squared derivative estimate uses
  $r^2+(1-r^2)^2\le1$ for $r=|W|/w$. Continuity at the vertex permits
  zero endpoints. The exponential average of squared differences
  supplies the factor $1/(2b^2z^2)$ for $z\ne0$. Integrating the $w$
  contribution gives $\pi M/b$. The rotated $W$ weight at radius $\rho$
  has angular integral $\pi\rho^2/(2\sqrt{1+b^2\rho^4/4})\le\pi/b$.
  Its coefficient $4$ gives the required total $5\pi M/b$.
- **Fourier pairing.** The strongest attack concerns adding a term
  constant in $z$ without joint square integrability. With
  $\lambda=4\pi|\xi|$, the added term has absolute integral
  $4\pi M\|\widehat\phi\|_1$ against the scaled test and signed integral
  zero by $\phi(0)=0$. In the reciprocal weight the two powers reduce to
  $\lambda^3/\xi^2$ and $b^2\lambda$, both proportional to $|\xi|$.
  The available first moment suffices. This justifies the cancellation,
  the optimization for nonzero tests and the bound on each piece.
- **Endpoint.** Each piece of the kernel has zero trace at its finite
  cuts, so the weak derivative has no point masses there. Its squared
  norm is twice the integral of $\sin^2 y$ once the boundary term
  vanishes. Pairing each period about its midpoint places the larger
  weights against the smaller values, giving $U^2\le B^{-3}$ and
  $V^2=5B$ on $[B,6B]$. The resulting series has ratio $1/\sqrt6$.
  The first piece uses the correct angular
  Fourier factor $2\pi$. The original pairing admits the integrable
  majorant from $2|d|$, so summation is justified. The rational upper
  bound is below $74$ by $5\,128\,856/41\,300\,000$. This strict margin
  allows a bounded intersection and then a compact subset of measure
  greater than the proved constant, even at measure exactly $74$.

## Coverage and limits

The report satisfies the whole-claim contract. It checks the quantifiers,
normalizations, exceptional sets, uniformity, interchanges and geometric
conclusion, with explicit reasons for the inapplicable audit items.
The two notes contain the argument being checked. Standard measure and
Fourier results apply with the hypotheses given in the report. There is
no local claim dependency, separate literature premise or computational
test to reproduce. The grade covers the supplied notes only. It makes
no finding on sharpness, other editions or formal verification.
