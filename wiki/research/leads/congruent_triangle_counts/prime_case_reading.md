---
name: research/leads/congruent_triangle_counts/prime_case_reading
title: Reading of the Prime-Case Chain
desc: |
  A proof reading of the 2026 prime-count chain: the scale-one beta and W
  exclusions of Beeson and Roșu (version 2), checked step by step with no gap
  found; the count forms that settle the other rows; the cited
  classification inputs; and one harmless misattribution.
created: 2026-10-22T20:10:00Z
updated: 2026-11-29T01:44:01Z
---

# Reading of the Prime-Case Chain

***

This is an author reading by Plasma AI of external manuscripts, recorded for
[the proof sketch](_index.md) of
[[problems/discrete_geometry/E0634/_index|Problem 634]]. It is not an
independent review in the sense of the corpus and confers no standing on any
claim page.

## What the prime statement needs

The statement is: a prime $p$ lies in $\mathcal S$ exactly when $p=2$,
$p=3$ or $p\equiv1\pmod4$. The constructions are classical. For the
exclusion, take $p>3$ prime with $p\equiv3\pmod4$ and suppose a tiling has
$p$ tiles. Then:

1. By the classification (link 2 of the sketch) the count is in $C_0$ or the
   tiling lies in one of the thirteen rows. A prime in $C_0$ other than
   $2$ and $3$ is a sum of two squares, hence $1\pmod4$.
2. Every row has count $D\,t^2$ (link 3). In every row except beta and W the
   coefficient $D$ is a product of two integers each at least $2$, or the
   row forces $t\ge2$ (theta and double-angle), so the count is composite.
   For the I120 row this uses the character form $D=b(a+2b)$ with
   $b\ge2$ (there is no primitive triple $c^2=a^2+a+1$ with $a\ge1$); the
   weaker form $\lambda^2(a+2b)/b$ of Beeson and Roșu does not suffice
   alone, which is why they cite Bonfioli for that row.
3. In the beta and W rows a prime count forces $t=1$, so everything rests on
   the nonexistence of a tiling of $T_1(e,f)$ and of $W_1(e,f)$. Gluing the
   tile at scale $f$ to $W_1(e,f)$ along its side of length $fb$ gives
   $T_1(e,f)$ (Beeson and Roșu, the trisector lemma), so the beta statement
   implies the W statement.

## The scale-one beta exclusion

Version 2 of Beeson and Roșu proves that $T_1(e,f)$ has no tiling, with
$(m,k)=(e,f)$ in their notation. The proof was read in full, with every
quantifier and case checked:

- the relation lattice $\{(x,y,z):xa+yb+zc=0\}$ has basis $(k,0,-m)$,
  $(m,k,-k)$, and the minimum lengths of the nine relation types follow;
- the edge-decomposition lemma: $na$ and $nb$ ($1\le n<k$) decompose
  uniquely, decompositions of $nc$ contain no $b$, and the base length
  $m(b+2c)$ has, among decompositions with at least $k$ edges $c$, only
  $(0,m,2m)$;
- the trapezoid lemma, the lemma on how a run of $c$-edges cannot start,
  and the long-run lemma, by which a side whose ends admit no tile with
  its angle $\alpha$ there, unless a neighbor lays an $a$ or $c$ edge along
  that tile's $b$ edge, carries $k$ consecutive $c$ edges. Each induction
  step uses only the partition of a clamped segment into whole edges, the
  edge-decomposition lemma below length $k$ times an edge, and the fact
  that two angles $\gamma>\pi/2$ cannot share a point of a straight line;
- the assembly: the legs, of length $kc$, carry no $b$ edge; the three
  tiles at the apex force one leg to consist of $k$ edges $c$; the base
  carries no $a$ edge; so the tile at a base corner, whose edges there are
  its $a$ and $c$ edges, cannot be placed.

No gap was found. The same theorem has two other proofs: Bonfioli's,
formalized in Lean (the base-beta theorem of his development), and Paliy's
candidate manuscript; Bonfioli reports a hypothesis-free Lean theorem for the
whole prime statement, and no reader outside that project has audited it.

## Inputs taken from the literature

The chain consumes, without reproving them, Laczkovich's classification of
tilings with incommensurable angles (1995, Theorem 4.1) and of
commensurable-angle targets (1995, Theorem 5.3), its isosceles table
(Beeson's isosceles paper, Theorem 3.1), the equilateral list (Laczkovich
2012, Theorem 3.3), the rationality theorem of Beeson and Zhang
(arXiv:2604.01314, Theorem 1.2) and the reptile theorem of Snover, Waiveris
and Williams. Beeson and Roșu also cite three Group-1 theorems of
arXiv:1206.2229v4 for the rows QP, theta and alpha; the character count
forms of Paliy make those three rows composite directly.

## A misattribution that does not affect the conclusion

In the proof of their corollary on isosceles targets, Beeson and Roșu cite
"Theorem 11.7" of the isosceles paper for the double-angle row as saying
that the count is a square, twice a square, six times a square or a sum of
two squares. The cited theorem (Theorem 11.7, "N is not squarefree")
states non-squarefreeness, which is what their remark on the same page says
and which suffices for a prime count.
