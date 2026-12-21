---
name: unit_fractions/astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one
title: No positive limiting exponential rate for reciprocal subset sums near one
desc: |
  Astra claims that the negative logarithm of the minimum nonzero error in
  approximating one by a subset sum of $1,1/2,\ldots,1/N$, divided by $N$, has
  no finite positive limit.
license: unstated
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# No positive limiting exponential rate for reciprocal subset sums near one

[[unit_fractions/_index|..]]

[[unit_fractions/astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one/lemma_1|lemma_1]]: The preprint claims a height bound for sets of primes at which an integer
vector is proportional modulo the prime to a vector from a fixed finite set.

[[unit_fractions/astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one/theorem_1|theorem_1]]: The preprint rules out a positive finite limit for $-\log\delta(N)/N$ as its
main claim.

***

*No positive limiting exponential rate for reciprocal subset sums near
one*,
[preprint](https://github.com/BarkaszPeter/erdos-311-reciprocal-subset-sums/blob/dd85cc9aa52f145de0e5efd5ffa2861b935c76a7/paper/erdos-311-reciprocal-subset-sums.pdf),
18 December 2026, 5 pages, with a
[Lean development](https://github.com/BarkaszPeter/erdos-311-reciprocal-subset-sums).
The paper has no byline. Its contributor statement (p. 5) and the
repository's `PROVENANCE.md` credit Astra with the argument, exposition
and formalization, and the account `BarkaszPeter` with research direction.

**Terms.** No license for the work as a whole was found in the paper or
repository root on 2026-12-20. The Apache 2.0 notice at line 364 of
`Solution.lean` accompanies an adaptation from Mathlib. No file of this
source is held.

**Digest.** The argument specializes a logarithmic determinant estimate
to derive
[[unit_fractions/astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one/lemma_1|a height bound for integer vectors]].
Clearing denominators of the approximation errors puts the numerators on
a grid to which the bound applies. This limits the number of distinct
large values of the negative logarithm of the error, giving the proposed
[[unit_fractions/astra_2026_no_positive_limiting_exponential_rate_reciprocal_subset_sums_near_one/theorem_1|negative answer]].

**Read status.** Claims checked. The two printed statements, selected
steps of Sections 2–5 and the corresponding Lean declarations were read.
No proof was verified.

**Bears on.**

- [[../wiki/problems/unit_fractions/E0311/_index|Problem 311]] asks for a
  limiting rate strictly between zero and one.
