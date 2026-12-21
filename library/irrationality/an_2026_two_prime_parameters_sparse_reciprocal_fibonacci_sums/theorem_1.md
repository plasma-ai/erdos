---
name: irrationality/an_2026_two_prime_parameters_sparse_reciprocal_fibonacci_sums/theorem_1
title: Theorem 1
desc: |
  An claims that $\sum_i1/F_{n_i}$ is irrational for every positive integer
  sequence with $n_{i+1}\ge c n_i$ for some fixed $c>1$.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.** Xiru An,
[[irrationality/an_2026_two_prime_parameters_sparse_reciprocal_fibonacci_sums/_index|Two prime parameters for sparse reciprocal Fibonacci sums]],
Theorem 1, p. 1, manuscript dated 18 December 2026.

**Statement.** Write $F_0=0$, $F_1=1$ and $F_{m+2}=F_{m+1}+F_m$.
For every infinite increasing sequence of positive integers
$n_0,n_1,\ldots$ satisfying $n_{i+1}\ge c n_i$ for all $i\ge0$ with a
fixed real $c>1$, the series $\sum_{i\ge0}1/F_{n_i}$ has irrational sum.

**Proof.** Sections 2–4 expand the scaled sum as a signed Lambert series
in $(\sqrt5-1)/2$. A norm estimate rules out two long coefficient blocks
differing only at the center if the sum lies in $\mathbb Q(\sqrt5)$.
Two auxiliary primes are used to force such a discrepancy if the odd
parts of the indices are unbounded. Descent by removing doubling orbits
then forces a negative coefficient of $\sqrt5$, excluding a rational sum.

**Formalization.** In `JSP230.lean`, `JSP230.real_gap` uses positive
indices and the real gap above. The theorem `JSP230.erdos_267` uses
strictly increasing natural indices with rational ratio bound $c>1$.
The comparison `gap_iff` uses a rational between $1$ and the real bound
in one direction. In the other, an index of zero would give a zero
quotient in Lean, contradicting the lower bound. The extra integer
$q$ with $c^q\ge2$ in `Sparse` is obtained from $c>1$.

**Read status.** Claims checked. The printed statement, expansion,
descent and Section 5 were read, as were the main Lean file and definitions
in `Digits.lean` and `Lattice.lean`. No build or replay was made.

**Bears on.**

- [[../wiki/problems/irrationality/E0267/_index|Problem 267]]
  asks for the same conclusion, indexing from $1$ instead of $0$.
