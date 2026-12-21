---
name: diophantine_problems/guillabert_2026_crx_erdos_935/erdos_935_parts_iii
title: "erdos_935.parts.iii: the limit from the upper bound"
desc: |
  Guillabert claims that the ratio of the powerful part of a block to
  $n^{\ell+1}$ tends to zero for each $\ell\ge2$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

For each fixed integer $\ell\ge2$, Guillabert states that

$$
\lim_{n\to\infty}\frac{Q_2(n(n+1)\cdots(n+\ell))}{n^{\ell+1}}=0,
$$

where $Q_2$ is the product of the full prime powers of exponent at least two.

**Source.**
[[diophantine_problems/guillabert_2026_crx_erdos_935/_index|Max Guillabert]],
Palomar version 2, `Solution.lean`, `Erdos935.erdos_935.parts.iii`.

## Proof pointer

`Derivations.lean`, `erdos_935_parts_iii_of_abc`, applies the
[[diophantine_problems/guillabert_2026_crx_erdos_935/erdos_935_parts_i|first part]]
with $\varepsilon=1/2$. Since $\ell+1\ge3$, the nonnegative quotient is
eventually at most $n^{-1/2}$. The registered theorem supplies the abc
hypothesis from OpenAI's Lean development.

**Read status.** Claims checked. The limit and its deduction were read on
2026-12-20. Nothing was built or replayed here.

## Bears on

- [[../wiki/problems/diophantine_problems/E0935/_index|Problem 935]] asks for
  this limit in part (iii).
