---
name: discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/lemma_1
title: "Lemma 1 (p. 6): the 29-vertex snail graph has geometric fractional chromatic number above 4.0007"
desc: |
  The unit-distance graph G_29, the 27-vertex configuration of Matolcsi,
  Ruzsa, Varga and Zsámboki with two added points, has geometric fractional
  chromatic number greater than 4.0007, certified by a rational dual solution
  of a linear program.
created: 2026-10-08T15:47:00Z
updated: 2026-12-22T04:15:29Z
---

***

**Source.** Lemma 1, p. 6, of Ákos Dúcz and Dániel Varga, *A unit-distance graph in the plane with
independence ratio below 1/4*, arXiv:2606.28157v1 (26 June 2026), the version
named on the [[discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/_index|source card]]. A preprint.

**Read depth.** Proof verified for Lemma 1. The statement, definitions
(p. 4), coordinates (p. 5) and certificate description (p. 6) were read
on the print. The
[[discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/evidence/verify/quarter/report|independent review]]
of 22 December 2026 checked the supplied passages and verified the
numerical certificate in two ways. The
[[discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/evidence/verify/quarter/grade|grade]]
accepts the **refutation-failed** verdict for this lemma and calculation.

## Statement

Setting (p. 4). A fractional coloring of a graph $G$ is a nonnegative weight
$\gamma$ on its independent sets giving every vertex total weight at least
$1$; write $\overline\gamma(S)$ for the total weight of the independent sets
containing $S\subseteq V(G)$. The coloring is geometric when
$\overline\gamma(S)=\overline\gamma(S')$ for all $S,S'\subseteq V(G)$ that are
isometric as subsets of the plane, and $\chi_{gf}(G)$ is the least total weight
of a geometric fractional coloring. Always $\chi_f(G)\le\chi_{gf}(G)$.

Setting (p. 5). With $\omega_1=1/2+i\sqrt3/2$ and
$\omega_3=5/6+i\sqrt{11}/6$, the configuration $G_{27}$ lies in the Moser
lattice $\{a+b\omega_1+c\omega_3+d\omega_1\omega_3:a,b,c,d\in\mathbb Z\}$, and
$G_{29}$ is the unit-distance graph on $V(G_{27})\cup\{p,q\}$, where

$$
p=3+\tfrac{17}{8}\omega_1-\tfrac78\omega_3+2\omega_1\omega_3
+\sqrt5\left(-\tfrac14+\tfrac18\omega_1-\tfrac18\omega_3+\tfrac14\omega_1\omega_3\right),
$$

$$
q=\tfrac{11}{4}+\tfrac{13}{8}\omega_1-\tfrac18\omega_3+2\omega_1\omega_3
+\tfrac{\eta}{8}\left(-\omega_1+\omega_3+\omega_1\omega_3\right),
\qquad
\eta=i\sqrt{\tfrac{415+79\sqrt{33}}{8}}.
$$

Both $p$ and $q$ have degree $1$, each adjacent only to the vertex $v_3$ (p. 6).

**Lemma 1** (p. 6). $\chi_{gf}(G_{29})>4.0007$.

## Certificate

A computer certificate: a rational feasible solution of the dual of the
linear program defining $\chi_{gf}(G_{29})$, given in the authors'
supplementary material and verified as in the earlier paper of Matolcsi,
Ruzsa, Varga and Zsámboki (p. 6). The paper does not claim the certificate is
optimal and does not determine $\chi_{gf}(G_{29})$; that dual program has
16860 variables and 498168 constraints, and its exact solution was beyond the
authors' computational resources (p. 6). $G_{27}$ lies in the Moser lattice,
and by Dúcz's arXiv:2606.12325 no graph in that lattice has
$\chi_{gf}>4$ (p. 5), so $G_{29}$ does not lie in it.

## Verification

Index the vertices by $p,q,v_1,\ldots,v_{27}$ starting at zero.
The $v_i$ are the ordered points in Definition 2 of
[Matolcsi et al., v4](https://arxiv.org/abs/2311.10069v4), p. 8.
The paper's list of new congruences on p. 6 concerns the comparisons
that can affect the coloring. The two new unit pairs are congruent too.
Their aggregates vanish because no independent set contains either pair.

For an independent set $I$ let $e_I=[p\in I]$. A row comparing
isometric subsets $L_j,R_j$ has coefficient
$C_{jI}=[L_j\subseteq I]-[R_j\subseteq I]$. If $x_I$ are the coloring
weights then $Cx=0$ and $ex\ge1$. The common singleton aggregate can
be scaled down to one without increasing the total weight, so this
also gives the regular formulation of Matolcsi et al.

For $N=4000716307$, $D=1000000018$ and the signed integers $y_j$ in
the [certificate](evidence/assets/quarter/data/CertificateData.lean.txt),
the two
[[discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/evidence/_index|exact calculations]]
give

$$
s_I=D-Ne_I+\sum_j y_j C_{jI}\ge0
$$

for all 498,168 independent sets, including the empty set. Both
calculations check the 16,859 comparisons by pairwise distances.
The independent one also reconstructs the 27 base points from the
printed table and checks that the rows impose all the congruence
equalities. The sole zero slack occurs at mask $287928988$, which
omits $p$. The least slack on a set containing $p$ is $13$.

Multiplying by the weights and summing cancels the comparisons, so
$D\sum_I x_I\ge N ex\ge N$. Thus $\chi_{gf}(G_{29})\ge N/D>4.0007$,
since $10000N-40007D=162349874$. This is a feasibility certificate.
The optimum and the description of the optimal face for $G_{27}$
were outside the review.

## Bears on

- [[../wiki/problems/discrete_geometry/E1070/_index|Problem 1070]]: the input
  to [[discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/theorem_1|Theorem 1]], which turns this bound into a finite
  unit-distance graph with independence ratio below $1/4$.
