---
name: ramsey_theory/mills_2026_multicolour_ratio_vanishes/theorem_2_1
title: Theorem 2.1 on the geometric comparison
desc: |
  Mills claims the Ramsey ratio is bounded by $(2n+1)(2/3.199)^k$ for
  fixed $n\ge1$ and all sufficiently large $k$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[ramsey_theory/mills_2026_multicolour_ratio_vanishes/_index|Mills]],
v1, §1 and Theorem 2.1, pp. 1–2.

**Statement.** For each fixed integer $n\ge1$ and all sufficiently large
numbers of colors $k$, Mills claims

$$
\frac{R_k(C_{2n+1})}{R_k(K_3)}\le(2n+1)(2/3.199)^k.
$$

**Proof pointer.** Section 1 takes the numerator to be at most
$(2n+1)2^k$ and the denominator at least $c^k$ for some $c>3.199$.
The Lean declaration `refined_ratio_bound` assumes upper and lower bounds
of these forms, with $3.199$ for the lower base, and positivity of the
denominator. Its variables are real-valued functions on the naturals.

**Conflict.** The numerator estimate is attributed to Bondy and Erdős.
Their
[[ramsey_theory/bondy_1973_ramsey_numbers_cycles_graphs/comments_p53|p. 53]]
gives $(2n+1)(k+2)!$ as an upper bound.
[[ramsey_theory/day_2017_multicolour_ramsey_numbers_odd_cycles/theorem_4|Day and Johnson's Theorem 4]]
gives $R_k(C_{2n+1})>2n(2+\varepsilon)^{k-1}$ for some fixed
$\varepsilon>0$ and all large $k$. This eventually exceeds the assumed
upper bound because $(2+\varepsilon)/2>1$.

**Read status.** Claims checked. The comparison and hypothesis were read
against the print and the Lean declaration. The conflicting estimates
are cited from the linked result pages.
