---
name: ramsey_theory/snyder_2026_global_exponential_threshold_sandwich/r3_two_global_exponential_sandwich
title: "R3_two_global_exponential_sandwich. Two colors and all n at least 120"
desc: |
  Star Fleet Math claims exponential lower and upper bounds for the least
  order forcing an n-set missing a triangle in one of two colors.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** In
[[ramsey_theory/snyder_2026_global_exponential_threshold_sandwich/_index|F-015]],
`ExactGrowthGlobal.lean`, `R3_two_global_exponential_sandwich` states that
for every natural $n\ge120$,

$$
2^{\lfloor n/120\rfloor}<R(n;3,2)\le 2^{2n}.
$$

**Proof pointer.** For $t=\lfloor n/120\rfloor$, the file uses
monotonicity in the test size to transfer a counterexample on $2^t$
vertices from size $60t$ to size $n$. The upper bound uses finite Ramsey
theory.

**Read status.** Claims checked against the theorem and its proof steps on
2026-12-20. No build or replay here.

## Bears on

- [[../wiki/problems/ramsey_theory/E0129/_index|#129]]. The lower bound also
  contradicts an eventual bound of the proposed form.
