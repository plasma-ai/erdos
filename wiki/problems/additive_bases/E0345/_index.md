---
name: problems/additive_bases/E0345
title: Problem 345
desc: |
  Howe, Huffman, Kohlmeyer and Kruer prove that the completeness
  threshold for sums of distinct positive powers decreases strictly
  from degree $k$ to $k+1$ for infinitely many $k$.
tags:
- Number theory
- Complete sequences
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:01:40Z
---

# Problem 345

[[problems/additive_bases/_index|..]]

[[problems/additive_bases/E0345/claims/_index|claims/]]: The 1 claim page of Problem 345, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $A\subseteq \mathbb{N}$ be a complete sequence, and define
the threshold of completeness $T(A)$ to be the least integer $m$ such that all
$n\geq m$ are in

$$
P(A) = \left\{\sum_{n\in B}n : B\subseteq A\textrm{ finite }\right\}
$$

(the existence of $T(A)$ is guaranteed by completeness).

Is it true that there are infinitely many $k$ such that $T(n^k)>T(n^{k+1})$?

**Status.** Yes. Howe, Huffman, Kohlmeyer and Kruer
[[problems/additive_bases/E0345/claims/2026_11_10_howe_et_al|prove infinitely many strict decreases]]
by comparing upper and lower bounds at different degrees.

**Source.** [erdosproblems.com/345](https://www.erdosproblems.com/345), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #345,
https://www.erdosproblems.com/345.

**References.**

- [ErGr80] Erdős, P. and Graham, R., Old and new problems and results in
  combinatorial number theory. Monographies de L'Enseignement Mathematique
  (1980).

**Formalization.** The authors' Lean theorem
[`Erdos345.erdos_345`](https://github.com/Ghuffy1/erdos345/blob/78012848fd02d20ffd2d2dec70fdc7408483f201/Erdos345/Conclusion.lean)
states the infinitude of strict drops between least thresholds.

## Current assessment

Write $T_k=T(k)=T(\{1^k,2^k,\ldots\})$. The empty sum gives $T_1=0$.
For $k\ge2$ the integer $2$ is missing, and $T_k$ is one more than the
largest missing integer. Every sum uses a finite set of distinct bases.

In
[[../library/additive_bases/howe_et_al_2026_infinitely_many_decreases_thresholds_sums_distinct_powers/theorem_1_1|Theorem 1.1]]
Howe, Huffman, Kohlmeyer and Kruer compare two estimates. Put
$L(x)=\log x/\log\log x$ for $x>e$. For arbitrarily large $j$ they
obtain $\log T_j\ge j\exp(9L(j)/20)$. For every prime $p$ with
$p-1\mid j-1$ one has $b^j\equiv b\pmod p$ even when $p\mid b$.
Taking the product of these primes gives a modulus for which sums
using only small bases miss a residue. Fan and Pollack's theorem
provides enough such primes for the lower bound.

In every sufficiently large dyadic interval the authors find a
degree $k$ with $\log T_k\le(1+o(1))k\exp(2L(k)/5)$. At these degrees
finite sums from disjoint groups of bases cover an interval long
enough to overlap its translate by the next power. Repeating this
extension covers a full tail.

Take the least power of two $Y\ge j$ and choose such a $k$ in
$[Y,2Y]$. Then $j\le k<4j$ and $L(k)=L(j)+o(1)$. Since
$9/20-2/5=1/20$, the lower bound at $j$ exceeds the upper bound at
$k$ for all sufficiently large such $j$. Thus $T_j>T_k$, forcing
$T_i>T_{i+1}$ somewhere in $[j,k)$. These indices $i$ are unbounded.

## Known Results

The powers-of-two congruence mechanism in the
[[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|Erdős–Graham completeness discussion]]
has the following explicit author-recorded consequence by Plasma AI.
For $t\ge2$, put $k=2^t$ and $q=4k$.
Every odd integer $b$ has $b^k\equiv1\pmod q$: start with
$b^2\equiv1\pmod8$ and square successively. Every even $b$ has
$b^k\equiv0\pmod q$, since $2^t\ge t+2$.

A sum of distinct $k$th powers congruent to $-1\pmod q$ must therefore
contain at least $q-1$ odd powers. Its size is at least
$S_k=\sum_{j=1}^{q-1}(2j-1)^k$. The positive integer $S_k-q$ has the same
residue and is smaller, so it is not representable. Consequently

$$
T(2^t)\ge
\sum_{j=1}^{2^{t+2}-1}(2j-1)^{2^t}-2^{t+2}+1\qquad(t\ge2).
$$

This lower bound alone gives no comparison with $T(2^t+1)$. The
infinitude theorem leaves the location of the decreases unspecified.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/howe_et_al_2026_infinitely_many_decreases_thresholds_sums_distinct_powers/_index|howe_et_al_2026_infinitely_many_decreases_thresholds_sums_distinct_powers]]
- [[../library/additive_bases/howe_et_al_2026_infinitely_many_decreases_thresholds_sums_distinct_powers/theorem_1_1|howe_et_al_2026_infinitely_many_decreases_thresholds_sums_distinct_powers / theorem_1_1]]
- [[../library/analysis/belov_1996_estimate_free_term_nonnegative_trigonometric_polynomial/_index|belov_1996_estimate_free_term_nonnegative_trigonometric_polynomial]]
- [[../library/analysis/belov_1996_estimate_free_term_nonnegative_trigonometric_polynomial/corollary_1|belov_1996_estimate_free_term_nonnegative_trigonometric_polynomial / corollary_1]]
- [[../library/integer_sequences/fan_2025_maximal_order_shifted_prime_divisor_function/_index|fan_2025_maximal_order_shifted_prime_divisor_function]]
- [[../library/integer_sequences/fan_2025_maximal_order_shifted_prime_divisor_function/theorem_1_1|fan_2025_maximal_order_shifted_prime_divisor_function / theorem_1_1]]

<!-- END problem library links -->
