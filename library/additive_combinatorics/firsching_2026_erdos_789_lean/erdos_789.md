---
name: additive_combinatorics/firsching_2026_erdos_789_lean/erdos_789
title: Korsky's lower bound for admissible subsets
desc: |
  For all sufficiently large $n$, each set of $n$ integers has an admissible
  subset of size at least a positive constant times $\sqrt{n\log\log n/\log n}$.
created: 2026-12-22T04:37:10Z
updated: 2026-12-22T04:37:10Z
---

***

**Statement.** Call a finite set $B\subseteq\mathbb Z$ admissible if for
every pair of nonempty subsets $T,S\subseteq B$,

$$
\sum_{a\in T}a=\sum_{b\in S}b\quad\Longrightarrow\quad |T|=|S|.
$$

The sets may overlap. Each element occurs at most once in each sum.
For $n\in\mathbb N$, let $h(n)$ be the greatest nonnegative integer $m$
such that every set $A$ of $n$ integers contains an admissible subset
$B\subseteq A$ of size at least $m$. There is a real constant $c>0$
such that for all sufficiently large $n$,

$$
h(n)\ge c\sqrt{\frac{n\log\log n}{\log n}}.
$$

**Source.** The [[additive_combinatorics/firsching_2026_erdos_789_lean/_index|Firsching development]],
`FormalConjectures/ErdosProblems/789.lean`, lines 56–58 and 62–63,
defines `Erdos789.IsSubsetSumSeparatingCard` and
`Erdos789.subsetSumThreshold`. The latter takes the supremum in the natural
numbers of the guaranteed sizes. This set contains zero and is bounded by
$n$. Lines 907–909 state
`Erdos789.erdos_789.variants.sqrt_loglog_div_log_isBigO`, with the
square root on the left of the big-O relation. The logarithms are natural.

**Bears on.** This is the lower bound in
[[../wiki/problems/additive_combinatorics/E0789/claims/2026_09_12_korsky|Korsky's claim]]
for [[../wiki/problems/additive_combinatorics/E0789/_index|Problem 789]].
Straus's upper bound is a separate result. The order of growth remains
undetermined by these two bounds.
