---
name: arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/theorem_1_1
title: "Theorem 1.1: g(n) > n^(1-ε) for infinitely many n, for every ε > 0"
desc: |
  For every $\varepsilon>0$, infinitely many $n$ have more than
  $n^{1-\varepsilon}$ preimages under Euler's totient function.
  OpenAI proves this by counting products of distinct primes with
  smooth predecessors.
created: 2026-10-06T23:57:54Z
updated: 2026-12-22T04:03:00Z
---

***

## Statement

Let $g(n)=\#\{m\ge1:\varphi(m)=n\}$ for positive integers $n$.
**Theorem 1.1** states that for every real $\varepsilon>0$ there are
infinitely many distinct $n$ for which

$$
g(n)>n^{1-\varepsilon}.
$$

Together with Lemma 8.1 this gives $C=1$, where $C$ is the supremum
of the exponents $c$ for which $g(n)>n^c$ infinitely often. The
manuscript cites Pomerance (1980), p. 84, for this formulation of
Erdős's conjecture. The result makes no assertion of attainment at $1$.

**Source.** OpenAI,
[[arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/_index|Weighted dilation graphs, smooth shifted primes and totient fibers]],
24 September 2026, p. 1 (`sections/00-introduction.tex`, lines 10–16).
Lemma 8.1 and the deduction are on pp. 65–66
(`sections/07-totient-conclusion.tex`, lines 10–90).

**Read status.** Proof verified for Theorem 1.1. The
[[../wiki/problems/arithmetic_functions/E0821/claims/evidence/verify/whole_claim/report|independent review]]
and
[[../wiki/problems/arithmetic_functions/E0821/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 UTC include the full written proof of Theorem 1.2,
the count in (8.1)–(8.2), strictness, finiteness and the upper exponent.
The outside analytic estimates were checked at statement and application
level.

## Proof

**Finiteness and upper bound.** If $p^a\parallel m$ with
$\varphi(m)=n$, then $p^{a-1}(p-1)$ divides $n$. Both the primes
and their exponents have finitely many possibilities. For each
$0<\theta<1$ all sufficiently large primes satisfy
$1-1/p\ge p^{-\theta}$. Bounding the contribution of the other primes
by a positive constant gives
$\varphi(m)\gg_\theta m^{1-\theta}$. Thus for every $\eta>0$, choosing
$\theta$ so $1/(1-\theta)\le1+\eta$ gives $g(n)\ll_\eta n^{1+\eta}$.
This rules out every fixed exponent above one (Lemma 8.1, p. 65).

**Large fibers.** Take $0<4\delta<\varepsilon<1$. By
[[arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/theorem_1_2|Theorem 1.2]]
at $x=X/5$, for all large $X$ there are $M>X^{1-\delta}$ primes
$p\le X$ whose predecessors have all their prime factors at most
$X^\delta$. Put $k=\lfloor X^{2\delta}\rfloor$. As $3\delta<1$,
we have $k\le M$. By unique factorization their $k$-element subsets
give distinct products $m$, numbering at least

$$
\binom Mk\ge(M/k)^k>X^{(1-3\delta)k}.
$$

The first inequality follows by bounding each factor
$(M-j)/(k-j)$ below by $M/k$. Each totient is a product of the
corresponding $p-1$. It is at most $X^k$ and uses at most $X^\delta$
possible primes, each to an exponent at most $k\log X/\log 2$.
Hence the number of possible values is at most

$$
(1+k\log X/\log 2)^{X^\delta}=X^{o(k)},
$$

since its logarithm is $O_\delta(X^\delta\log X)=o(k\log X)$.
Some $n\le X^k$ therefore has
$g(n)\ge X^{(1-3\delta-o(1))k}>n^{1-\varepsilon}$. This lower bound
tends to infinity, so finiteness forces the resulting $n$ to be
unbounded. Taking a smaller positive $\varepsilon$ also gives the
assertion for $\varepsilon\ge1$.

## Dependencies

Section 8 proves this argument of Erdős and Pomerance directly from
Theorem 1.2 and Lemma 8.1. Pomerance (1980), Theorem B, is credited
for the method.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0821/_index|Problem 821]]
  asks precisely for this strict inequality for each $\varepsilon>0$.
- The earlier exponents were $0.7039$ in
  [[arithmetic_functions/baker_1998_shifted_primes_without_large_prime_factors/_index|Baker and Harman, Corollary 1]]
  and $0.7156$ in
  [[arithmetic_functions/lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/_index|Lichtman, Corollary 1.3]].
  Both statements also give a sequence with
  $\log n_{i+1}/\log n_i\to1$. Theorem 1.1 concerns infinitely many
  values without a spacing conclusion.
- The
  [[../wiki/research/erdos_416/connections|Problem 416]]
  and [[../wiki/research/erdos_49/connections|Problem 49]]
  connections pages distinguish this use of many smooth predecessors
  from the counting arguments considered there.
