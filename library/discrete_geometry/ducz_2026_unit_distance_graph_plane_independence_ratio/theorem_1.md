---
name: discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/theorem_1
title: "Theorem 1 (p. 1): a finite planar unit-distance graph with independence ratio below 1/4"
desc: |
  Some finite unit-distance graph in the plane has independence number less
  than a quarter of its number of vertices, which answers in the negative
  Erdős's question whether f(n) >= n/4 for all n; the graph is shown to exist
  but is not exhibited.
created: 2026-10-08T15:47:00Z
updated: 2026-12-22T04:15:29Z
---

***

**Source.** Theorem 1, p. 1, restated on p. 6, of Ákos Dúcz and Dániel Varga, *A unit-distance graph in the plane with
independence ratio below 1/4*, arXiv:2606.28157v1 (26 June 2026), the version
named on the [[discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/_index|source card]]. A preprint.

**Read depth.** Proof verified for Theorem 1. The statement, restatement,
conventions (p. 4) and deduction on p. 6 were read on the print.
The
[[discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/evidence/verify/quarter/report|independent review]]
of 22 December 2026 covers the supplied passages, the certificate,
both transfer arguments and the application to Problem 1070. The
[[discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/evidence/verify/quarter/grade|grade]]
accepts the **refutation-failed** verdicts with the qualifications below.

## Statement

Setting (p. 4). A unit-distance graph is a finite point set in the plane with
edges joining the pairs at Euclidean distance $1$; $\alpha(G)$ is the
independence number, and $\alpha(G)/\lvert V(G)\rvert$ the independence ratio.

**Theorem 1** (p. 1). There exists a unit-distance graph $G$ in the plane
such that

$$
\frac{\alpha(G)}{|V(G)|}<\frac{1}{4}.
$$

The restatement on p. 6 says explicitly that $G$ is finite. The paper proves
existence only; it says (p. 1) that the construction can in principle be made
explicit, but the resulting graph is astronomically large.

## Argument in the paper

Add two points $p,q$ to the 27-vertex configuration $G_{27}$ of Matolcsi,
Ruzsa, Varga and Zsámboki (arXiv:2311.10069) to form the 29-vertex graph
$G_{29}$ (p. 5). [[discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/lemma_1|Lemma 1]] (p. 6) gives
$\chi_{gf}(G_{29})>4.0007$. The paper then follows the arguments of the
proofs of Theorems 1 and 2 of that earlier paper to obtain finite
"blow-ups" of $G_{29}$, unit-distance graphs with independence ratio arbitrarily
close to $1/\chi_{gf}(G_{29})$, hence below $1/4$ (p. 6). Those blow-up steps
are cited, not rewritten, in this paper.

## Dependencies

[[discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/lemma_1|Lemma 1]], and the proofs of Theorems 1 and 2 of Matolcsi,
Ruzsa, Varga and Zsámboki, *The fractional chromatic number of the plane is at
least 4*, [arXiv:2311.10069v4](https://arxiv.org/abs/2311.10069v4),
§3, pp. 5–7. The review derives the needed finite statements directly.

## Verification

Write $H=G_{29}$ and $g=\chi_{gf}(H)$. The paper cites two constructions
in Matolcsi et al. The review supplies the following details and
corrections. They are part of the mathematical reconstruction here.

**Averaging.** For any $\varepsilon>0$, a finite union $X$ of
isometric copies of $H$ has $\chi_f(X)>g-\varepsilon$ for a suitable
choice of the copies. Let $T$ consist of the planar isometries matching
subsets of $H$ of size at least two. This set is finite and contains
the identity. The generated group is solvable, since translations
and rotations are abelian and rotations have index two in $O(2)$.
The review proves the finite right Følner property by passing from
abelian groups to extensions. It gives nonempty finite $R$ with
$|RT\setminus R|/|R|$ arbitrarily small.

Take $X=\bigcup_{\sigma\in R}\sigma H$, keeping every unit edge.
In an optimal fractional coloring of $X$, reduce excess coverage
at a vertex by transferring weight to sets with that vertex removed.
This preserves other coverages and total weight. Repeat until all
coverages are one. Restrict to each copy by intersecting every
independent set with it, keeping even empty intersections. Pull back
and average on $H$. This preserves the sum of the color weights.
The last sum in the display labeled `weight` in §2 of Matolcsi et al.
instead sums aggregates, which can count a weight more than once.

For $Y'=\tau Y$ with $\tau\in T$, the averages for $Y$ and $Y'$ use
$R$ and $R\tau$. Cancel common indices. Each remaining term for a
nonempty shape lies between zero and one by regularity. Each side has
$|R\tau\setminus R|$ terms left. The translated indices on that side
lie in $RT\setminus R$, whereas the original indices lie in $R$.
This corrects the exceptional-index statement in Theorem 1 of Matolcsi
et al. The absolute difference is at most $|RT\setminus R|/|R|$,
including when the boundary is empty. Compactness on the fixed $H$
now gives the bound on $\chi_f(X)$. Otherwise regular colorings of
weight at most $g-\varepsilon$ with errors tending to zero would
converge along a subsequence to a geometric coloring of that weight.

**Translations.** In a basis of the rational span of $X$, rescaled
so that its coordinates are integral and bounded in magnitude by
$k$, take the integer cube $A_m=[-m,m]^d\cap\mathbb Z^d$, viewed in
the plane through the basis. Let $B$ be a largest independent set in
$U_m=A_m+X$. Give $X\cap(B+t)$ weight $1/|B|$ for each $t\in X-B$,
adding repeated weights. In Theorem 2 of Matolcsi et al. the display
labeled `count` needs this restriction. Counting the whole integer
span assigns infinite weight to the empty intersection in positive
rank. Each vertex of $X$ occurs exactly $|B|$ times. Thus
$\chi_f(X)\le |X-B|/|B|$. Since $X-B\subseteq A_{m+2k}$ and
$|U_m|\ge|A_m|$,

$$
\frac{\alpha(U_m)}{|U_m|}
\le\frac{1}{\chi_f(X)}
\left(\frac{2m+4k+1}{2m+1}\right)^d.
$$

**Absolute approximation.** Given $\delta>0$, first choose
$\varepsilon$ small and then $m$ large for the resulting fixed $X$.
This yields a ratio below $1/g+\delta$. If the ratio is below $1/g$,
start with many separated copies of $U_m$ and add separated copies
of $H$ until the ratio first reaches $1/g$. The latter copies have
ratio $15/29>1/g$. Each step changes the weighted mean by at most
$29$ divided by the initial number of vertices, which can be made
less than $\delta$. This extra step justifies absolute closeness.
Choosing $\delta<1/4-1/g$ gives the asserted finite graph.

## Bears on

- [[../wiki/problems/discrete_geometry/E1070/_index|Problem 1070]]: if $G$
  has $N$ vertices, its vertex set is an $N$-point planar set in which every
  set with no two points at distance $1$ has fewer than $N/4$ points, so
  $f(N)<N/4$. This answers the particular question whether $f(n)\ge n/4$ for
  all $n$ in the negative, as the paper states (p. 1). Separated copies
  and isolated points give strict failure for every sufficiently large
  $n$ and $\limsup f(n)/n\le1/g<10000/40007$. The sharp estimate
  remains open (p. 3).
