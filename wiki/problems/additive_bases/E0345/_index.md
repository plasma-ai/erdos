---
name: problems/additive_bases/E0345
title: Problem 345
desc: |
  Asks whether infinitely many $k$ make the completeness threshold of the $k$th
  powers larger than that of the $(k+1)$th powers, $T(n^k)>T(n^{k+1})$.
tags:
- Number theory
- Complete sequences
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:33:13Z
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

**Status.** Howe, Huffman, Kohlmeyer and Kruer
[[problems/additive_bases/E0345/claims/2026_11_10_howe_et_al|claim infinitely many strict decreases]]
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

Write $T(k)=T(\{1^k,2^k,\ldots\})$. In
[[../library/additive_bases/howe_et_al_2026_infinitely_many_decreases_thresholds_sums_distinct_powers/theorem_1_1|Theorem 1.1]]
Howe, Huffman, Kohlmeyer and Kruer claim that for arbitrarily large $j$,
some $k$ with $j\le k<4j$ satisfies $T(k)<T(j)$. This forces a decrease at
one of the intervening steps. Their lower bound uses primes $p$ with
$p-1\mid j-1$, so $b^j\equiv b\pmod p$ for every integer $b$. Their upper
bound uses intervals of subset sums at selected degrees in each sufficiently
large dyadic interval.

This assessment covers the manuscript, the prize submission and the Lean
statement as of 20 December 2026. It includes no independent proof check,
Lean replay or comprehensive literature search.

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

This lower bound alone gives no comparison with $T(2^t+1)$. The claimed
infinitude theorem leaves the location of the decreases unspecified.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/howe_et_al_2026_infinitely_many_decreases_thresholds_sums_distinct_powers/_index|howe_et_al_2026_infinitely_many_decreases_thresholds_sums_distinct_powers]]
- [[../library/additive_bases/howe_et_al_2026_infinitely_many_decreases_thresholds_sums_distinct_powers/theorem_1_1|howe_et_al_2026_infinitely_many_decreases_thresholds_sums_distinct_powers / theorem_1_1]]

<!-- END problem library links -->
