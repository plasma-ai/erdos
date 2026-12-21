---
name: unit_fractions/astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one/lemma_1
title: Lemma 1
desc: |
  The preprint claims a height bound for sets of primes at which an integer
  vector is proportional modulo the prime to a vector from a fixed finite set.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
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
choices of coordinates yield the prime sum.

**Read status.** Claims checked. The printed hypotheses, inequality
and specialization were compared with the Lean statement and the steps at
`height_of_sharp`. The proof was not verified.

**Bears on.**

- [[../wiki/problems/unit_fractions/E0311/_index|Problem 311]]
  uses labels for numerators after clearing denominators.
