---
name: diophantine_problems/howe_et_al_2026_sums_distinct_powers_after_finite_deletion/theorem_1
title: Theorem 1 on sums of powers with a positive cutoff
desc: |
  The authors claim that if a finite set of bases $D$ has gcd one and
  $\sum_{d\in D}1/(d-1)\ge1$, then deleting finitely many labeled powers
  preserves eventual completeness.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Theorem 1.** Let $D$ be a finite set of integers at least three with
$\gcd D=1$ and $\sum_{d\in D}1/(d-1)\ge1$. The
[[diophantine_problems/howe_et_al_2026_sums_distinct_powers_after_finite_deletion/_index|manuscript]]
claims that for each fixed integer $k\ge1$ every sufficiently large integer
is a sum of powers $d^j$ with $d\in D$ and $j\ge k$, each pair $(d,j)$
used at most once. Equal values with distinct labels may both be used.
This is equivalent to deleting any finite set of labels, since one can
choose a cutoff above all deleted exponents.

**Proof pointer.** Section 1.1 outlines a Fourier estimate to find a long
interval of subset sums. For sets containing $\{3,4,6\}$ or $\{3,4,7\}$,
the argument uses the triple alone and a signed estimate with sixteen
copies. Sections 16–21 treat limiting densities, using Wu's projection
theorem for positivity. Section 27 transfers the estimates to integers.

**Read status.** Claims checked. The statement and definitions were read
in the authors' TeX source, Section 1, Theorem 1, on 2026-12-20. The proof
was not verified.
