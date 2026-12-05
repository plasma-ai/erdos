---
name: set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/theorem_2
title: "Theorem 2 (p. 277): r-sets with transversal number above f, 10r^{2/3} < f < r, contain at most (27/16)r²/f² + o(r²/f²) members with no two-point transversal"
desc: |
  The small-witness form in which Kostochka proves his main theorem: a family
  of r-element sets with transversal number above f, where 10r^{2/3} < f < r,
  contains at most (27/16)(r/f)^2(1 + o(1)) members with no two-point
  transversal, the o-term taken as r/f tends to infinity.
created: 2026-12-05T06:53:35Z
updated: 2026-12-05T06:53:35Z
---

***

**Source.** Theorem 2, p. 277, with its proof in §§ 3--4, pp. 277--285, of
Alexandr V. Kostochka, *Transversals in uniform hypergraphs with property
$(p,2)$*, Combinatorica 22 (2002), 275--285, DOI 10.1007/s004930200013; the
edition read is named on the
[[set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/_index|source card]].

## Statement

**Theorem 2** (p. 277, quoted). "Let $10r^{2/3}<f<r$ and $\mathcal{B}$ be a
family of $r$-element sets. If $\tau(\mathcal{B})>f$, then (1)
$\exists\,\mathcal{F}\subset\mathcal{B}$ such that $\tau(\mathcal{F})>2$ and
$|\mathcal{F}|\leq\frac{27}{16}\frac{r^2}{f^2}+o\left(\frac{r^2}{f^2}\right)$."

Here $f$ is a number, not the function $f(r,p,t)$ of the introduction. The
paper introduces the theorem as the form of
[[set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/theorem_1|Theorem 1]]
that is easier to prove (p. 277).

**Range.** The $o(r^2/f^2)$ is taken as $r/f$ tends to infinity and is not
made explicit: the paper says it is "interested only in large $f$ and $r/f$"
and proves the theorem for $f/6$ and $r/(48f)$ integers ("That would save us
some floors and ceilings", p. 277), so the case written has $r/f\ge48$. Lemma 2
assumes $r/f$ "sufficiently large" (p. 277). At bounded $r/f$ the main term
alone fails: with $f=r-1$ it is about $27/16<2$, while a family with
transversal number $r$ and property $(6,2)$ exists by the cited value
$f(r,6,2)=r$ (p. 276), so every subfamily without a two-point transversal
there has more than six members. The closing Remark (p. 285) reads: "One can
slightly improve the factor $\frac{27}{16}$ in (1) along the lines of the
proofs", and "it seems that to make the factor $1+o(1)$ one needs an
additional idea".

## Proof pointer

Pages 277--285. Two devices recur. A pair-covering step: by Lemma 2 (a
projective plane of prime order about $r/f$, its points blown up into blocks),
the pairs of a core set of $cr$ points are covered by about $(cr/f)^2$ sets of
$f$ points, and since $\tau(\mathcal B)>f$ each is avoided by a member
$H_i$, so no two-point transversal lies inside the core. A trapping step: a
reference member is cut into parts $A(j)$ of $f/3$ points, a member $B_j$ of
the large subfamily avoids each part, the part of $B_j$ outside the core is
cut into pieces of at most $2f/3$ points, and a member avoids each union of a
part and a piece; then a two-point transversal with one point in $A(j)$ has
its other point in some piece and misses the member chosen for it.

Lemma 3 (p. 278) applies these steps when a subfamily of transversal number
above $f/3$ has all pairwise intersections at least $\frac{61}{72}r$, with
$1+\frac{3r}{f}+\frac{11r^2}{16f^2}+\frac{r^2}{f^2}$ members up to lower
order. Lemmas 4, 5 and 6 (pp. 278--283) do the same for three-wise, four-wise
and eight-wise intersections at least $\frac{31}{40}r$, $\frac34r$ and
$\frac12r$ (Lemma 6 for a subfamily of transversal number above $2f/3$),
each falling back on the one before through a tuple of least intersection and
bounding the count by a function $g$ whose largest value on the interval is
below $27/16$. Section 4 (pp. 283--285): if every set $M$ of at most $f/3$
points is avoided by twelve members meeting in at most $3r/8$ points, a direct
construction gives $1+\frac{36r}{f}+\frac{27r^2}{16f^2}$ members; otherwise a
set $M_0$ maximizing the least twelve-wise intersection $y\ge3r/8$, with the
least eight-wise intersection $z$ satisfying $y\le z\le r/2$ by Lemma 6, leads
either to Lemma 5 (Case 1) or to a direct witness whose count
$\frac92((r-z)(0.75r-y)+zy)/f^2$ is at most $\frac{27r^2}{16f^2}$ on that
range (Case 2).

## Read depth

Claims checked: the statement and its range were read clause by clause on the
page image of p. 277. Beyond the statement, the proofs of Lemma 3 and of the
first step of Section 4 were followed; the
leading coefficients of Lemmas 3--6 and Section 4 and the printed values of
$g$ were recomputed and agree with the print. The proofs of Lemma 2,
Lemmas 4--6 and Case 2 of Section 4 were read in full on the page images and
not checked step by step. The misprints listed on the source card do not
change a statement. Nothing here is independently reviewed.

## Dependencies

Lemma 2 (p. 277), which rests on Lemma 1, the theorem of Iwaniec and Pintz
(Monatsh. Math. 98 (1984)), not held; Lemmas 3--6 of the same paper.

## Bears on

- [[../wiki/problems/set_systems/E0644/_index|Problem 644]]: in the
  problem's letters, a family of $k$-sets with transversal number above $f$,
  where $10k^{2/3}<f<k$, contains at most
  $\frac{27}{16}(k/f)^2(1+o(1))$ members with no two-point transversal, the
  $o$-term as $k/f$ tends to infinity. It is the source of
  [[set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/theorem_1|Theorem 1]]
  and says nothing explicit when $k/f$ is bounded. Fon-Der-Flaass, Kostochka
  and Woodall's
  [[set_systems/fon_der_flaass_et_al_1999_transversals_uniform_hypergraphs_property_7_2/theorem_2|Theorem 2]]
  is an exact statement of the same kind for seven members, at transversal
  number above $\lceil7k/8\rceil$.
