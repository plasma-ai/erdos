---
name: ramsey_theory/zhu_2026_disproof_erdos_129th_problem/theorem_3_1
title: "Theorem 3.1. Comparison with the diagonal Ramsey number"
desc: |
  Zhu states that the two-color diagonal Ramsey number bounds the
  triangle-avoidance threshold from above for every $r\ge2$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.**
[[ramsey_theory/zhu_2026_disproof_erdos_129th_problem/_index|Zhu]],
Theorem 3.1 (p. 3), states that for every $r\ge2$,

$$
R(n;3,r)\le R_2(n,n)<4^n,
$$

where $R_2(n,n)$ forces a monochromatic $K_n$ in two colors.

**Proof pointer.** Section 3, pp. 3--4, groups all but one color together.
Either kind of monochromatic clique omits some original color entirely.
Zhu uses the classical binomial upper bound for $R_2(n,n)$.

**Read status.** Claims checked on 2026-12-20 against p. 3. The argument
was read without independent verification.

## Bears on

- [[../wiki/problems/ramsey_theory/E0129/_index|Problem 129]]. This gives an
  exponential upper bound to compare with the proposed $C^{\sqrt n}$.
