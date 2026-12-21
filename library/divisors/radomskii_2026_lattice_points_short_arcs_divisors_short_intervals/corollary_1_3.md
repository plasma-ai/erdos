---
name: divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals/corollary_1_3
title: Corollary 1.3
desc: |
  Radomskii claims the closed-interval form of Ruzsa's bound for every
  positive integer and every positive exponent.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals/_index|Radomskii]],
version 1, p. 4, Corollary 1.3.

**Statement.** Radomskii claims that for each $\epsilon>0$ some
$C(\epsilon)>0$ bounds the number of positive divisors of $m$ in
$[\sqrt m,\sqrt m+m^{1/2-\epsilon}]$ for every positive integer $m$.

**Proof pointer.** Take $x=\sqrt m\ge1$ in
[[divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals/theorem_1_2|Theorem 1.2]].

**Read status.** Claims checked. Read the printed statement and its
deduction on 2026-12-20. The proof of the general bound was not verified.

**Bears on.**

- [[../wiki/problems/divisors/E0886/_index|Problem 886]] asks only for
  the open interval and sufficiently large $m$.
- For [[../wiki/problems/divisors/E0887/_index|Problem 887]], fix
  $\epsilon=1/8$. For each $A>0$ and $m\ge\max(1,A^8)$,
  $Am^{1/4}\le m^{3/8}$. Thus $C(1/8)$ would work for every $A$.
  This specialization is a consequence drawn here.
