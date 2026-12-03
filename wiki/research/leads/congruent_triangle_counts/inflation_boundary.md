---
name: research/leads/congruent_triangle_counts/inflation_boundary
title: Boundary Rigidity of Small Group-1 Inflations
desc: |
  Boundary rigidity of Group-1 inflations at integer scale k at most f:
  pure a and b sides and single corner tiles. The boundary words below f,
  the slot dichotomy, the strip induction and the containment kill are in
  Bonfioli's companion paper. New here are the gamma-corner endpoint count
  at k = f, the grid range k at most e, and reflected partial collars that
  locate the gap to a structure theorem.
created: 2026-10-27T18:30:00Z
updated: 2026-11-29T01:44:01Z
---

# Boundary Rigidity of Small Group-1 Inflations

***

This is a partial result for the structure route in
[the proof sketch](_index.md), not a solution of
[[problems/discrete_geometry/E0634/_index|Problem 634]]. The deductions are
author-recorded by Plasma AI and have not been independently reviewed.

## Statement and relation to the sources

Let $1\le e<f$ be coprime integers and let $R$ have sides

$$
a=ef,\qquad b=f^2-e^2,\qquad c=f^2,
$$

opposite $\alpha,\beta,\gamma$, respectively. Let $\Delta_k$ be a copy of
$R$ enlarged by an integer $1\le k\le f$. Consider any dissection of
$\Delta_k$ into congruent copies of $R$, allowing reflections and
T-junctions. Its tile count is necessarily $k^2$.

**Boundary theorem.** Each target corner is occupied by a single tile
presenting the corresponding angle. The side of length $ka$ consists of
$k$ whole $a$-edges, and the side of length $kb$ consists of $k$ whole
$b$-edges. The side of length $kc$ contains only $a$- and $c$-edges. For
some integer $q\ge0$ their counts are

$$
n_a=fq,\qquad n_c=k-eq.
$$

If $k\ge2$, its two end edges are distinct $c$-edges, so $eq\le k-2$.
The tiles supporting the $a$- and $b$-sides have exactly the positions
they have in the ordinary parallel-line subdivision.

**Grid corollary.** If also
$k\le\max\{e,\lceil f/e\rceil\}$, the entire tiling is the ordinary
parallel-line subdivision. In particular, for $e=1$ this holds for every
$k\le f$.

The short-length arithmetic and most of the boundary argument are Bonfioli's.
The subsection "The forced row and the slot dichotomy" of his companion paper
states the pure sides $a^k$ and $b^k$ for $k<f$ (Lemma "Boundary words at
scale $k$"), the two placements at each junction (Proposition "The slot
dichotomy"), the strip induction from $\Delta_k$ to $\Delta_{k-1}$ (Corollary
"The induction step") and the containment kill for $Me<f$
(`RogueContainment`). Its proposition
"The inflated boundary" treats $k=f$, while
`RogueMirror.wall_base_reading` states the $b^f$ conclusion using the
$c$-side and the $\alpha$-corner. That paper leaves a separate
transverse possibility at the $\beta$-corner, with $a$-side $c^e$.
The additional endpoint count below forces the $\gamma$-corner to be a
single $\gamma$ tile, eliminating that possibility for every member.
The proof is given in full rather than inferred from a finite search or
from the source's Lean labels. Its grid corollary uses the same reflected
row placement studied in `RogueContainment.lean`. As far as this comparison
goes, what is new on this page is the endpoint count at the $\gamma$-corner
for $k=f$, where the companion paper says that "No assumption is made at the
$\gamma$-corner"; the grid range $k\le e$, through Paliy's Lemma 3.1; and the
reflected partial collars. Whether the companion paper's other slot kills
cover $k\le e$ was not checked.

Sources inspected for this comparison are Bonfioli's
[companion paper](https://github.com/ElVec1o/erdos_634_proof/blob/119bec0dd0158ddeb239686d5464eb7104e3b42d/paper/erdos-634-companion.tex),
section "The inflation reformulation", and the files
[RogueMirror.lean](https://github.com/ElVec1o/erdos_634_proof/blob/119bec0dd0158ddeb239686d5464eb7104e3b42d/lean/Erdos634/RogueMirror.lean)
and
[RogueContainment.lean](https://github.com/ElVec1o/erdos_634_proof/blob/119bec0dd0158ddeb239686d5464eb7104e3b42d/lean/Erdos634/RogueContainment.lean).
This is a comparison of statements and arguments, not a local rebuild of
that formal development or a claim of exhaustive novelty checking. The
second part of the grid argument uses Paliy's
[source-to-relation lemma](https://github.com/DenisUkranian/erdos-634-tilings/blob/0f7935b71fd958bd764bccf079e1e70bc68ce351/docs/long-seams-density.md),
section 3, whose needed geometric argument is reconstructed below.

## Angle inventories

The cosine law gives

$$
2\cos\alpha=2-e^2/f^2,\qquad
\beta=\frac{\pi-3\alpha}{2},\qquad
\gamma=\frac{\pi+\alpha}{2}=2\alpha+\beta.
$$

Here $0<\alpha<\pi/3$ and $\gamma>\pi/2$. If $\alpha/\pi$ were rational,
$2\cos\alpha$ would be a rational algebraic integer, hence an integer,
contrary to $1<2-e^2/f^2<2$. Comparing the rational and irrational
coefficients in an angle sum is therefore valid.

A collection of tile angles totaling $\pi$ is either
$\alpha+\beta+\gamma$ or $3\alpha+2\beta$. A collection totaling
$\alpha$ is a single $\alpha$, and one totaling $\beta$ is a single
$\beta$. A collection totaling $\gamma$ is either one $\gamma$ or
$2\alpha+\beta$. For example, in a $\pi$-fan with multiplicities
$(p,q,r)$, coefficient comparison gives
$q+r=2$ and $2p-3q+r=0$, whose nonnegative solutions are
$(1,1,1)$ and $(3,2,0)$.

In particular, an interior junction on a straight target side can
accommodate at most one $\gamma$ corner. This also follows directly from
$\gamma>\pi/2$ and does not assume an edge-to-edge tiling.

## Three short-length facts

All counts in this section are nonnegative integers.

**Short $a$-lengths.** If $j<f$ and $ja=xa+yb+zc$, then
$(x,y,z)=(j,0,0)$. Reduction modulo $f$ gives $y=f\ell$. Thus

$$
(j-x)e=\ell(f^2-e^2)+zf.
$$

For an integer $h\ge0$, divisibility gives
$\ell f+z=eh$ and $j-x=fh-e\ell$. If $\ell>0$, then $h>\ell$, so
$j-x\ge f+(f-e)\ell\ge f$. If $\ell=0$ but $z>0$, then $h\ge1$ and
again $j-x\ge f$. Both contradict $0\le j-x<f$.

**Short $b$-lengths.** If $j<f$ and $jb=xa+yb+zc$, reduction modulo $f$
gives $f\mid j-y$. Since $0\le y\le j<f$, this forces $y=j$ and then
$x=z=0$.

**A $c$-length containing $b$.** If $hc=xa+yb$ with $y>0$, then
$h\ge f$. Indeed, $y=f\ell$ for some $\ell\ge1$, and for an integer
$s$ the remaining equation gives

$$
h=\ell f+es,\qquad x=\ell e+fs.
$$

For $s\ge0$ the conclusion is immediate. If $s=-t<0$, the condition
$x\ge0$ implies $\ell e\ge ft>et$, hence $\ell\ge t+1$ and
$h\ge f+(f-e)t\ge f$.

## Proof of the boundary theorem

Every target side is partitioned into whole tile edges: the target is
convex, and a tile meeting a supporting line in positive length has its
whole edge on that line. Extra tile vertices touching a side do not
change this edge partition.

First the $c$-side has at least one $c$-edge. Otherwise, if it has $m$
edges, each is an $a$- or $b$-edge and contributes one $\gamma$ endpoint.
Neither target endpoint, of angles $\alpha$ and $\beta$, can receive
one. There are only $m-1$ internal junctions, each receiving at most one.
This is impossible.

Remove all $n_c\ge1$ of its $c$-edges from the length equation. The
remaining equation is

$$
(k-n_c)c=n_a a+n_b b,
$$

with $0\le k-n_c<f$. The third short-length fact forces $n_b=0$.

The $\alpha$-corner is a single tile, with flanks $b,c$. Its flank on
the $c$-side must therefore be $c$, and its other flank supplies a
$b$-edge on the $b$-side. Remove that edge. The residual length
$(k-1)b$, with $k-1<f$, has only the pure decomposition, so the whole
$b$-side reads $b^k$.

Now its $k$ supporting tiles contribute $k$ $\gamma$ endpoints. There
are only $k-1$ internal junctions; its $\alpha$ endpoint receives none.
Consequently the target's $\gamma$ endpoint receives one. That tile
fills the whole target angle, so the $\gamma$-corner is a single tile.
Its flanks are $a,b$, supplying an $a$-edge on the $a$-side. The residual
$(k-1)a$ has only the pure decomposition, so the whole $a$-side reads
$a^k$. This excludes the transverse configuration without assuming
anything about an interior lattice block.

At the single $\beta$-corner tile, the $a$-flank is now on the
$a$-side and the $c$-flank is on the $c$-side. Both ends of the latter
are therefore $c$-edges; they are distinct if $k>1$. Finally
$n_aef+n_cf^2=kf^2$ and $\gcd(e,f)=1$ give
$n_a=fq$ and $n_c=k-eq$.

On either pure side, every internal junction must receive exactly one
$\gamma$ from the supporting tiles: all $k$ $\gamma$ endpoints have
already used the $k$ available positions, including the target
$\gamma$-corner. Starting there forces the endpoint orientation of each
successive supporting tile. On the $b$-side their other endpoints are
$\alpha$; on the $a$-side they are $\beta$. The target half-plane then
fixes each triangle's placement. These are precisely the two ordinary
grid rows. $\square$

## Proof of the grid corollary

Put $Q=2f^2-e^2$ and $D=4f^2-e^2$. Use the oblique coordinates

$$
(x,y)\longmapsto
\left(bx+\frac Q2y,\ \frac e2y\sqrt D\right).
$$

The unit tile has vertices $(0,0),(1,0),(0,1)$, and $\Delta_k$ has
vertices $(0,0),(k,0),(0,k)$. The quadratic form for squared lengths is

$$
g(x,y)=b^2x^2+bQxy+c^2y^2.
$$

The forced $b$-row consists of

$$
P_i=\{(i-1,0),(i,0),(i-1,1)\},\qquad 1\le i\le k.
$$

At $Y_M=(M,0)$, $1\le M\le k-1$, the adjacent row tiles leave an angle
$\pi-\alpha-\gamma=\beta$. It must be filled by one $\beta$ tile.
There are just two placements, corresponding to the two orders of its
flanks $a,c$:

$$
\{Y_M,(M-1,1),(M,1)\}
\quad\text{or}\quad
\{Y_M,(M-f/e,f/e),(M,e/f)\}.
$$

The second has negative $x$ at one vertex whenever $M<f/e$, so it is
not contained in $\Delta_k$. Under $k\le\lceil f/e\rceil$ every
$M\le k-1$ satisfies this strict inequality.

For the other range $k\le e$, use the following geometric lemma.

**Protected mismatch lemma.** Suppose an internal ray starts on the
boundary of a convex tiled triangle at a vertex of its two adjacent
tiles, with an $a$-edge on one bank and a non-$a$ edge on the other.
Assume every tile-angle fan summing to $\pi$ has an even number of
$a$-incidences. Then some internal straight segment has whole-edge
partitions on both banks, giving

$$
na=Aa+Bb+Cc,\qquad n\ge1,\quad B+C>0.
$$

Here an $a$-incidence is a tile corner incident to its $a$-edge. In the
Group-1 setting every $\pi$-fan has exactly two: both
$\alpha+\beta+\gamma$ and $3\alpha+2\beta$ do.

For completeness, suppose no such segment exists. Call a mismatch start
protected when its backward ray lies outside the target or inside a
tile; it is then the left endpoint of its straight skeleton component.
From any protected start follow the consecutive whole $a$-edges on its
$a$-bank. There can be no common endpoint of the two bank partitions:
the initial non-$a$ edge and the chains up to that endpoint would give
the displayed relation. The $a$-run must therefore end at a point $X$
strictly inside an opposite tile edge, where its own bank changes from
$a$ to non-$a$. It cannot end the whole straight component, since the
opposite edge continues.

At $X$ the opposite tile spans a half-disk. The remaining $\pi$-fan has
exactly one $a$-incidence on its two boundary rays. By the even-fan
assumption at least one internal ray is an $a$/non-$a$ mismatch. Its
backward ray enters the spanning tile, so it is a new protected start.
This gives a directed link from the preceding protected start to $X$,
and an outgoing link from every link head.

Every head has at most one incoming link. A head lies strictly inside a
spanning tile edge; another supporting line through it would enter that
tile. Along the one possible line, only one direction ends an $a$-run
at a transition to non-$a$, and its protected, left-maximal start is
unique. No link can end on the target boundary: its spanning edge and
the opposite fan require both sides of the line locally inside the
target. Thus the original boundary source has no incoming link. In the
finite directed graph of these links, a path starting there can neither
stop nor enter a cycle, since a first repeated vertex would have two
incoming links. This contradiction proves the lemma. This is Paliy's
geometric argument specialized only at its even-fan hypothesis.

In the reflected placement at $Y_M$, the ray towards $(M-1,1)$ has
the $a$-edge of $P_M$ on one bank and the $c$-edge of the reflected tile
on the other. It is a boundary source of this kind. The short-$a$
arithmetic applied with $j=n-A>0$ forces $j\ge f$, hence the lemma's
segment has length at least

$$
na\ge fa=ec.
$$

But the diameter of $\Delta_k$ is $kc$. When $k<e$ this is too small.
At $k=e$, equality would require the segment to be the unique longest
side of $\Delta_k$: the diameter of a scalene triangle with unique
longest side $c$ is attained only by that side's endpoints. An exterior
side cannot have tiles on both banks. Thus the reflected placement is
impossible also when $k=e$.

In either range every row gap is standard. Removing the resulting strip
of $2k-1$ tiles leaves a translate of $\Delta_{k-1}$, to which the same
range condition applies. Induction from $k=1$ proves the corollary.
$\square$

## What can fit beyond the corollary

The reflected placement cannot be excluded by containment alone once
$M>f/e$. More strongly, suppose

$$
\lfloor f/e\rfloor+2\le M\le k-2,\qquad k\le f.
$$

Take the entire ordinary boundary collar of $\Delta_k$: the $6k-9$
tiles outside the inner triangle
$I=\{(1,1),(k-2,1),(1,k-2)\}$. Replace the downward tile at $Y_M$ by
the reflected placement above. All these tiles remain congruent,
contained and pairwise interior-disjoint, and every external side word
remains the ordinary one.

To check nonoverlap, write $A=(M-f/e,f/e)$ and $B=(M,e/f)$. The vertex
$A$ is strictly inside $I$: $A_x>1$, $A_y>1$ and $A_x+A_y=M<k-1$.
Throughout the reflected tile, $x>1$ and $x+y<k-1$, so it misses the
other two collar strips. In $y\le1$ it lies inside the original
downward tile: its left edge is $x+y=M$ and its right edge is at or to
the left of $x=M$. Above $y=1$ it lies in $I$. Thus it meets no retained
collar tile in its interior. Its area equals that of the removed tile.

The remaining hole has $(k-3)^2$ tile areas and boundary, with duplicate
vertices omitted,

$$
(1,1),\ (M-1,1),\ A,\ B,\ (M,1),\ (k-2,1),\ (1,k-2).
$$

Examples are $(e,f,k,M)=(3,7,7,4)$ and $(4,9,9,5)$, leaving respectively
$16$ and $36$ tile areas. The retained
[evidence](evidence/main.py) regenerates these partial configurations and
checks their geometry exactly.

These are **partial placements**, not full tilings. They refute only
the shortcut that the proved outer words and local nonoverlap already
force an ordinary collar. They do not refute grid rigidity for full
tilings. Deciding whether a reflected remainder can be filled is the
missing global step.

## Scope and remaining link

The theorem concerns targets similar to the tile, whose counts are
already squares. Its relevance to W and beta targets is as a possible
lemma about a subregion. One must first prove that the required inflated
triangular subregion is present and separated by actual tile edges.
An arbitrary cross-section or a run of boundary tiles does not supply
that extraction theorem. Even after extraction, the general $c$-side
possibilities with $q>0$ and nonstandard interiors outside the corollary
remain open here.

The proof and bounded evidence are author checks, not independent
verification. They do not decide $W_4(2,5)$, $W_4(3,5)$,
$T_3(1,4)$ or the exact spectrum of any additional nonclassical row.
