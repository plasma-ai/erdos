---
name: problems/distance_problems/E0956
title: Problem 956
desc: |
  Asks for the largest number $h(n)$ of unit distances among $n$ disjoint
  translates of a compact convex set, in particular whether $h(n)>n^{1+c}$ for
  some $c>0$.
tags:
- Geometry
- Distances
- Convexity
status: claimed
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T15:17:39Z
---

# Problem 956

[[problems/distance_problems/_index|..]]

[[problems/distance_problems/E0956/claims/_index|claims/]]: The 3 claim pages of Problem 956, one per claimant's result; the problem's standing derives from them.

***

**Statement.** If $C,D\subseteq \mathbb{R}^2$ then the distance between $C$ and
$D$ is defined by

$$
\delta(C,D)=\inf_{\substack{c\in C\\ d\in D}}\| c-d\|.
$$

Let $h(n)$ be the maximal number of unit distances between disjoint convex
translates. That is, the maximal $m$ such that there is a compact convex set
$C\subset \mathbb{R}^2$ and a set $X$ of size $n$ such that all $(C+x)_{x\in X}$
are disjoint and there are $m$ pairs $x_1,x_2\in X$ such that

$$
\delta(C+x_1,C+x_2)=1.
$$

Determine $h(n)$ - in particular, prove that there exists a constant $c>0$ such
that $h(n)>n^{1+c}$ for all large $n$.

**Status.** $h(n)=\Theta(n^{4/3})$. Erdős and Pach proved the upper bound.
Valtr announced the matching order in 2005. The construction in
[[problems/distance_problems/E0956/claims/2026_04_27_chojecki|Chojecki's note]]
gives the lower bound for all sufficiently large $n$. Thus $h(n)>n^{1+c}$
eventually for every fixed $0<c<1/3$. This answers the power-growth
question. It is unclear whether "Determine $h(n)$" asks for the order
of growth alone or for the exact maximum at each $n$, which remains open.

**Source.** [erdosproblems.com/956](https://www.erdosproblems.com/956), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #956,
https://www.erdosproblems.com/956.

**References.**

- [ErPa90] Erdős, P. and Pach, J., Variations on the theme of repeated
  distances. Combinatorica (1990), 261-269.

**Formalization.** The formal-conjectures catalog has no statement file for
the problem. Two Lean developments of lower bounds are linked from
[[problems/distance_problems/E0956/claims/2026_04_27_chojecki|Chojecki's claim page]];
neither has been built here.

## Current assessment

[[problems/distance_problems/E0956/claims/1990_09_01_erdos_pach|Erdős and Pach's upper bound]]
is uniform over the compact convex set $C$, which may vary with $n$.
[[problems/distance_problems/E0956/claims/2006_03_31_valtr|Valtr's Oberwolfach abstract]]
announced that the bound is sharp even for centrally symmetric $C$.
The abstract gives no construction.

The note posted by Przemek Chojecki credits Valtr for the grid. The key
is to make $D=C-C$ so small that no two grid points differ by a nonzero
vector in $D$, while a whole parabolic arc lies at distance one from $D$.
These two conditions ensure disjointness and give many unit distances
between translates. In
[[problems/distance_problems/E0956/claims/2026_04_27_chojecki|Plasma AI's reconstruction]],
$8m^3$ translates give at least $m^4$ unordered unit pairs. Adding distant
translates gives $h(n)\ge n^{4/3}/256$ for every $n\ge64$.

Taking $C$ to be a single point also bounds $h(n)$ below by the maximum
number of unit distances among $n$ planar points, as erdosproblems.com
remarks. The
[[problems/distance_problems/E0090/claims/2026_05_20_openai|lower bound for Problem 90]]
thus gives $h(n)\ge n^{1+\delta}$ for some fixed $\delta>0$ and infinitely
many $n$. The construction with a convex body covers every large $n$.
