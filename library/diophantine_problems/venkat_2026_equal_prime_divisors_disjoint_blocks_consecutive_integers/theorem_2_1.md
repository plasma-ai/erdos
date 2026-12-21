---
name: diophantine_problems/venkat_2026_equal_prime_divisors_disjoint_blocks_consecutive_integers/theorem_2_1
title: Theorem 2.1 on the number of pairs
desc: |
  For fixed lengths at least two, Venkat claims at most
  $O_{k,\ell,\varepsilon}(X^{2/3+\varepsilon})$ pairs with the same prime
  factors and increasing first terms up to $X$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Theorem 2.1.** Fix integers $k,\ell\ge2$ and $\varepsilon>0$. On p. 3 of
[[diophantine_problems/venkat_2026_equal_prime_divisors_disjoint_blocks_consecutive_integers/_index|the preprint]],
Venkat counts integer pairs $1\le x<y\le X$ for which
$\prod_{i=0}^{k-1}(x+i)$ and $\prod_{j=0}^{\ell-1}(y+j)$ have the same
prime divisors. The claimed bound is
$O_{k,\ell,\varepsilon}(X^{2/3+\varepsilon})$, allowing overlap.

**Proof pointer.** Section 2 bounds the number of partners of any fixed
start and counts products with large quotients by their radicals. When
$k>\ell$, Section 2.4 groups the remaining pairs by the ratio of the two
products and applies Pila's bound for integral points on each curve.

**Read status.** Claims checked. The statement on p. 3 and parts of the
proof on pp. 3–5 were read on 2026-12-20. The proof was not verified.
