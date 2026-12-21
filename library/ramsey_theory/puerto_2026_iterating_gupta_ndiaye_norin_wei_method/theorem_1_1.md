---
name: ramsey_theory/puerto_2026_iterating_gupta_ndiaye_norin_wei_method/theorem_1_1
title: Theorem 1.1 on diagonal and off-diagonal Ramsey numbers
desc: |
  Puerto claims an upper bound with diagonal exponential base at most
  3.7697215 from an explicit off-diagonal function.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.** Puerto,
[[ramsey_theory/puerto_2026_iterating_gupta_ndiaye_norin_wei_method/_index|version 1.1]],
Theorem 1.1, p. 1.

**Statement.** For $k\ge\ell\ge1$ the function $F_8$ given by the interpolation
data in §3.3 is claimed to satisfy

$$
R(k,\ell)\le\exp\!\left(kF_8(\ell/k)+o(k)\right),
\qquad e^{F_8(1)}\le3.7697215.
$$

Thus $R(k,k)\le3.76973^{k+o(k)}$. In particular the limsup of the $k$th
roots would be at most $3.7697215$.

**Proof pointer.** The outline on p. 1 uses Theorem 14 and Lemma 15 of
Gupta, Ndiaye, Norin and Wei. Section 2 discusses the smoothness required
of the interpolants. The split between the interval calculations and the
estimate of Lemma 4.1 is at $\ell/k=10^{-7}$.

**Read status.** Claims checked. Theorem 1.1 was read against p. 1 and
the argument sampled. No numerical certificate was replayed.

**Bears on.** [[../wiki/problems/ramsey_theory/E0077/_index|Problem 77]]
asks for the limit, which this one-sided estimate leaves undetermined.
