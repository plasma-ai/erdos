---
name: polynomials/anon_2026_chebyshev_lagrange_limit_sets_variants_erdos/proposition_7_2
title: Proposition 7.2 (p. 9). A common cluster set at every point
desc: |
  No continuous function has $\{-1,1\}$ as the cluster set of its
  Chebyshev interpolants at every point of $[-1,1]$.
created: 2026-12-22T04:32:44Z
updated: 2026-12-22T04:32:44Z
---

***

**Source.** Proposition 7.2, §7.2, p. 9 of the
[[polynomials/anon_2026_chebyshev_lagrange_limit_sets_variants_erdos/_index|unsigned note dated 29 April 2026]].

**Statement.** No real continuous $f$ on $[-1,1]$ has the following
property at every point $x$ of the interval. The values at $x$ of its
interpolants at the roots of $T_n$ have precisely $-1$ and $1$ as
their finite subsequential limits.

**Proof.** On the dense set specified in
[[polynomials/anon_2026_chebyshev_lagrange_limit_sets_variants_erdos/theorem_7_1|Theorem 7.1]],
the proof of
[[polynomials/anon_2026_chebyshev_lagrange_limit_sets_variants_erdos/theorem_1_1|Theorem 1.1]]
gives $f(x)$ itself as a subsequential limit. Hence $f$ would take
values in $\{-1,1\}$ there and by continuity everywhere. Connectedness
makes $f$ constant, so its interpolants have just one limit.

**Read status.** Proof verified in the
[[../wiki/problems/polynomials/E1151/claims/evidence/verify/whole_claim/report|review of 22 December 2026 UTC]]
and its
[[../wiki/problems/polynomials/E1151/claims/evidence/verify/whole_claim/grade|grade]].
The argument uses the specific forced value from Lemmas 6.2 and 6.3.

## Bears on

- [[../wiki/problems/polynomials/E1151/_index|Problem 1151]].
  The function realizing a given closed set may need to depend on
  the chosen point.
