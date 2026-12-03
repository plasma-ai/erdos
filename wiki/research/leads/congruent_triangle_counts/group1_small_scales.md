---
name: research/leads/congruent_triangle_counts/group1_small_scales
title: Group-1 Targets Below the Scale f
desc: |
  The attack on the small scales of the W and beta rows: the statement
  to prove, the edge arithmetic of the tile, the one-side results it must
  go beyond, computations on the first open instances, and a two-side
  attempt at the scale f-1 with its post-mortem, including the scale-two
  instances where a forced side word makes the search decisive.
created: 2026-10-22T19:40:00Z
updated: 2026-11-29T01:44:01Z
---

# Group-1 Targets Below the Scale f

***

This page carries the first attack of
[the proof sketch](_index.md) for
[[problems/discrete_geometry/E0634/_index|Problem 634]]. Its results are
author-recorded by Plasma AI and unreviewed.

## Statement

Fix coprime integers $1\le e<f$ and the tile
$(a,b,c)=(ef,\,f^2-e^2,\,f^2)$, with angles $\alpha,\beta,\gamma$ opposite
$a,b,c$, so that $3\alpha+2\beta=\pi$, $\gamma=2\alpha+\beta$ and
$\sin(\alpha/2)=e/(2f)$. For $M\ge1$ let $W_M(e,f)$ be the triangle with
angles $(2\alpha,\beta,\alpha+\beta)$ and sides $M(eQ,\,fb,\,f^3)$ opposite
them, $Q=2f^2-e^2$, and let $T_M(e,f)$ be the isosceles triangle with
angles $(\beta,\beta,3\alpha)$, legs $Mf^3$ and base $MeP$, $P=3f^2-e^2$.
A tiling of $W_M(e,f)$ uses $QM^2$ tiles and a tiling of $T_M(e,f)$ uses
$PM^2$.

**Threshold conjecture.** $W_M(e,f)$, and likewise $T_M(e,f)$, has a tiling
by the tile exactly when $M\ge f$.

The direction $M\ge f$ is claimed for both targets and every member (the
constructions cited in [the row ledger](row_ledger.md)). The converse is
claimed for $W$ when $e\in\{1,f-1\}$, and for both targets in the ranges
recorded there. By Bonfioli's strip proposition, the converse for $W$ and a
member with $2\le e\le f-2$ is equivalent to the single statement

$$
W_{f-1}(e,f)\ \text{has no tiling},
$$

and for $T$ and $e=1$ it is equivalent to $T_{f-1}(1,f)$ having no tiling.
These two families are the targets of the attack.

## The arithmetic of the edges

Every relation $xa+yb+zc=0$ with integers $x,y,z$ is a combination of
$(f,0,-e)$ and $(e,f,-f)$, that is, of $fa=ec$ and $ea+fb=fc$ (Beeson and
Roșu, the lemma on the relation lattice, with $(m,k)=(e,f)$). Consequently,
for $1\le j<f$: $ja$ and $jb$ have no other decomposition into edges, and a
decomposition of $jc$ contains no $b$. A side of integer length $n$ with $y$
edges $b$ satisfies $ye^2\equiv-n\pmod f$. These facts drive every known
exclusion below the scale $f$.

## What the one-side arguments give, and why they stop

Bonfioli's runs-on-a-side theorem forces, on a side whose corners carry the
angles $\beta,\beta$ or $\alpha+\beta,\beta$, a run of $f$ consecutive
translates of one tile with its side $c$ on the side. On the side of
$W_M(e,f)$ opposite $2\alpha$ (length $MeQ$) the count of $b$-edges is
$y\equiv Me\pmod f$; if $Me<f$ then $y\ge Me$ and at most $Me<f$ edges $c$
fit, a contradiction. At $M=f-1$ and $e\ge2$ the side admits words with
$f$ consecutive letters $c$; for the member $(2,5)$ the side has length
$368$ and its words $(x,y,z)$ (numbers of $a$, $b$, $c$ edges) with
$z\ge5$ are $(18,3,5)$, $(13,3,7)$, $(8,3,9)$, $(3,3,11)$, $(5,8,6)$ and
$(0,8,8)$. So a contradiction at $M=f-1$ must use two sides together or the
interior.

## A difference between the scales $M<f$ and $M=f$

**Lemma (an $a$-edge on the side from $2\alpha$ to $\alpha+\beta$).** If
$1\le M<f$ and $W_M(e,f)$ is tiled, then its side of length $Mfb$, from the
corner $2\alpha$ to the corner $\alpha+\beta$, carries at least one edge $a$.

*Proof.* Let the side carry $x,y,z$ edges $a,b,c$. Since $Mfb\equiv0$ and
$ye^2\equiv-Mfb\pmod f$, $y=mf$ for an integer $0\le m\le M$. Dividing
$Mfb=x\,ef+mf\,b+z\,f^2$ by $f$ gives $xe+zf=(M-m)b$. With $M'=M-m$ and
$b\equiv-e^2\pmod f$ this reads $xe\equiv-M'e^2$, and since $e$ is
invertible modulo $f$, $x\equiv M'(f-e)\pmod f$. If $M'=0$ the side carries
no edge $c$, which is
impossible: every side of a tiled target carries an edge $c$, because an
$a$ or $b$ edge on a side has the obtuse angle $\gamma$ at one end, no
corner of the target shows $\gamma$, and no point of a side shows two
angles $\gamma>\pi/2$ (Beeson and Roșu, second paragraph of their two-$c$
lemma). So $1\le M'\le M<f$, and since $\gcd(f-e,f)=1$, $M'(f-e)\not\equiv0
\pmod f$, whence $x\ge1$. $\square$

At $M=f$ the seed tiling (Beeson's, as written by Paliy) has no edge $a$ on
this side: its side words are $b$ edges $c$ on the side from $2\alpha$ to
$\alpha+\beta$, $f^2$ edges $c$ on the side from $2\alpha$ to $\beta$, and
$a$ edges $c$ followed by $b$ edges $a$ on the third side. Its pieces are two
copies of the tile at scale $b$ meeting at the corner $2\alpha$ as mirror
images in their common side, one copy at scale $a$, and a parallelogram of
$a\times c$ cells. The lemma does not exclude anything by itself: the strip
constructions above the threshold also lay edges $a$ on that side. It records
where a proof must use the scale.

## Computations

An exact-geometry search was written for these targets: corner-filling
branching with the six placements at a convex corner of the uncovered region,
pruning by the angle sums at every vertex (each free sector must be a
nonnegative combination of $\alpha,\beta,\gamma$), by the lengths of boundary
runs clamped at two convex corners (they must lie in the semigroup
$\langle a,b,c\rangle$), with conflict-directed backjumping, recorded
nogoods and a one-step lookahead. It runs in double precision; a tiling it
finds is a candidate to be checked exactly, and a refutation is exploratory,
not a certificate. On instances decided in the literature it agrees with
every verdict tried: it finds the tilings with $28$, $44$, $63$, $77$, $88$,
$99$, $126$, $143$, $207$, $234$ and $264$ tiles and refutes the targets of
$21$, $60$ (tile $(3,5,7)$), $56$ (tiles $(7,8,13)$ and $(6,5,9)$) and $92$
(tile $(6,5,9)$) in seconds to a minute. It did not finish the refutations of
$T_2(1,3)$, $T_2(1,4)$ and $T_2(3,4)$ ($104$, $188$, $156$ tiles) in runs of
fifteen minutes each, which the search certificates of Bonfioli settle; and
in runs of a few minutes of processor time it found no tiling of the
threshold targets $W_5(2,5)$ ($1150$ tiles) and $W_4(1,4)$ ($496$), which
exist. So at the sizes of the open
instances ($351$ to $736$ tiles) a failure of this search to find a tiling
carries no information, and a refutation needs either a much stronger
search or structural input.

## Post-mortem of the one-side attempt

*Target.* The single exclusion $W_{f-1}(e,f)$ for
$2\le e\le f-2$, which by Bonfioli's strip proposition would complete the W
row with the exact spectrum $\{(2f^2-e^2)t^2:\ t\ge f\}$.

*What was tried.* (1) Counting on single sides at $M=f-1$: every side admits
words compatible with the runs-on-a-side theorem and the corner-run
proposition, as Bonfioli's own word census for $f\le40$ shows; the only new
fact found is the lemma above, which forces an edge $a$ on the side from
$2\alpha$ to $\alpha+\beta$ at every scale below $f$ and is compatible with
tilings above the threshold. (2) Comparison with the threshold seed: below
$f$ the seed's pieces (copies of the tile at scales $a$ and $b$) do not fit,
but no argument shows that a tiling must contain such pieces. (3) Search:
the engine described above is at least an order of magnitude too weak for
the open instances, and its failures to find tilings are uninformative at
that size.

*Where it broke.* Every available exclusion is local: one side, or one
corner, or one lattice triangle forced above a run. The open cases admit
locally consistent configurations on every side, and the obstruction, if
the threshold conjecture holds, is global.

*What it taught.* A proof needs a forced-patch or wall theorem that links
two sides through the interior, or a uniform lower bound on target size of
the kind stated in Bonfioli's size conjecture (the longest side of a tiled
target is at least $c^2$). Since $c^2=f^4$, that conjecture gives exactly
$M\ge f$ whenever the longest side of the target is the side $Mf^3$, which
holds for $W_M(e,f)$ when $e(2f^2-e^2)\le f^3$ and for $T_M(e,f)$ when
$e(3f^2-e^2)\le f^3$; for thicker members it gives a bound below $f$ (for
example $M\ge12$ for $W_M(11,13)$, and $M\ge3$ for $T_M(3,4)$).
Retrying the same one-side counting is pointless; the next attempt should
either prove a two-side statement (for instance that the run of $f$ equal
tiles forced on the side opposite $2\alpha$ and the edge $a$ forced on the
side from $2\alpha$ to $\alpha+\beta$ cannot coexist below the threshold) or
attack the size conjecture directly, starting from the equality cases $28$,
$234$ and $752$, in which a side of length exactly $c^2$ consists of $f^2$
edges $c$.

## The two-side attempt at the scale $f-1$

*Target.* The exclusion of $W_{f-1}(e,f)$, $2\le e\le f-2$, by combining the
forced structures on two sides of the target.

*What the sides force at $M=f-1$.* Nothing that is not already present
above the threshold. On the side $AQ$ (length $(f-1)fb$) a word without
edges $b$ has $x\equiv e\pmod f$ edges $a$, so at least $e$ of them, and at
most $f^2-f-e^2$ edges $c$; since $f^2-f-e^2\ge f$ for $e\le f-2$, both
alternatives of Bonfioli's corner-run proposition (an $f$-run somewhere, or
a run at $A$ of length between $e+1$ and $f-1$ with a mirror pair) remain
open. The side $AB$ (length $(f-1)f\cdot c$) admits the word of $(f-1)f$
edges $c$, and the side $QB$ admits words with $f$-runs as soon as
$Me\ge f$. A census over all members with $f\le40$ and all scales below $f$
not excluded by Bonfioli's one-side corollaries (9492 instances; an author
computation, not retained) finds the
word on $AQ$ forced into the mirror alternative in 205 instances, never at
$M=f-1$, and one further exclusion by the same count, $W_2(3,5)$, which is
Bonfioli's own; in the other 9286 instances each of the three sides admits a
word with at least $f$ edges $c$.

*How far the forced patches reach.* Above a run of $f$ equal tiles laying
$c$ on a side, the run lemmas force at most the lattice triangle of scale
$f$. Its height is $e/(fM)$ of the target's height over $QB$, $f^2/(QM)$
over $AB$, and $b/(QM)$ over $AQ$, so less than $1/M$, and the position of
the run along its side is not pinned. Two such patches meet only
near a corner, and the local configurations at a corner do not depend on
$M$: the scale enters only through the side-length arithmetic above, which
at $M=f-1$ permits every corner configuration that occurs above the
threshold.

*Where two sides do bite.* In the instances where $AQ$ is forced into the
mirror alternative the word on $AQ$ is rigid. At $M=2$ these are the open
instances $W_2(e,f)$ with $f/2<e<2f/3$: there $AQ$ carries exactly
$2(f-e)$ edges $a$ and $2(f-e)$ edges $c$ and no edge $b$ (a word with
$m\ge1$ groups of $f$ edges $b$ has at most $f-e<e+1$ edges $c$), and it
begins at $A$ with a run of at least $e+1$ tiles $C_1$, at least $e+2$ when
$a<b$, whose first tile and the tile beside it at $A$ are mirror images in
their common edge $b$. When that lower bound equals $2(f-e)$ the whole word
is forced: the $2(f-e)$ tiles laying $a$ need distinct non-corner junctions
for their angles $\gamma$, and only $2(f-e)$ junctions remain after the run,
so the word is $C_1^{2(f-e)}A_2^{2(f-e)}$; this happens for $(4,7)$,
$(5,8)$, $(7,11)$, $(8,13)$ and $(9,14)$, among others. With the forced
tiles placed, the search refutes $W_2(4,7)$ ($328$ tiles) in nine minutes
and $W_2(5,8)$ ($412$ tiles) in eleven (exploratory floating-point verdicts,
conditional on the corner-run proposition, which is a theorem of Bonfioli's
Lean development and has not been audited outside that project). A control
run, with the tiles laid on $AQ$ by the verified $224$-tiling of $W_4(2,3)$
placed in advance, completes a tiling in two seconds. In the deepest
partial tiling of $W_2(4,7)$ found by a two-minute run, the region near the
corner $B$ is filled by large lattice patches and the uncovered part lies
along $AQ$, above the run at $A$ and the tiles laying $a$. So at scale $2$
the refutations rest on the rigidity of the word on $AQ$, which is absent at
$M=f-1$.

*Post-mortem.* The attempt targeted the single exclusion that would close
the W row. It failed because at $M=f-1$ the available forcing (runs of
$f$ equal tiles, a mirror pair at $A$, at least one edge $a$ on $AQ$) is
compatible with every local configuration that occurs in the tilings above
the threshold, and the forced patches are too small and too mobile to meet
away from the corners. This is a judgment about these methods, not an
obstruction to the statement. What would reopen the angle: a forcing
principle that pins the runs (for example, that the run of $f$ equal tiles
on $QB$ ends at a corner) or lengthens them (runs of order $f^2$ rather than
$f$), or a structure theorem for the tilings of $W_M$; the tiling of
$W_4(2,3)$ with $224$ tiles shows that such a theorem must allow assemblies
other than the seed, the collars and the strips (see the proof sketch). The scale-two results above
are kept as cases where the method works; they do not move the threshold of
any member, since for every member the threshold is decided at $M=f-1$.

## Boundary rigidity in an inflated subregion

The [inflation boundary theorem](inflation_boundary.md) proves that a
tiled $k$-fold copy of the Group-1 tile, for $k\le f$, has pure $a$- and
$b$-sides and single corner tiles. Its transverse $a$-side alternative is
excluded uniformly. It is entirely the ordinary grid for
$k\le\max\{e,\lceil f/e\rceil\}$. This is an auxiliary theorem for
similar targets, not a threshold theorem for $W_M$ or $T_M$.

The [structural post-mortem](structural_postmortems.md) identifies the
two missing bridges: extracting such a region along actual tile edges
inside an arbitrary W or beta tiling, and controlling reflected row
gaps beyond that grid range. Neither follows from the boundary run
conditions above. The first threshold targets remain undecided.
