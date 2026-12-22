---
name: distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/theorem_2
title: Theorem 2 on distance multiplicity in every subset
desc: |
  One $n$-point planar set has a distance of ordered multiplicity
  at least $b m^2/n^{1-\delta}$ in every subset of size $m\ge2$,
  for absolute $b,\delta>0$.
created: 2026-12-22T04:30:25Z
updated: 2026-12-22T04:30:25Z
---

***

**Source.** Lee, Pohoata and Zhu,
[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/_index|The Minkowski grid has robustly many repeated distances]],
arXiv v1, definition on p. 1, Theorem 2 on p. 2, proof on pp. 5–7.

**Statement.** Write $\mu(A)$ for the largest number of ordered pairs
of distinct points of $A$ at a single positive Euclidean distance.
There are constants $b>0$ and $0<\delta<1$ such that for every integer
$n\ge1$ there is a set $P\subset\mathbb R^2$ of size $n$ satisfying

$$
\mu(A)\ge b\,\frac{|A|^2}{n^{1-\delta}}
\qquad(A\subseteq P,\ |A|\ge2).
$$

The distance can vary with $A$. On a two-point set its multiplicity
is two.

**Proof.** Take the common root discriminant bound $D$ of
[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/proposition_4|Proposition 4]].
Fix enough of the split primes $p_i$ that
$\prod_i(2p_i/(p_i+1))\ge68D$. Put $Q=\prod_i p_i$ and $C=100Q^2$.
For $n\ge C$ choose the power of two $d$ with $C^d\le n<C^{2d}$.
With $X=n^{1/(2d)}\sqrt D$, the box in the degree $d$ field has
at least $\sqrt n$ elements by
[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/lemma_5|Lemma 5]].
Take any $n$ points in the square of this box and apply the same
real embedding to both coordinates.

Set $u=\log 5/\log C$, $v=\log 2/(2\log C)$ and $\delta=\min(2u,v)$.
For $m=|A|\ge n^{1/2-u}$ one has $m\ge(2Q)^d\ge2Q^d$, so
[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/lemma_6|Lemma 6]]
gives $\mu(A)\ge m^2\,2^d/n>m^2/n^{1-\delta}$. The strict step
uses $n<C^{2d}$. For $2\le m<n^{1/2-u}$ the lower bound with $b=1$
is less than one. For $1\le n<C$ any $n$ points suffice with
$b=C^{-(1+\delta)}$, which works in both ranges.

**Bears on.** The matching argument in
[[distance_problems/lee_pohoata_zhu_2026_minkowski_grid_robustly_many_repeated_distances/corollary_3|Corollary 3(2)]]
gives the planar bound for
[[../wiki/problems/distance_problems/E1207/_index|Problem 1207]].

**Read status.** Proof verified in the
[[../wiki/problems/distance_problems/E1207/claims/evidence/verify/whole_claim/report|independent report]]
and [[../wiki/problems/distance_problems/E1207/claims/evidence/verify/whole_claim/grade|grade]].
The construction selects an $n$-point subset of the grid on p. 7.
It needs no restriction on $n$ to values attained by the whole grid.
