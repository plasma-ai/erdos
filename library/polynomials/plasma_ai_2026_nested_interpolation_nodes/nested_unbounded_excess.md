---
name: polynomials/plasma_ai_2026_nested_interpolation_nodes/nested_unbounded_excess
title: Unbounded excess of the Lebesgue function for nested nodes
desc: |
  For the prefixes of every sequence of distinct nodes in [-1, 1], the excess
  of the Lebesgue function over (2/pi) log n is unbounded above at every point
  of a comeager subset of (-1, 1); stated and proved in the separate Lean
  formalization.
created: 2026-12-02T23:06:00Z
updated: 2026-12-02T23:39:55Z
---

***

## Statement

Let $x_1,x_2,\ldots$ be a sequence of distinct points of $[-1,1]$. For each
$n$ let $l_k$, $k\le n$, be the Lagrange basis polynomials of
$x_1,\ldots,x_n$, and let $L_n(x)=\sum_{k\le n}\lvert l_k(x)\rvert$. Then the
set of points $x\in(-1,1)$ such that

$$
\text{for every real } M \text{ and every } N \text{ there is } n\ge N
\text{ with } L_n(x)-\frac2\pi\log n>M
$$

is comeager in $(-1,1)$: it contains a countable intersection of dense open
subsets of $(-1,1)$. The displayed condition says that
$\limsup_n\bigl(L_n(x)-\frac2\pi\log n\bigr)=+\infty$.

Since $(-1,1)$ is a Baire space, a comeager subset of it is dense, and so not
empty. Taking $M=0$: for every such sequence there is $x\in(-1,1)$ with
$L_n(x)>\frac2\pi\log n$ for infinitely many $n$. That consequence is drawn
here from the statement; the source states it in its documentation and derives
it in its own `scripts/StatementCheck.lean`.

**Source.** The separate formalization identified on the
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/_index|source card]]:
`Solution.lean` exports `Erdos1132.nested_unbounded_excess`. In
`Challenge.lean` the sequence is a map $\mathbb N\to\mathbb R$, injective, with
values in $[-1,1]$, indexed from $0$, so that row $n$ consists of the terms of
index $0,\ldots,n-1$; `lebesgue` sums the absolute values of Mathlib's
`Lagrange.basis` polynomials at a point; and the comeager set is taken in the
subtype $(-1,1)$ with its subspace topology (`residual (Set.Ioo (-1) 1)`). For
$n=0$ the sum is empty and Lean's `Real.log 0` is $0$; these values affect no
tail.

**Proof pointer.** `Erdos1132/NestedProof.lean` rules out an eventual bound
$L_n(x)\le\frac2\pi\log n+C$ on an interior interval, from the gap statistics
of `Erdos1132/GapStatistics.lean`, the density comparison of
`Erdos1132/NestedDensity.lean` and the insertion count of
`Erdos1132/NestedGapObstruction.lean`; `Erdos1132/Category.lean` gives the
Baire category step, and `Erdos1132/FinalAssembly.lean` combines them. The
local estimates come from the vendored library, as the source card records.
The project's `blueprint/nested_nodes.md` and its companion paper give a
parallel written proof.

**Read depth.** Claims checked: the target statement and the definition it uses
were read clause by clause in `Challenge.lean` on 2026-12-02 against the
Statement above. The proof was not read line by line. The
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/replay_receipt|mechanical receipt]]
records the build, Comparator, the empty-environment kernel replay and the
standard-axiom closure. The
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/grade|separate grade]]
passed the statement review on 2026-12-02. Together they support acceptance of
this external result, with no numerical tier. The written proofs are accepted by
no check here.

**Bears on.**

- [[../wiki/problems/polynomials/E1132/_index|Problem 1132]]: answers the
  first question yes, with the absolute constant $0$, for every sequence. It
  says nothing about almost every $x$, since a comeager set can have measure
  zero, and nothing about arrays whose rows are not nested.
