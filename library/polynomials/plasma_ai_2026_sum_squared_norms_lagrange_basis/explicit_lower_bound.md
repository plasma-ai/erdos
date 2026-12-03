---
name: polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/explicit_lower_bound
title: An explicit lower bound for the interpolation integral of every node set
desc: |
  For every set of n >= 1 distinct nodes in [-1, 1], the integral of the sum of
  squared Lagrange basis polynomials is at least 2 - 807/n; stated and proved
  in the separate Lean formalization.
created: 2026-12-02T22:56:00Z
updated: 2026-12-02T23:36:59Z
---

***

## Statement

Let $n\ge1$, let $x_1,\ldots,x_n\in[-1,1]$ be distinct, let $l_k$ be their
Lagrange basis polynomials and let $I(x)=\int_{-1}^1\sum_k l_k(t)^2\,dt$. Then

$$
I(x)\ge2-\frac{807}{n}.
$$

The bound holds for each node set, with no largeness condition on $n$. It is a
supporting estimate for the
[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/sharp_asymptotic|sharp asymptotic]]
and is not sharp.

**Source.** The separate formalization identified on the
[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/_index|source card]]:
`Solution.lean` exports `Erdos1131.lagrangeIntegral_explicit_lower_bound`, with
the hypotheses $1\le n$ and $x\in$ `nodeSets n` and the definitions of
`Challenge.lean` that the sharp asymptotic's page describes. The source's
README says that Kaiwen Jin's manuscript gives a stronger explicit bound for
$n\ge2$ at its Eq. (2.1); that equation was not opened here.

**Proof pointer.** `Erdos1131/LowerBound/` proves $n(2-I)\le807$ for every node
set from reproduction identities for Chebyshev and sine kernels, a kernel
bound, power sums of the node angles and endpoint counts;
`Erdos1131/LowerBound/ExplicitBound.lean` states the result.

**Read depth.** Claims checked: the target statement was read clause by clause
in `Challenge.lean` on 2026-12-02 against the Statement above. The proof was not
read line by line. The
[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/replay_receipt|mechanical receipt]]
records the build, Comparator, the empty-environment kernel replay and the
standard-axiom closure. The
[[polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/statement_fidelity/grade|separate grade]]
passed the statement review on 2026-12-02. Together they support acceptance of
this external result, with no numerical tier.

**Bears on.**

- [[../wiki/problems/polynomials/E1131/_index|Problem 1131]]: a lower bound
  $\min I\ge2-807/n$ for every $n\ge1$, which improves the order of the 1994
  bound $2-O((\log n)^2/n)$ and is weaker than the sharp asymptotic.
