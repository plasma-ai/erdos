---
name: diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_1
title: Theorem 1 on prime factors of multiplicity one
desc: |
  An claims that every block of at least three consecutive positive
  integers has a product divisible by some prime but not its square.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Theorem 1.** On p. 1 of
[[diophantine_problems/an_2026_powerful_products_consecutive_integers/_index|An's first manuscript]],
for all integers $a\ge1$ and $k\ge3$, the claim is that some prime $p$
satisfies $p\mid B$ and $p^2\nmid B$ for $B=\prod_{i=0}^{k-1}(a+i)$.

**Proof pointer.** The close of Section 4 combines
[[diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_2|the exclusion through length 12]],
a residue search for $13\le k\le17$ and an estimate for the whole block
for $k\ge18$. The last argument assigns each prime to a term of maximum
valuation. It uses a spectral height comparison to limit the remaining
finite calculations. Section 5 describes the checks.

**Read status.** Claims checked. The statement was read on p. 1 and the
division into ranges checked against Sections 3 and 4 on 2026-12-20.
The proof and computations were not verified.
