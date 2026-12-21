---
name: ramsey_theory/mills_2026_multicolour_ratio_vanishes/corollary_2_2
title: Corollary 2.2 on the odd-cycle ratio
desc: |
  Mills claims a zero limit for every fixed $n\ge1$. The argument uses
  the disputed numerator bound, and the ratio for $n=1$ is identically one.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[ramsey_theory/mills_2026_multicolour_ratio_vanishes/_index|Mills]],
v1, Corollary 2.2, p. 2.

**Statement.** Mills claims that for every fixed integer $n\ge1$,

$$
\lim_{k\to\infty}\frac{R_k(C_{2n+1})}{R_k(K_3)}=0.
$$

**Proof pointer.** The paper bounds the nonnegative ratio by the geometric
sequence of
[[ramsey_theory/mills_2026_multicolour_ratio_vanishes/theorem_2_1|Theorem 2.1]].
The Lean theorem `refined_ratio_tendsto_zero` concerns that sequence.
Its decay does not supply the missing numerator estimate.

At $n=1$, outside the range of Problem 554, $C_3=K_3$ so the ratio equals
one for every $k$.

**Read status.** Claims checked. The printed corollary and its deduction
were read together with the Lean limit statement.
