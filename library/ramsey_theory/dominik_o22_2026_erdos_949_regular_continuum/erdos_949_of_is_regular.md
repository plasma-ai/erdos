---
name: ramsey_theory/dominik_o22_2026_erdos_949_regular_continuum/erdos_949_of_is_regular
title: Erdos949Regular.erdos_949_of_isRegular
desc: |
  Claims that if the continuum is regular and $S$ is sum-free then
  some $A$ of size continuum misses $S$ together with all sums from $A$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** In
[[ramsey_theory/dominik_o22_2026_erdos_949_regular_continuum/_index|Dominik-O22's Lean development]],
`Erdos949Regular.lean`, lines 514–525 of the 30 November 2026 version,
suppose $\mathfrak c$ is regular. For every $S\subseteq\mathbb R$ with
$a+b\notin S$ whenever $a,b\in S$, the theorem claims that there is a set
$A\subseteq\mathbb R\setminus S$ of size $\mathfrak c$ with
$A+A\subseteq\mathbb R\setminus S$. Neither sum requires distinct terms.

**Proof pointer.** The proof specializes `no_counterexample` to the
rational vector space $\mathbb R$. If every avoiding set were small,
the argument would give $f\in S$ with $4f,6f,10f\in S$, contradicting
sum-freeness. The continuum hypothesis gives the required regularity
since $\aleph_1$ is regular.

**Read status.** Claims checked. The definitions of sum-free and avoiding
sets, the theorem and its final steps were read on 2026-12-20. The proof
was not verified or built.
