---
name: polynomials/chen_et_al_2026_limit_point_set_real_roots_random_polynomials/corollary_1_3
title: Corollary 1.3 on independent uniform signs
desc: |
  For uniform signs, the authors claim the same interval of subsequential
  limits for distinct real roots and for roots counted with multiplicity.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[polynomials/chen_et_al_2026_limit_point_set_real_roots_random_polynomials/_index|Chen et al.]],
arXiv:2611.16157v2, Corollary 1.3 and its proof, p. 3.

## Statement

Take independent uniform signs $\xi_0,\xi_1,\ldots$ and count the real
roots $R_n$ of $\sum_{j=0}^n\xi_jx^j$ either once each or with algebraic
multiplicity. The preprint claims that almost surely $R_n/\log n$ has
lower limit $1/\pi$ and upper limit $1/\pi+C_*$, where $C_*>1/\pi$ is
defined by (1.5) and $J(C_*)=1$ in
[[polynomials/chen_et_al_2026_limit_point_set_real_roots_random_polynomials/theorem_1_2|Theorem 1.2]].
Every value in that closed interval is approached along a subsequence
depending on the signs and the value.

**Proof pointer.** The sign law satisfies the moment condition of Theorem
1.2. The paper cites Peled, Sen and Zeitouni [32, Theorem 1.2] for an
$O(n^{-2})$ bound on the probability of a multiple root. Borel–Cantelli
then makes the two counts agree eventually almost surely.

**Read status.** Claims checked. The statement and proof were read. The
inputs were not verified.

## Bears on

- [[../wiki/problems/polynomials/E0521/_index|Problem 521]] asks whether
  the ratio tends to $2/\pi$ almost surely. The claimed limit set would
  rule this out and give the exact upper limit.
