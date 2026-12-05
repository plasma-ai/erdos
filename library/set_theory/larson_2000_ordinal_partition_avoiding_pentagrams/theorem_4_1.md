---
name: set_theory/larson_2000_ordinal_partition_avoiding_pentagrams/theorem_4_1
title: "Theorem 4.1 (p. 977): ω^α ↛ (ω^α, 5)^2 for countable α additively but not multiplicatively indecomposable"
desc: |
  Larson's main theorem: for every countable α that is additively but not
  multiplicatively indecomposable there is a graph on ω^α with no independent
  set of order type ω^α and no five pairwise joined vertices; at α = ω^2 it
  is ω^{ω^2} ↛ (ω^{ω^2}, 5)^2, the sharpened counterexample of Problem 118.
created: 2026-12-05T02:32:30Z
updated: 2026-12-05T02:32:30Z
---

***

## Statement

Notation (printed p. 969): $\alpha\to(\beta,\gamma)^2$ says that for every
partition $[\alpha]^2=\Delta_0\cup\Delta_1$ of the pairs from $\alpha$ there
is a set of order type $\beta$ all of whose pairs lie in $\Delta_0$ or a set
of order type $\gamma$ all of whose pairs lie in $\Delta_1$; a partition is a
graph $(\alpha,\Delta_1)$, and $\not\to$ is the negation. An ordinal is
additively indecomposable (AI) when it is not the sum of two smaller ordinals
(p. 969), and an AI ordinal is multiplicatively indecomposable (MI) when it is
not the product of two smaller ordinals in a non-trivial way (p. 970).

**Theorem 4.1** (printed p. 977). "If $\alpha<\omega_1$ is AI but not MI,
then $\omega^\alpha\not\to(\omega^\alpha,5)^2$."

In words: for every countable ordinal $\alpha$ that is additively but not
multiplicatively indecomposable, the pairs from $\omega^\alpha$ can be split
into two classes so that no set of order type $\omega^\alpha$ has all its
pairs in the first class and no five points have all their pairs in the
second. The witness is the graph $\mathscr{G}_\alpha=(G_\alpha,E_\alpha)$ of
Definition 2.3 (p. 972), on Darby's set $G_\alpha$ of finite increasing
sequences of natural numbers, which has order type $\omega^\alpha$ under the
lexicographic order (Lemma 1.6, p. 972).

**The abstract's form.** The paper notes (p. 970) that the ordinals that are
AI but not MI are exactly the powers $\omega^\beta$ with $\beta$ not AI, and a
non-zero $\beta$ is not AI exactly when $\beta=\gamma+\delta$ with
$\gamma\ge\delta>0$. Writing the theorem's $\alpha$ as $\omega^\beta$, it is
the abstract's statement (p. 969): for $\beta=\gamma+\delta$ with
$\gamma\ge\delta>0$, a graph on $\omega^{\omega^\beta}$ with no independent
set of order type $\omega^{\omega^\beta}$ and no pentagram, "a set of five
points with all pairs joined by edges", that is,
$\omega^{\omega^\beta}\not\to(\omega^{\omega^\beta},5)^2$. The abstract does
not repeat the theorem's hypothesis that the ordinal is countable, which the
construction needs, since $G_\alpha$ is defined only for $\alpha<\omega_1$
(Definition 1.5, p. 972).

**The case $\omega^{\omega^2}$.** The ordinal
$\alpha=\omega^2=\omega\cdot\omega$ is AI but not MI ($\beta=2=1+1$), so the
theorem gives
$\omega^{\omega^2}\not\to(\omega^{\omega^2},5)^2$. This sharpens from 6 to 5
the first half of Darby's theorem on the same class,
[[set_theory/darby_1999_negative_partition_relations_ordinals/theorem_6_1|Darby's Theorem 6.1]],
which is the paper's (2) on p. 969. The paper calls the result sharp (p. 970)
because "Darby and Larson [5] have shown that
$\omega^{\omega^2}\to(\omega^{\omega^2},4)^2$", citing a joint paper listed
as in preparation (p. 978); that positive relation is not proved here.

**Source.** Jean A. Larson, An ordinal partition avoiding pentagrams,
J. Symbolic Logic 65 (2000), no. 3, 969--978, doi:10.2307/2586684;
Theorem 4.1 with its proof on printed p. 977 (PDF p. 10 of the JSTOR copy),
the abstract and introduction on pp. 969--970 (PDF pp. 2--3), the
definitions of § 1 on pp. 970--972 and the graph of § 2 on p. 972, read on the
page images. The artifact is identified in the
[[set_theory/larson_2000_ordinal_partition_avoiding_pentagrams/_index|source digest]].

**Read status.** Claims checked: Theorem 4.1, the abstract and the
definitions it rests on (the partition relation, AI, MI, Definitions 1.3--1.5
and 2.1--2.3) were read clause by clause on the page images, and the
equivalence with the abstract's form was checked here. The proof of
Theorem 4.1 (three lines) and the proof of Lemma 2.10 (pp. 973--974) were
followed given the lemmas they cite; the placement of box coordinates that
the proof of Lemma 2.10 draws from Lemma 2.9 was recomputed here. The proofs
of Lemmas 3.2--3.10 (pp. 974--977) were read in full on the page images and
not checked step by step. Lemmas 1.6, 2.5, 2.7 and 2.9 and Corollary 2.8 are
quoted from Darby and Galvin without proof. Nothing here is independently
reviewed.

## Proof pointer

Pages 972--977. Definition 2.3 joins two sequences $\boldsymbol{u}$ and
$\boldsymbol{v}$ of $G_\alpha$ when $\boldsymbol{u}$ splits into six
consecutive pieces $U_0,\ldots,U_5$ and $\boldsymbol{v}$ into five
$V_0,\ldots,V_4$ that interleave,
$U_0\ll V_0\ll U_1\ll\cdots\ll V_4\ll U_5$, with the box coordinates of
$\boldsymbol{u}$ (Darby's marked coordinates, Definition 2.2) in exactly the
pieces $U_0,U_2,U_3,U_5$ and those of $\boldsymbol{v}$ in exactly $V_0$ and
$V_4$.

No independent set of full type (Lemma 2.10, p. 973): inside any
$W\subseteq G_\alpha$ of order type $\omega^\alpha$, Darby's Corollary 2.8
gives a $(2,3)$ set $W_1$ of type $\omega^6$ and, above it, a $(4,1)$ set
$W_2$ of type $\omega^4$. Alternating maximal prefixes (Lemmas 2.5 and 2.6)
build $\boldsymbol{a}$ in $W_1$ through the exponents $6,5,4,2,1,0$ and
$\boldsymbol{b}$ in $W_2$ through $4,3,2,1,0$. Darby's criterion (Lemma 2.9: a
segment between maximal $\omega^{\ell_1}$ and $\omega^{\ell_2}$ prefixes of a
$(k,n)$ set holds a box coordinate exactly when $k$ divides some $\ell$ in
$[\ell_2,\ell_1)$) puts box coordinates in the segments $A_2,A_3,A_5$ but not
$A_1,A_4$ ($k=2$), and in $B_4$ but not $B_1,B_2,B_3$ ($k=4$), with $A_0$ and
$B_0$ holding one by Lemma 2.7, so $\{\boldsymbol{a},\boldsymbol{b}\}$ is an
edge.

No pentagram (Lemma 3.10, pp. 976--977): Lemmas 3.2--3.9 compare the pieces
of the three edges of a triangle, chiefly the box coordinates of the cores
$U_2{}^\frown U_3$ and of the low and high pieces $V_0$ and $V_4$. In a
supposed pentagram $\{\boldsymbol{a},\boldsymbol{b},\boldsymbol{c},
\boldsymbol{d},\boldsymbol{e}\}$, Lemma 3.8 orders the cores of three of the
vertices against $\boldsymbol{d}$, Lemma 3.3 then yields a box coordinate $f$
of $\boldsymbol{d}$ strictly between two middle pieces, and the definition
of the edges with Lemma 3.9 places $f$ between the low and high box
coordinates of one edge at $\boldsymbol{d}$, where $\boldsymbol{d}$ has none,
a contradiction.
Theorem 4.1 combines the two lemmas with Lemma 1.6.

## Dependencies

Darby's good sets $G_\alpha$ (Definition 1.5, Lemma 1.6) and his $(k,n)$
sets with Lemma 2.7 (Definition 5.8 of Darby's paper), Corollary 2.8 (from
its Lemma 5.9) and Lemma 2.9 (from its Lemmas 5.4 and 5.12), all from
Darby's 1999 paper, filed as
[[set_theory/darby_1999_negative_partition_relations_ordinals/_index|darby_1999_negative_partition_relations_ordinals]];
Galvin's Lemma 2.5 on maximal prefixes, from his 1971 lecture notes, not held.
Filing observation, not a review verdict: Corollary 2.8 (p. 973) prints the
hypothesis "$\operatorname{otp}(W)=\omega^{\overline{\alpha}}$" [sic], while
the paragraph before it and its use in Lemma 2.10 take $W$ of order type
$\omega^\alpha$; it reads as a misprint for $\omega^\alpha$.

## Bears on

- [[../wiki/problems/set_theory/E0118/_index|Problem 118]]: at
  $\alpha=\omega^2$ the theorem is
  $\omega^{\omega^2}\not\to(\omega^{\omega^2},5)^2$; with
  $\omega^{\omega^2}\to(\omega^{\omega^2},3)^2$
  ([[set_theory/schipperus_2010_countable_partition_ordinals/theorem_28|Schipperus's Theorem 28]],
  the relation this paper cites on p. 969 to Darby and to Schipperus and
  does not prove) it answers the question
  no at $n=5$. The positive relation
  $\omega^{\omega^2}\to(\omega^{\omega^2},4)^2$ that would make $5$ the exact
  boundary is cited (p. 970) to a joint paper of Darby and Larson listed as
  in preparation.
