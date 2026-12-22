---
name: unit_fractions/astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one/lemma_1
title: Lemma 1
desc: |
  A height bound controls primes at which the minors of an integer
  vector and a label from a fixed finite set vanish modulo the prime.
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T05:43:51Z
---

***

**Source.**
[[unit_fractions/astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one/_index|No positive limiting exponential rate]],
Lemma 1, p. 2. See also `RationalHeightBound`, `Solution.lean`, line 508.

**Statement.** Let $t\ge3$ be an integer and $T\subset\mathbb Z$ finite.
There are a nonzero polynomial $P\in\mathbb Z[X_1,\ldots,X_t]$ and
a real constant $C$ with the following property. Take
$x\in(\mathbb Z\setminus\{0\})^t$ with $P(x)\ne0$ and
$H\ge\max_i\log|x_i|$. Let $S$ be a finite set of primes such that for
each $p\in S$ some $v\in T^t\setminus\{0\}$ satisfies
$p\mid x_iv_j-x_jv_i$ for every $i,j$. Neither vector need be primitive.
Then

$$
(t-2)\sum_{p\in S}\log p\le(t+1)H+C.
$$

**Proof.** Section 2 uses
[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_311_tower_condition_5|the logarithmic determinant inequality]]
over $\mathbb Q$ with auxiliary coordinates $aX_j-bX_k$ for distinct
$j,k$, $a\in T\setminus\{0\}$ and $b\in T$. The polynomial $P$ collects
the exceptional polynomials and these linear forms. Place-dependent
choices of coordinates yield the prime sum. For a label $v$ at $p$
choose $k$ with $v_k\ne0$ as an integer. Select $x_k$ and
$Y_j=v_kx_j-v_jx_k$ for $j\ne k$. Off $P=0$ the determinant is
$v_k^{t-1}/(x_k\prod_{j\ne k}Y_j)\ne0$. The $t-1$ values $Y_j$ are
divisible by $p$, and there is just one nonunit charge at $p$.
With $Q_T=\prod_{a\in T\setminus\{0\}}|a|$, the contribution is at least

$$
\big(t-2-(t-1)\operatorname{ord}_p Q_T\big)\log p.
$$

The correction matters even when the whole label vanishes modulo $p$.
It costs at most $(t-1)\log Q_T$ in total. Using only base coordinates
elsewhere gives nonnegative terms at the remaining primes and at least
$-tH$ at infinity. With $2^\beta$ large enough for the graph and
$t\le2^\beta$, the external upper bound is at most $H+E$. Thus one
can take $C=E+(t-1)\log Q_T$.

**Read status.** Proof verified for the written implication in
[Section 2](https://github.com/BarkaszPeter/erdos-311-reciprocal-subset-sums/blob/dd85cc9aa52f145de0e5efd5ffa2861b935c76a7/paper/reciprocal-gap.md#L27-L60).
The [[../wiki/problems/unit_fractions/E0311/claims/evidence/verify/rational_specialization/report|review]]
and [[../wiki/problems/unit_fractions/E0311/claims/evidence/verify/rational_specialization/grade|grade]]
of 22 December 2026 check the rational interpretation and deduction.
The external theorem and Mathlib results are used at statement depth.
Their internal proofs and the formalization of this lemma are outside
the review.

**Bears on.**

- [[../wiki/problems/unit_fractions/E0311/_index|Problem 311]]
  uses labels for numerators after clearing denominators.
