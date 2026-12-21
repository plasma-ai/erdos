---
name: ramsey_theory/zhu_2026_disproof_erdos_129th_problem/theorem_2_1
title: "Theorem 2.1. An exponential lower bound for every fixed r"
desc: |
  Zhu claims that for fixed $r\ge2$ and sufficiently large $n$ the threshold
  exceeds $\exp(n/(64r^3))$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** In Definition 1.1 (p. 1) of
[[ramsey_theory/zhu_2026_disproof_erdos_129th_problem/_index|Zhu's preprint]],
$R(n;3,r)$ is the least order of a complete graph whose every edge coloring
in $r$ colors has an $n$-set missing a triangle in at least one color.
Theorem 2.1 (p. 3) states that for each fixed integer $r\ge2$ and all
sufficiently large $n$,

$$
R(n;3,r)>\exp\left(\frac{n}{64r^3}\right).
$$

**Proof pointer.** Sections 2.1--2.3 take three disjoint sets of size
$m=\lfloor n/3\rfloor$ inside each $n$-set. The triples with indices
$(i,j,i+j\bmod m)$ use disjoint edges. Under independent uniform coloring,
the chance of missing a specified color on all these triangles is
$(1-r^{-3})^{m^2}$. Zhu sums over colors and sets for
$N=\lfloor\exp(n/(64r^3))\rfloor$.

**Read status.** Claims checked against Definition 1.1 and Theorem 2.1 on
2026-12-20. The proof steps were read without verifying the estimates.

## Bears on

- [[../wiki/problems/ramsey_theory/E0129/_index|Problem 129]]. The lower bound
  would exceed $C^{\sqrt n}$ eventually for every fixed $C>1$.
