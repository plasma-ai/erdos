---
name: problems/factorials_binomials/E0404
title: Problem 404
desc: |
  Asks for which $a\ge1$ and primes $p$ the exponents $k$ with
  $p^k\mid a_1!+\cdots+a_n!$ for some $a=a_1<\cdots<a_n$ are bounded, and how
  the largest such $k$ behaves.
tags:
- Number theory
- Factorials
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-23T02:05:00Z
---

# Problem 404

[[problems/factorials_binomials/_index|..]]

[[problems/factorials_binomials/E0404/claims/_index|claims/]]: The 4 claim pages of Problem 404, one per claimant's result; the problem's standing derives from them.

***

**Statement.** For which integers $a\geq 1$ and primes $p$ is there a finite
upper bound on those $k$ such that there are $a=a_1<\cdots<a_n$ with

$$
p^k \mid (a_1!+\cdots+a_n!)?
$$

If $f(a,p)$ is the greatest such $k$, how does this function behave?

Is there a prime $p$ and an infinite sequence $a_1<a_2<\cdots$ such that if
$p^{m_k}$ is the highest power of $p$ dividing $\sum_{i\leq k}a_i!$ then $m_k\to
\infty$?

**Status.** Open. Bloom's catalog labeled the problem OPEN (page last edited 29
September 2025). The standing in the frontmatter derives from the claim pages.
erdosproblems.com credits Lin [Li76] with $f(2,2)\le254$, a pending partial
claim on
[[problems/factorials_binomials/E0404/claims/1976_01_01_lin|its claim page]].
Exact values posted in the thread in July 2026 are also pending partial claims.
The values of $f(a,2)$ for $a\le256$ are on
[[problems/factorials_binomials/E0404/claims/2026_07_07_kitamura|their page for p = 2]].
The values of $f(a,p)$ at some pairs with $p=3,5,7,11,13$ are on
[[problems/factorials_binomials/E0404/claims/2026_07_08_kitamura|their page for odd primes]].
[[problems/factorials_binomials/E0404/claims/2026_12_22_wang|Wang 2026]] is a
pending partial claim in Lean 4 proving power-saving zero measure and density-1
finiteness at $p=2$, a Cantor-space embedding, uncountability, and lower
Minkowski dimension $\underline{\dim}_B(K_2) \ge (\log_2 6)/4$ for $K_2$,
nowhere-denseness of $K_p$ for all primes $p$, superpolynomial fixed-start lower
bounds for large odd primes, and the two-sided $p$-adic phase transition, while
leaving Question 3 and $K_2 \cap \mathbb{Z}_{>0} = \emptyset$ open. The
September 2025 comments in the thread are posts without a manuscript and have no
claim page.

**Source.** [erdosproblems.com/404](https://www.erdosproblems.com/404), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #404,
https://www.erdosproblems.com/404.

**References.**

- [Li76] Lin, S., On two problems of Erdős concerning sums of distinct
  factorials. Bell Laboratories internal memorandum (1976); the
  erdosproblems.com citation prints 1960, a misprint (see
  [[problems/factorials_binomials/E0403/_index|Problem 403]]).

**Formalization.** None recorded in formal-conjectures: formal-conjectures has
no statement file for the problem, and the community database lists it as not
formalized. Lean certificates of particular values of $f$ are linked from
Kitamura's claim pages, and
[[problems/factorials_binomials/E0404/claims/2026_12_22_wang|Wang 2026]] links
a 15-module Lean 4 + Mathlib development covering the density-1 $p=2$
finiteness, $K_2$ fractal geometry, phase-transition, and superpolynomial
lower-bound results recorded on its claim page; this corpus has not built any of
them.

## Current assessment

The questions, as erdosproblems.com states them (page last edited 29 September
2025): for which $a\ge1$ and primes $p$ is the exponent of $p$ in a sum of
distinct factorials beginning with $a!$ bounded; how does the largest exponent
$f(a,p)$ behave; and is there a prime $p$ and an infinite increasing sequence
whose partial factorial sums are divisible by ever higher powers of $p$? All
three are open. The erdosproblems.com commentary records one result, Lin's
$f(2,2)\le254$ from a 1976 memorandum, so the first question has the answer
yes at $(2,2)$. Kitamura's two repositories of July 2026 compute $f(a,2)$
exactly for every $a\le256$, with $f(2,2)=254$ (so Lin's bound is sharp),
$f(a,2)=v_2(a!)$ for odd $a$, and $f(34,2)=18444$ the largest value in the
range, and compute $f(a,p)$ exactly at some pairs with $p=3,5,7,11,13$; each
exact value answers the first question yes at its pair. Their lower-bound
witnesses, such as $f(1,5)\ge20000$, decide nothing. Tao's thread posts of
29 September 2025 observe that $f(1,5)$ appears very large and possibly
infinite, and give a lemma for lifting a lower bound on $f(a,p)$ from $N$ to
$N+H$ when the subset sums of $H$ consecutive factorials cover the residues
modulo the relevant power of $p$; the posts are comments without a manuscript
and have no pages. Separately,
[[problems/factorials_binomials/E0404/claims/2026_12_22_wang|Wang 2026]]
records a pending unrefereed Lean 4 development claiming power-saving zero
measure $|K_2^{(M)}|/2^M \le M^{-1/5000}$ and density-1 finiteness at $p=2$,
uncountability and lower Minkowski dimension $\underline{\dim}_B(K_2) \ge
(\log_2 6)/4$ for $K_2$, empty interior of $K_p$ for all primes $p$,
unconditional superpolynomial lower bounds for large odd primes, and the
two-sided $p$-adic phase transition, while leaving Question 3 and
$K_2 \cap \mathbb{Z}_{>0} = \emptyset$ open.

The author-recorded
[[research/factorial_sum_valuation_tree|finite congruence and compactness argument]]
gives a complete decision at each fixed precision and proves that
unboundedness of $f(a,p)$ for one fixed pair is equivalent to an infinite
sequence beginning with $a$ whose partial-sum valuations tend to infinity.
It also gives a direct eight-residue proof of $f(4,2)=6$ and the identity
$f(a,p)=v_p(a!)$ when $p\mid a+1$. It exhibits no unbounded pair, and
does not independently review the reported 2026 tables or repositories. A
uniform lifting argument at every precision is the missing step for the
infinite-sequence question; survival to a fixed precision is insufficient.
