---
name: arithmetic_functions/aitobit_2026_additive_strengthening_erdos_problem_679/additive_refutation
title: Erdos679.additive_refutation
desc: |
  For every fixed additive constant and cutoff, the proposed bound fails
  for some offset beyond the cutoff at each sufficiently large integer.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[arithmetic_functions/aitobit_2026_additive_strengthening_erdos_problem_679/_index|AItoBit]],
`Solution.lean`, `Erdos679.additive_refutation`.

**Statement.** For every $C\in\mathbb R$ and $K\in\mathbb N$, every
sufficiently large integer $n$ admits an integer $K<k<n$ with

$$
\omega(n-k)\ge \frac{\log k}{\log\log k}+C,
$$

where $\omega$ counts distinct prime factors. The theorem assumes no prime
number asymptotic.

**Proof pointer.** Enlarge $K$ to $K_0>e^e$. For the product $P_m$ of the
first $m$ primes, Chebyshev and Stirling estimates give an $m$ for which
$\log x/\log\log x+C<m$ at $x=K_0+P_m$. Take $k$ congruent to $n$ modulo
$P_m$ in $(K_0,x]$. For $n>x$, all $m$ primes divide $n-k$.

**Read status.** Claims checked against the declaration and final argument
in `Solution.lean` on 2026-12-20. The imported estimates were not verified
and the proof was not replayed here.

**Bears on.**
[[../wiki/problems/arithmetic_functions/E0679/_index|Problem 679]].
The argument addresses only the additive error.
