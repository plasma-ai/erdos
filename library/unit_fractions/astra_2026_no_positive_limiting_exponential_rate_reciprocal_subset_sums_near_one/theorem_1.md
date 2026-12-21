---
name: unit_fractions/astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one/theorem_1
title: Theorem 1
desc: |
  The preprint rules out a positive finite limit for $-\log\delta(N)/N$ as its
  main claim.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[unit_fractions/astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one/_index|No positive limiting exponential rate]],
Theorem 1, p. 1. The Lean statements are `Erdos311.noPositiveLimit` and
`Erdos311.negationOfPin` in
[Solution.lean](https://github.com/BarkaszPeter/erdos-311-reciprocal-subset-sums/blob/dd85cc9aa52f145de0e5efd5ffa2861b935c76a7/Solution.lean#L1143-L1156).

**Statement.** For $N\ge1$ take $\delta(N)$ to be the least nonzero value
of $|1-\sum_{a\in A}1/a|$ among all $A\subseteq\{1,\ldots,N\}$.
There is no real $c>0$ such that $u(N)/N\to c$, where
$u(N)=-\log\delta(N)$. In particular, no such $c$ belongs to $(0,1)$.

**Proof.** Sections 3–4 clear denominators by $\operatorname{lcm}(1,\ldots,N)$
and use large primes to apply
[[unit_fractions/astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one/lemma_1|Lemma 1]]
to tuples of error numerators. For fixed $\eta>0$, the argument forces
a fixed nonzero polynomial to vanish on the grid formed from the errors
with $n\le N$ and $u(n)\ge\eta N$, for all sufficiently large $N$.
Interpolation bounds the number of distinct such $u(n)$ by the degree
$D$ of that polynomial. In Section 5 convergence to $c>0$ would give
$D+1$ distinct values by taking $\eta=c/4$ and equally spaced indices
in the upper half of a sufficiently long interval.

**Read status.** Claims checked. The statement, grid argument and
last contradiction were read, as were the definition and final Lean
declarations. The proof was neither built nor replayed here.

**Bears on.**

- [[../wiki/problems/unit_fractions/E0311/_index|Problem 311]]
  asks exactly about $0<c<1$.
