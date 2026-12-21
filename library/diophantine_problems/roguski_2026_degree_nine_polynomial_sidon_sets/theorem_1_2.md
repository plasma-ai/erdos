---
name: diophantine_problems/roguski_2026_degree_nine_polynomial_sidon_sets/theorem_1_2
title: Theorem 1.2 on all sufficiently large steps
desc: |
  Assuming two cases of sharp higher abc, Roguski claims that all
  sufficiently large steps work at each fixed degree at least nine.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

**Theorem 1.2** (p. 3 of
[[diophantine_problems/roguski_2026_degree_nine_polynomial_sidon_sets/_index|Roguski's paper]]).
Assume sharp higher abc over number fields in Definition 1.1, pp. 2–3,
at indices $2$ and $3$, with no exceptional hypersurface at index $2$.
Roguski claims that for every integer $n\ge9$ there is an integer
$M_0(n)\ge2$ such that for every integer $M\ge M_0(n)$, setting
$f(X)=(1+MX)^n$ gives

$$
f(a)+f(b)\ne f(c)+f(d)
$$

for distinct pairs of integers $(a,b),(c,d)$ with $0\le a\le b$ and
$0\le c\le d$.

## Proof pointer

Section 2 uses a height bound away from the exceptional hypersurface
and controls the exceptional curves by a genus estimate and Belyi
maps. The last step chooses $M$ larger than the relevant coordinates
of all primitive collisions. Dividing the four bases by their common
divisor preserves their common residue modulo $M$.

**Read status.** Claims checked against the printed statement on
2026-12-20. The proof outline and the concluding deduction were read
without verifying the proof.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0324/_index|#324]] requires
  only strict pairs, as in the
  [[diophantine_problems/roguski_2026_degree_nine_polynomial_sidon_sets/erdos_324|Lean theorem]].
