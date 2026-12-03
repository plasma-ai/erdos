---
name: research/leads/congruent_triangle_counts/structural_postmortems
title: Limits of the Seam and Inflation Routes
desc: |
  An exact 224-tile counterexample to forcing a pure b/c seam from a
  beta-plus-three-gamma vertex, and the surviving boundary and grid
  lemmas of the inflation route. The remaining global gaps and the
  distinction between convex and arbitrary pure islands are explicit.
created: 2026-10-27T18:30:00Z
updated: 2026-11-29T01:44:01Z
---

# Limits of the Seam and Inflation Routes

***

These attempts address the uniform scale questions in
[the proof sketch](_index.md). They are author-recorded by Plasma AI,
with no independent review. Neither attempt resolves a new nonclassical
row or the full question in
[[problems/discrete_geometry/E0634/_index|Problem 634]].

## A vertex with three obtuse angles does not force a pure b/c seam

**Proposed link.** A Group-1 tiling containing a vertex with fan
$\beta+3\gamma=2\pi$ might force an internal segment tiled entirely by
$b$-edges on one bank and entirely by $c$-edges on the other. Because
$\gcd(b,c)=1$, such a segment has length at least $bc$. A sufficiently
long segment of this type could yield a useful target-size obstruction.

**Counterexample.** Bonfioli's $224$-tiling of $W_4(2,3)$ uses the tile
$(a,b,c)=(6,5,9)$ and target sides $(60,108,112)$. It has exactly one
vertex whose incident tile corners are $\beta,\gamma,\gamma,\gamma$,
and no pure $b/c$ whole-edge seam anywhere. Thus the proposed implication
fails even when there is only one such vertex.

The exact coordinate data are retained as
[w224.txt](evidence/assets/w224.txt). They are numerical data from
[Bonfioli's witness](https://github.com/ElVec1o/erdos_634_proof/blob/119bec0dd0158ddeb239686d5464eb7104e3b42d/data/witnesses/tiling_224_6_5_9_on_60_112_108.exact.txt).
A stored point $(X,Y)$ denotes $(X,Y\sqrt2)$ in the Euclidean plane,
and the target vertices are

$$
(0,0),\qquad(60,0),\qquad
\left(\frac{68}{3},\frac{224}{3}\sqrt2\right).
$$

The [entry point](evidence/main.py), through
[the exact checker](evidence/util/structure.py), verifies the three
squared lengths of every tile, containment, pairwise disjoint interiors,
area coverage and cancellation of the full oriented boundary. It then
groups every whole edge by its rational supporting line and side of the
line. A pure seam exists precisely when a contiguous $b$-run on one bank
and a contiguous $c$-run on the other have two distinct common whole-edge
endpoints. All subchains are covered by this criterion; the search is
not restricted to maximal seams with matching endpoints. None occurs.
The detector does find its positive control, nine length-$5$ edges
against five length-$9$ edges over a segment of length $45$.

**Post-mortem.** The tested strengthening replaced a mixed whole-edge
relation by a relation between two single edge types. The positive
witness permits mixed relations, so that replacement loses essential
geometry. This does not refute Paliy's protected-mismatch lemma, whose
conclusion allows a mixed opposite bank. Nor does it refute Bonfioli's
length-based size conjecture: the longest target side here is $112>81$.
The pure-seam route should be reopened only with an additional proved
hypothesis that excludes this witness, or with a length estimate that
handles genuinely mixed banks.

## Boundary rigidity is not a block-extraction theorem

**Target of the route.** A structure theorem below scale $f$ could
separate a W or beta tiling into lattice regions whose minimum sizes
force the conjectured threshold. The original hope was that the
inflated triangular regions occurring in this argument would be rigid.

**Surviving result.** The
[inflation boundary theorem](inflation_boundary.md) proves, for every
coprime $0<e<f$ and every integer $1\le k\le f$, that the $a$- and
$b$-sides of a tiled $k$-inflation are pure, that all three corners are
single tiles and that the two supporting rows are fixed. For $k<f$ the pure
sides, the junction dichotomy and the strip induction are Bonfioli's, from
his companion paper. New here is the endpoint count at the $\gamma$-corner,
which makes the transverse $a$-side $c^e$ at $k=f$ impossible. Combining the
exact row placements
with the protected-$a$ graph proves full grid rigidity for

$$
k\le\max\{e,\lceil f/e\rceil\}.
$$

**Where the continuation stops.** Outside that range, a reflected tile
can occupy a residual $\beta$ gap in the fixed $b$-row. The two explicit
partial collars on the theorem page have exactly the ordinary external
words and satisfy containment, congruence and nonoverlap. A proof must
use the inability to complete such a partial placement, if it is indeed
uncompletable; its outer words alone do not decide this. Exploratory
corner-filling searches of the two prescribed remainders did not supply
a uniform argument. No nonexistence result for those remainders is
retained as a theorem here.

The protected-$a$ argument does produce a long mixed-bank relation from
the reflected gap, but only of length at least $fa=ec$. When $e<k\le f$
this length can fit within a $k$-inflation. To improve it one would have
to control the directions and positions of the successive mismatch
links, not just their endpoint incidence. At the initial gap $M$ the
supporting line $x+y=M$ has only $Ma<fa$ of room, so the relation cannot
close there. The obstruction can turn into other directions; neither
the incidence argument nor the short-length arithmetic controls those
turns.

There is a separate gap before this auxiliary theorem can decide a W
or beta target: a suitable inflated triangular region must first be
extracted along actual tile edges. A long boundary run alone does not
prove that its whole inflated triangle is a union of tiles. The
$224$-tiling also prevents assuming the seed/collar/strip partition as
a universal normal form. These are missing implications, not merely
uncompleted arithmetic cases.

**Post-mortem and next question.** Repeating the side-word census or
testing further prescribed collars would not settle either implication.
The more focused unresolved question is whether a protected mismatch
path beginning at the first reflected row gap must leave the inflated
triangle before it can reach its required length relation. A proof
would need a monotone geometric quantity or a classification of its
possible turns. No such quantity is established here. Even a positive
answer would still need the extraction theorem to affect the W
threshold. This route has reached a structural gap, and there is no
claimed routine extension of the partial lemma to all $k\le f$.

## The convex pure-island bound cannot be applied to arbitrary islands

For the $120$-degree branch, another possible way to control extra
orientations is to take a pure region whose boundary has only long-edge
directions. Here $c^2=a^2+ab+b^2$ with $\gcd(a,b,c)=1$, and **pure** means
that the region's tiles are translations of the six rotations, by
multiples of $\pi/3$, of one fixed tile orientation. It does not allow
arbitrary direction levels or the opposite reflected state. Paliy's
[convex classification](https://github.com/DenisUkranian/erdos-634-tilings/blob/0f7935b71fd958bd764bccf079e1e70bc68ce351/docs/convex-pure-island-classification.md)
forces at least $2abc^2$ unit tiles when such an island is convex.
The corresponding
[general reduction](https://github.com/DenisUkranian/erdos-634-tilings/blob/0f7935b71fd958bd764bccf079e1e70bc68ce351/docs/nonconvex-pure-island-reduction.md)
for nonconvex or holed islands gives only the divisibility $2c^2\mid N$.
Convexity is not automatic for a region cut out by orientation classes.

An attempt to recover the convex lower bound by decomposing every island
into inherited convex pure pieces has no supplied decomposition theorem.
The stronger idea of replacing any pure island by one in the opposite
chirality is explicitly false: Paliy's
[nonconvex counterexample](https://github.com/DenisUkranian/erdos-634-tilings/blob/0f7935b71fd958bd764bccf079e1e70bc68ce351/docs/nonconvex-chirality-counterexample.md)
uses $1862$ tiles of $(3,5,7)$. This source counterexample is cited at its
recorded scope, not independently reverified by the present evidence.
It does not refute the possible general lower bound $2abc^2$:
$1862>2\cdot3\cdot5\cdot7^2=1470$.

The missing statement remains a lower bound for arbitrary islands, or a
valid replacement operation for the actual components of a triangular
tiling. Neither the convex result nor the divisibility supplies it.
No progress on the equilateral, F1 or I120 small-scale spectra follows
from this attempted transfer.
