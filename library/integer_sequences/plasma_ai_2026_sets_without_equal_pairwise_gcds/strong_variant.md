---
name: integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/strong_variant
title: The exponential growth rate of Erdős's stronger variant
desc: |
  For sets of integers with exactly k prime factors counted with multiplicity
  and no r members of common pairwise gcd d with quotients coprime to d, the
  largest size H_r(k) is at most (1 + b_r)^k, and its k-th root tends to
  1 + b_r; stated and proved in the separate Lean formalization.
created: 2026-12-02T23:16:00Z
updated: 2026-12-03T06:58:25Z
---

***

## Statement

Fix $r\ge3$, and let $b_r$ be the sunflower constant of the
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/growth_rate|growth-rate page]].

**The variant.** Call a finite set $A$ of positive integers admissible for $k$
if every $a\in A$ has exactly $k$ prime factors counted with multiplicity, and
no $r$-element subset $S$ of $A$ has a positive integer $d$ such that
$\gcd(a,b)=d$ for all distinct $a,b\in S$ and $\gcd(a/d,d)=1$ for every
$a\in S$. $H_r(k)$ is the largest size of a set admissible for $k$.

**Theorem.**

1. There is $c_r>0$ such that every set admissible for $k$ has at most $c_r^k$
   elements, for every $k$.
2. $H_r(k)^{1/k}\to1+b_r$ as $k\to\infty$.
3. $H_r(k)\le(1+b_r)^k$ for every $k\ge0$.

Item 3 gives item 1 with $c_r=1+b_r$, and item 2 shows that no smaller base
serves in item 3.

**Source.** The separate formalization identified on the
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/_index|source card]]:
`Solution.lean` exports `Erdos535.erdos_535.variants.sunflower_strong` (item
1), `Erdos535.erdos_535_strong_sharp` (item 2) and
`Erdos535.erdos_535_strong_explicit` (item 3). In `Challenge.lean` the two
conditions are `AllBigOmega` and `NoConstantPairwiseGcdCoprimeSubsets`, copied
with the statement of item 1 from the formal-conjectures file for the problem;
`strongExtremal r k` is a supremum of the attainable sizes, a maximum once
item 1 holds. At $k=0$ the root in item 2 is $x^{1/0}=1$ under Lean's
conventions, which does not affect the limit, and item 3 holds there too.

**Whose result.** The variant is the stronger conjecture of Erdős's 1973
survey, display (4.3), with prime factors counted with multiplicity. The
source's README says that item 1 is also proved in Kitamura's earlier public
Lean file, with a base that is the square of a sunflower base, and that items
2 and 3 are Plasma AI's. The source card gives the account in full.

**Proof pointer.** `Erdos535/Strong.lean`, `StrongWeights.lean`,
`StrongWeighted.lean`, `StrongProduct.lean` and `StrongSharp.lean` prove the
upper bound: one exponent per prime is fixed at random, the surviving supports
are counted by size, and products on disjoint sets of primes remove the
polynomial loss. `CompositionCount.lean`, `StrongLower.lean`,
`StrongLowerAnalysis.lean` and `StrongLowerEnvelope.lean` prove the lower
bound, from the largest binomial term in distributing the total exponent $k$
over a sunflower-free family of supports, and `StrongLimit.lean` the limit.
Sections 4 and 5 of the project's `blueprint/proof.md` describe the steps.

**Read depth.** Claims checked: the three target statements and the
definitions they use were read clause by clause in `Challenge.lean` on
2026-12-02 against the Statement above. The proofs were not read line by line.
The
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/comparator_record|mechanical record]]
gives Comparator's acceptance of the targets, with the three standard axioms,
and the build of the pinned tree. The
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/statement_fidelity/grade|separate grade]]
passed the statement review on 2026-12-03. Together they support acceptance of
this external result, with no numerical tier.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0535/_index|Problem 535]]: the stronger
  conjecture that Erdős's 1973 survey says implies the conjectured upper
  bound, with its exact exponential growth rate. The problem's own question is
  about $f_r(N)$; this variant is auxiliary to it.
