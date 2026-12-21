---
name: integer_sequences/begcdn_2026_asymptotic_upper_bound_erdos_suranyi_function/main
title: An asymptotic budget for positive intervals
desc: |
  States that for every positive epsilon a single integer budget at most
  (2 + epsilon)n works for every input of size n once n is large enough.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

For every $\varepsilon>0$ and all sufficiently large integers $n$ there
exists $k\in\mathbb N$ with $k\le(2+\varepsilon)n$ such that the following
holds. For every $n$-element set $A$ of integers at least two and every
integer $m\ge1$ there is a subset $B$ of the integers in $[m,m+\max A)$
with $|B|\le k$ and $\prod_{a\in A}a\mid\prod_{b\in B}b$.

**Source.**
[[integer_sequences/begcdn_2026_asymptotic_upper_bound_erdos_suranyi_function/_index|begcdn]],
[PrizeStatement.lean](https://github.com/begcdn/erdos-708/blob/bb2a4ae9851a5fb7dca7388cc872395f7dbbe42f/PrizeStatement.lean),
`Erdos708.PrizeStatement.main` and `SizeSuffices`.

**Proof pointer.** `AsymptoticCover.integral` uses `dense_integral` when
the interval length is at most a fixed multiple of $n$. For longer
intervals it uses `sparse` and `IntegralCover.reduce` to round a fractional
cover. The final theorem shifts the indices and takes
$k=\lfloor(2+\varepsilon)n\rfloor$.

**Read status.** Claims checked against the Lean statement and definition.
The two final proof steps were read for their structure only.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]], the asymptotic
  question after reflection of negative intervals and separate selection
  of zero in intervals containing it.
