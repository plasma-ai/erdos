---
name: additive_bases/iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases/theorem_1
title: "Theorem 1 on bounding the restricted order by the ordinary order"
desc: |
  Iqbal claims a single function of the ordinary order bounding the
  restricted order of every basis for which it is finite.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.** Rahim Iqbal,
[[additive_bases/iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases/_index|Uniform Bounds on the Restricted Order of Asymptotic Additive Bases]],
`paper.tex`, Theorem 1 in Section 1, proof in Section 4.
`Erdos338/Main.lean`, lines 32–35, `erdos_338.variants.bounded_by_order`.

**Statement.** Iqbal claims there is a function $f:\mathbb N\to\mathbb N$
with the following property for all $h\in\mathbb N$ and
$A\subseteq\mathbb Z_{\ge0}$. Suppose every sufficiently large integer is
a sum of at most $h$ members of $A$ with repetitions allowed. If some
finite bound on the number of distinct summands suffices for all large
integers, then every sufficiently large integer is a sum of at most $f(h)$
distinct members of $A$.

**Proof.** Write $R_h(A)$ for sums of at most $h$ distinct elements.
Section 2 counts multisets by their supports and the elements left over to
obtain lower density at least $2^{-h}$ for $R_h(A)$. Section 3 uses finite
Kneser and disjoint representations to get a bound $H(h)$ for the number
of summands needed modulo any positive integer. Section 4 obtains a
progression of sums of at most $K(h,b)$ distinct elements surviving any
$b$ deletions, by a density form of Kneser's theorem. The proposed bound is
$f(0)=0$, $f(1)=1$ and $f(h)=K(h,H(h))+H(h)$ for $h\ge2$, reserving the
residue representatives before representing the remainder. The Lean proof
applies `bounded_by_order_of_kneser` to `kneser_infinite_ap`.

**Read status.** Claims checked. Read the statement, the support argument,
the local and progression estimates and the final assembly, with the Lean
definitions and theorem. No proof verification or replay here.

## Bears on

- [[../wiki/problems/additive_bases/E0338/_index|Problem 338]] asks for
  existence of such a bound in its second question.
