---
name: diophantine_problems/berg_2026_fixed_diameter_quasi_progressions_integer_squares/theorem_1_2
title: Theorem 1.2 on the length of square quasi-progressions
desc: |
  Berg states that for each integer $C\ge0$ the length is bounded
  uniformly in the least gap and the first square.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

**Theorem 1.2** ([p. 2](https://hexagonmath.org/pdf/2612.00991v1#page=2)
of
[[diophantine_problems/berg_2026_fixed_diameter_quasi_progressions_integer_squares/_index|Berg's paper]]).
For each integer $C\ge0$, Berg claims that there is an integer $K(C)\ge1$
such that for any integer $d\ge1$ and any sequence of integers
$0\le x_0<\cdots<x_{\ell-1}$ of length $\ell\ge1$,

$$
d\le x_{i+1}^2-x_i^2\le d+C\quad(0\le i<\ell-1)
\quad\Longrightarrow\quad \ell\le K(C).
$$

## Proof pointer

The abstract describes a lattice walk with bounded steps, a collinearity
argument and two uses of Faltings's theorem. The conclusion of the proof
compares Proposition 9.1, bounding a sequence of reconstructed values by
five distinct values, with Proposition 11.3.

**Read status.** Claims checked on 2026-12-20 against pp. 1–2, including
the equivalence of the formulations in roots and in squares. The proof
outline and final contradiction were read without verifying the argument.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0782/_index|#782]] has the same
  positive lower gap requirement in its modified first question.
