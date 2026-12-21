---
name: number_theory/liu_2026_number_theory_notes/erdos_145_corollary_2
title: Corollary 2 of JSP-000146 on each real moment
desc: |
  Peilin Liu claims a positive finite limit for each normalized moment of
  the gaps starting at squarefree integers up to a real cutoff.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Let $s_1<s_2<\cdots$ enumerate the positive squarefree integers. For every
fixed real $\alpha\ge0$, Corollary 2 claims

$$
\sum_{s_j\le X}(s_{j+1}-s_j)^\alpha=F_1(\alpha)X+o(X)
\qquad(X\to\infty),\qquad 0<F_1(\alpha)<\infty.
$$

Here $F_1(\alpha)=\sum_{d\ge1}\rho(d)d^\alpha$ with the coefficients of
[[number_theory/liu_2026_number_theory_notes/erdos_145_theorem_1|Theorem 1]].

**Source.** Peilin Liu,
[*Joint moments of squarefree gaps in short intervals*](https://github.com/peilinliu66-dev/number-theory-notes/blob/061b9de394ecaa1720b819c1e736705a63142a00/JSP-000146.md),
version 1, 13 December 2026 (12 December UTC), Section 1, Corollary 2.
The note gives no license. See the
[[number_theory/liu_2026_number_theory_notes/_index|collection]].

**Read status.** Claims checked against the full note on 2026-12-20.
No proof was verified.

## Proof pointer

Liu applies Theorem 1 to one gap and $I=(0,X]$. At exponent zero the limit
counts squarefree starts per unit length, giving $6/\pi^2$. Positive
powers of a gap are at least one. Theorem 1 relies on the moving binary
forms estimate in OpenAI's unrefereed abc manuscript.

## Bears on

- [[../wiki/problems/integer_sequences/E0145/_index|Problem 145]] asks
  for existence of this limit. Liu's
  [[number_theory/liu_2026_number_theory_notes/erdos_145|Lean statement]]
  omits its value.
