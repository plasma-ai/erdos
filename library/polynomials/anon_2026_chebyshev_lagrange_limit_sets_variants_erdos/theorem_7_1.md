---
name: polynomials/anon_2026_chebyshev_lagrange_limit_sets_variants_erdos/theorem_7_1
title: Theorem 7.1 (p. 8). Points admitting a finite cluster value
desc: |
  For any continuous function the points where the Chebyshev interpolants
  have a finite cluster value form a dense subset of $[-1,1]$.
created: 2026-12-22T04:32:44Z
updated: 2026-12-22T04:32:44Z
---

***

**Source.** Theorem 7.1, §7.1, p. 8 of the
[[polynomials/anon_2026_chebyshev_lagrange_limit_sets_variants_erdos/_index|unsigned note dated 29 April 2026]].

**Statement.** Let $f$ be real and continuous on $[-1,1]$. Write $D(f)$
for the set of $x$ where the interpolants of $f$ at the roots of $T_n$
have a finite subsequential limit. Then $D(f)$ contains every
$\cos(\pi\alpha)$ with $0\le\alpha\le1$ irrational or rational with
even reduced denominator. If $D(f)$ is closed, it equals $[-1,1]$.

**Proof.** Lemmas 6.2 and 6.3 in the proof of
[[polynomials/anon_2026_chebyshev_lagrange_limit_sets_variants_erdos/theorem_1_1|Theorem 1.1]]
force the value $f(x)$ at those points. The points with irrational
$\alpha$ alone are dense by the cosine parametrization.

**Read status.** Proof verified in the
[[../wiki/problems/polynomials/E1151/claims/evidence/verify/whole_claim/report|review of 22 December 2026 UTC]]
and its
[[../wiki/problems/polynomials/E1151/claims/evidence/verify/whole_claim/grade|grade]],
including the forced limits in §6.

## Bears on

- [[../wiki/problems/polynomials/E1151/_index|Problem 1151]].
  Prescribing $D(f)$ as a proper closed set is impossible. Prescribing
  the cluster values at one point is a different question.
