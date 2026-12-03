---
name: problems/integer_sequences/E0983
title: Problem 983
desc: |
  Asks for estimates of the least $r=f(k,n)$ such that every $k$-element subset
  of $\{1,\ldots,n\}$ has more than $r$ members divisible only by primes from
  some set of $r$ primes, and whether $2\pi(n^{1/2})-f(\pi(n)+1,n)\to\infty$.
tags:
- Number theory
status: claimed
claim: disproved
parts: [divergence]
created: 2026-09-04T09:17:27Z
updated: 2026-11-26T21:44:44Z
---

# Problem 983

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0983/claims/_index|claims/]]: The 1 claim page of Problem 983, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $n\geq 2$ and $\pi(n)<k\leq n$. Let $f(k,n)$ be the smallest
integer $r$ such that in any $A\subseteq \{1,\ldots,n\}$ of size $\lvert
A\rvert=k$ there exist primes $p_1,\ldots,p_r$ such that $>r$ many $a\in A$ are
only divisible by primes from $\{p_1,\ldots,p_r\}$.

Is it true that

$$
2\pi(n^{1/2})-f(\pi(n)+1,n)\to \infty
$$

as $n\to \infty$?

In general, estimate $f(k,n)$, particularly when $\pi(n)+1<k=o(n)$.

**Formulation.** The first question is the part `divergence`. The second asks for an estimate of $f(k,n)$ with no target rather
than a definite question, so it is open-ended: it is not a part, and it never blocks the standing.

**Status.** Claimed: a pending partial claim would settle the definite first part,
and the open-ended second question does not block the standing. The
erdosproblems.com label was OPEN. A disproof of the first question, posted in
the thread on 30 April 2026, is pending
([[problems/integer_sequences/E0983/claims/2026_04_30_price|claim page]]).

**Source.** [erdosproblems.com/983](https://www.erdosproblems.com/983), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #983,
https://www.erdosproblems.com/983.

**References.**

- [Er70b] Erdős, P., Some applications of graph theory to number theory. Proc.
  Second Chapel Hill Conf. on Combinatorial Mathematics and its Applications
  (Univ. North Carolina, Chapel Hill, N.C., 1970) (1970), 136-145.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/481e61e870cb9f023794083070c7023229c4c069/FormalConjectures/ErdosProblems/983.lean)
(pinned at the repository's commit of 2026-11-11; the file was added on
2026-10-29), which states the two questions as the theorems
`erdos_983.parts.i` and `erdos_983.parts.ii`, each with proof `sorry`: that
$2\pi(n^{1/2})-f(\pi(n)+1,n)$ does not tend to infinity, tagged research solved,
and an asymptotic formula for $f(k,n)$ for every $k=k(n)$ with
$\pi(n)+1<k(n)=o(n)$, tagged research open.

## Progress

Not yet compiled.

## Known Results

Not yet compiled.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/integer_sequences/erdos_1970_applications_graph_theory_number_theory/_index|erdos_1970_applications_graph_theory_number_theory]]

<!-- END problem library links -->
