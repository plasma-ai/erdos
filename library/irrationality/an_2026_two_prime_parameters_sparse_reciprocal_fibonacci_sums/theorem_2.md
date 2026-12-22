---
name: irrationality/an_2026_two_prime_parameters_sparse_reciprocal_fibonacci_sums/theorem_2
title: Theorem 2
desc: |
  An characterizes the sparse sums in $\mathbb Q(\sqrt5)$ by finitely many
  disjoint doubling orbits and a finite set of remaining indices.
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T02:19:40Z
---

***

**Source.** Xiru An,
[[irrationality/an_2026_two_prime_parameters_sparse_reciprocal_fibonacci_sums/_index|Two prime parameters for sparse reciprocal Fibonacci sums]],
Theorem 2, p. 1, manuscript dated 18 December 2026.

**Statement.** Suppose $A=\{n_0<n_1<\cdots\}$ is an infinite set of
positive integers and $n_{i+1}\ge c n_i$ for all $i\ge0$ with a fixed
real $c>1$. Write $S(A)=\sum_{m\in A}1/F_m$ for the sum of reciprocal
Fibonacci numbers. Then $S(A)\in\mathbb Q(\sqrt5)$ if and only if $A$
is the disjoint union of a finite set and finitely many orbits
$\{m2^j:j\ge0\}$ with positive integer starting points $m$. With $h$
orbits one has $S(A)\in\mathbb Q-h\sqrt5/2$.

**Proof.** Propositions 5 and 6 bound the odd parts and extract a full
doubling orbit. Deleting it raises the eventual lower bound on the odd
parts. The argument on p. 4 therefore stops with finitely many indices,
and the contribution of each deleted orbit is rational minus $\sqrt5/2$.

**Read status.** Proof verified for the written theorem. The
[[../wiki/problems/irrationality/E0267/claims/evidence/verify/whole_claim/report|review of 22 December 2026 UTC]]
checks both directions and the contribution of each orbit, including an
orbit with odd starting point. Section 5 limits the corresponding Lean
result to negativity of the radical coefficient.

**Bears on.**

- [[../wiki/problems/irrationality/E0267/_index|Problem 267]]
  follows since $h\ge1$.
