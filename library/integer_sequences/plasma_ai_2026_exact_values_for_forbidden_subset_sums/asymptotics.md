---
name: integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/asymptotics
title: The leading term and square-root correction for forbidden subset sums
desc: |
  The linear term and square-root correction leave a bounded error,
  and the normalized maximum has no limit for $0<c<1$.
created: 2026-12-17T09:35:54Z
updated: 2026-12-21T18:55:27Z
---

***

## Statement

Let $f_c(n)$ be the maximum number of distinct positive integers through
$\lfloor cn\rfloor$ with no subset summing to $n$. Fix a real $c>0$.
For $0<s\le1/2$ and natural $n$ define $H_s(n)$ as the supremum of
the union of these three sets of numbers.

- For every positive integer $k$, take
  $\sum_{j=1}^k\max(0,\min(s,j/k)-j/(k+1))$.
- For every prime $p$ not dividing $n$, take
  $\frac1p\sum_{j=0}^{p-1}\max(0,s-j/(p-1))$.
- For every prime $p$ and integer $e\ge2$ with $p^e\nmid n$, take $s/p^e$.

Set
$$
L_c(n)=\begin{cases}
 H_c(n)&0<c\le1/2,\\
 c-1/2+H_{1-c}(n)&1/2<c<1,\\
 c-1/2&c\ge1.
\end{cases}
$$
Put $k=\lfloor1/c\rfloor$. If $c<1/2$ and $L_c(n)=c-1/(k+1)$,
put $R_c(n)=\sqrt{2(1-kc)n}$. Otherwise put $R_c(n)=0$.

1. For every real $\varepsilon>0$ there is a positive integer $N$ such
   that $|f_c(n)/n-L_c(n)|\le\varepsilon$ for every integer $n\ge N$.
2. There are a real $C$ and a positive integer $N$ such that
   $|f_c(n)-nL_c(n)-R_c(n)|\le C$ for every integer $n\ge N$.
3. For $0<c<1$ the sequence $f_c(n)/n$ has no real limit as
   $n\to\infty$.

## Proof and scope

Theorem 1.2 on page 1 of the paper includes the square-root correction. At
$c=3/4$ Cambie suggested adjoining a short initial interval for a gain
of order $\sqrt n$. Theorem 2 of Cinna Davis's project includes a
triangular correction in its interval candidate near each $1/k$ for
$k\ge2$.

Henriksson claimed a leading term given by a supremum of periodic
functions. Zhuang, Li, Cai and Yang stated the explicit leading
coefficient. The prime and prime-power scores cover their least-nondivisor
term. A prime score already includes $s/p$, and its last summand is zero.
Principia Math, Beyer de Ryke and Matijasevick claimed the nonconvergence
result.

The paper also derives periodicity from the library lemma
`leadingCoefficient_gcd`. Periodicity is outside the 14 targets.

The targets in `Erdos361` are `leading_term`, `square_root_bound` and
`maximumSizeReal_no_limit`. The construction densities give lower bounds.
The proof bounds the corresponding limiting profiles from above. In the
[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/exact_counts|arithmetic counts]],
a short initial interval can contribute a term of order $\sqrt n$ even
when its construction only ties for the leading coefficient. At an
exact reciprocal, $kc=1$ and the root vanishes. The bound is for a fixed
cutoff. It gives no uniform constant across cutoffs.

**Read status.** Claims checked. The statements and definitions were
read against the held source. See the graded
[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/statement_fidelity/_index|statement review]].
The [[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/replay_receipt|replay receipt]]
records the Comparator check and kernel replay of the Lean targets.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0361/_index|Problem 361]]: the leading coefficient, error and nonconvergence.
