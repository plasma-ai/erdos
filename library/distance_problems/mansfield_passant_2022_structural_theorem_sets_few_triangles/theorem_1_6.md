---
name: distance_problems/mansfield_passant_2022_structural_theorem_sets_few_triangles/theorem_1_6
title: "Theorem 1.6: linearly many rich rigid motions give additive energy with parallel lines, or a rich circle"
desc: |
  For a planar point set P and positive constants C1, C2, a set of C1|P|
  rigid motions, each (C2|P|)-rich, forces additive energy at least C3|P|^3
  with a rich family of parallel lines, or a translate of P with
  multiplicative energy at least C4|P|^3 and a circle holding a positive
  proportion of P.
created: 2026-12-05T05:09:04Z
updated: 2026-12-05T05:09:04Z
---

***

## Statement

The paper identifies $\mathbb R^2$ with $\mathbb C$ and writes
$\mathrm{SE}_2(\mathbb R)$ for the group of rigid motions of the plane, the
maps $z\mapsto az+b$ with $|a|=1$ (pp. 3 and 9). It defines richness by
equality, on p. 3: "We call a given rigid motion
$\theta\in\mathrm{SE}_2(\mathbb R)$ $k$-rich (with respect to the point set
$P$) if $|P\cap\theta P|=k$." Page 5
repeats it, "recall that an element $\theta$ in $\mathrm{SE}_2(\mathbb R)$ is
a $k$-rich rigid motion if $|P\cap\theta P|=k$", and writes $S_{\ge k}(P)$ for
the motions that are at least $k$-rich. The additive energy $E_+(P)$ counts
the quadruples of $P^4$ with $p_1+p_2=p_3+p_4$, and the multiplicative energy
$E_\times(P)$ those with $p_1p_2=p_3p_4$ in $\mathbb C$ (p. 3). The setup on
p. 3 takes $P$ finite.

**Theorem 1.6** (p. 4), in the corpus's words. Let $P$ be a point set in
$\mathbb R^2$ and let $C_1,C_2$ be positive constants. Suppose that a set $S$
of $C_1|P|$ rigid motions in $\mathrm{SE}_2(\mathbb R)$ is given, each of
them $(C_2|P|)$-rich with respect to $P$. Then at least one of the following
holds.

1. $E_+(P)\ge C_3|P|^3$, and there is a line $l$ containing
   $\Omega(|P|^\sigma)$ points of $P$ for some $0<\sigma\le1$, with a positive
   proportion of $P$ covered by lines parallel to $l$ each containing
   $\Omega(|P|^\sigma)$ points of $P$.
2. For some $t\in\mathbb R^2$, $E_\times(P-t)\ge C_4|P|^3$, and there is a
   circle $\gamma$ containing $\Omega(|P|)$ points of $P$.

$C_3$ and $C_4$ are positive constants; the statement does not name what they
and the constants implied by $\Omega$ depend on.

## Proof pointer

The paper writes out the proof of its Theorem 1.4, for sets with few
congruence classes of triangles, and says of this theorem (p. 4): "Theorem
1.6 can be proved by using the constants $C_1$ and $C_2$ in place of those
provided by Corollary 3.2 in Sections 3, 4 and 5." The route is this.
Lemma 3.1 (stated p. 7, proved pp. 7--8) bounds the group energy of a set of
at least $k$-rich motions from below, through the bound of Guth and Katz that
the paper states as its equation (1) (p. 5). Theorem 4.1 (p. 9), the energy
bound in the affine group of Petridis, Roche-Newton, Rudnev and Warren, then
gives a vertical or a nonvertical line of $\mathrm{Aff}(\mathbb C)$ holding a
fixed proportion of the motions. Proposition 4.3 (pp. 10--12) turns a vertical
line into large additive energy of $P$, and a nonvertical one into large
multiplicative energy of a translate of $P$. Lemma 5.1, Proposition 5.2 and
Lemma 5.3 (pp. 13--14) turn a nonvertical line into a circle, as the orbit of
a point under a coset of the rotations about a fixed point. Theorem 5.4
(pp. 14--16) turns large additive energy into the parallel lines, through the
Balog–Szemerédi–Gowers theorem, Green and Ruzsa's Freiman-type theorem and an
argument of Mudgal.

**Read status: claims checked.** The statement (p. 4) and the definitions it
uses (pp. 3 and 5) were read clause by clause on the page images of
arXiv:2206.09740v2 on 2026-12-05. The proof is not checked on this page;
where a claim uses the theorem, the examination of the part it uses is
recorded with that claim. The artifact is identified in the
[[distance_problems/mansfield_passant_2022_structural_theorem_sets_few_triangles/_index|source digest]].

## Dependencies

Within the paper: Lemma 3.1, Theorem 4.1, Proposition 4.3, Lemmas 5.1 and 5.3,
Proposition 5.2 and Theorem 5.4. Outside it: the bound of Guth and Katz
(Proposition 2.5 of
[[distance_problems/guth_2015_erdos_distinct_distance_problem_plane/_index|their paper]],
as the paper cites it); the energy bound of Petridis, Roche-Newton, Rudnev and
Warren, *An energy bound in the affine group*, Int. Math. Res. Not. IMRN 2022,
no. 2, 1154--1172, as the paper cites it; the Balog–Szemerédi–Gowers theorem;
Green and Ruzsa's Freiman-type theorem; and Lemma 3.2 of Mudgal's *Sums of
linear transformations in higher dimensions*.

## Bears on

- [[../wiki/problems/distance_problems/E0132/_index|Problem 132]]:
  Result 1 on
  [[../wiki/problems/distance_problems/E0132/claims/2026_10_19_plasma_ai|Plasma AI's claim page]]
  uses the theorem's circle alternative for sets in strictly convex position,
  with repairs to three steps of the printed proof, recorded there.
