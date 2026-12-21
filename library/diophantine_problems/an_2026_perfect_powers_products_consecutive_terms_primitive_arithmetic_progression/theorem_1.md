---
name: diophantine_problems/an_2026_perfect_powers_products_consecutive_terms_primitive_arithmetic_progression/theorem_1
title: Theorem 1 excluding perfect powers in primitive progressions
desc: |
  An claims that for coprime positive $a,d$, the product of $k\ge4$ terms
  beginning with $a$ and increasing by $d$ cannot be a perfect power.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Theorem 1.** On p. 1 of
[[diophantine_problems/an_2026_perfect_powers_products_consecutive_terms_primitive_arithmetic_progression/_index|version 1]],
An claims that for all positive integers $a,d,k,y,\ell$ with
$\gcd(a,d)=1$, $k\ge4$ and $\ell\ge2$,

$$
\prod_{i=0}^{k-1}(a+id)\ne y^\ell.
$$

**Proof pointer.** Section 1 uses Erdős–Selfridge for $d=1$,
Győry–Hajdu–Pintér for $k\le34$ and Hirata-Kohno, Laishram, Shorey and
Tijdeman for squares through length $100$. It invokes a largest-prime-factor
bound of Shorey and Tijdeman. Sections 2–4 assign each prime to a term of
maximal valuation and apply a spectral height estimate. The remaining
ranges start at $k=35$ for $\ell\ge3$ and $k=101$ for $\ell=2$.

**Read status.** Claims checked. Theorem 1 and the reductions on p. 1 were
read on 2026-12-20. The proof and numerical inequalities were not verified.
