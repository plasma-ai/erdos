---
name: irrationality/ruiz_camacho_2026_diophantine_stability_adelic_obstructions_reciprocal_sums_arbitrary_subsets/theorem_16_2
title: Theorem 16.2
desc: |
  The theorem claims irrationality of every infinite subsum of $1/(b^n-1)$ after
  omission of $n=1$, but the author identifies a gap in version 4.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.** Daniel E. Ruiz Camacho,
[[irrationality/ruiz_camacho_2026_diophantine_stability_adelic_obstructions_reciprocal_sums_arbitrary_subsets/_index|Diophantine Stability and Adelic Obstructions]],
Theorem 16.2 in version 1 (p. 40) and version 4 (p. 50).

**Statement.** Fix an integer $b\ge2$ and an infinite set $A$ of
positive integers. Put $A_\star=A\setminus\{1\}$. The theorem states that

$$
S_\star=\sum_{n\in A_\star}\frac1{b^n-1}<1
$$

is irrational. The upper bound is automatic since
$1/(b^n-1)<2^{1-n}$ for $n\ge2$.

**Proof.** Version 1, Sections 16–17, argues that new prime factors or
increasing valuations at a fixed prime force changes in the digit blocks
that preclude any fixed period. In version 4 the first case of the proof
(p. 50) uses $D_k=o(p_k)$ for a bound $D_k$ on carry propagation at
the stage introducing the prime $p_k$. Remark 15.8 (pp. 45–46) gives a
sufficient condition involving the stage period $L_k$, namely
$(\log L_k)/\log\log L_k=o(p_k)$. The author explicitly leaves the
general separation problem open on p. 4. The conclusion on pp. 61–62
requires separation along a subsequence.

**Read status.** Claims checked. The two printed statements,
the opening of the proofs and the qualifications in version 4 were read.
The proof was not verified.

**Bears on.**

- [[../wiki/problems/irrationality/E0257/_index|Problem 257]]
  takes $b=2$. Omitting $1$ changes the sum by zero or one.
