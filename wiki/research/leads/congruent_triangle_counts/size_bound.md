---
name: research/leads/congruent_triangle_counts/size_bound
title: The Size Bound and Its Tests
desc: |
  Bonfioli's conjectured size bound (a tiled target has a side at least c^2
  long): its consequences row by row, the cases where it is proved, a
  search for counterexamples among the small targets it forbids, why the
  character identities of the current fall short of it, a false
  strengthening, and the post-mortem of the attempt to prove it.
created: 2026-10-22T22:30:00Z
updated: 2026-11-29T01:44:01Z
---

# The Size Bound and Its Tests

***

This page belongs to [the proof sketch](_index.md) for
[[problems/discrete_geometry/E0634/_index|Problem 634]]. Its results are
author-recorded by Plasma AI and unreviewed; the search outcomes quoted are
exploratory floating-point results, not certificates.

## Statement

**Conjecture (Bonfioli's size bound).** Let a tile have coprime integer
sides $(a,b,c)$ with $c$ the longest, an angle that is an irrational
multiple of $\pi$, and no right angle. If a triangle not similar to the tile
is cut into congruent copies of it, then the longest side of the triangle is
at least $c^2$.

It is stated in Bonfioli's main paper (2026-10-14), with equality in the
threshold tilings with $28$, $234$ and $752$ tiles, and claimed there as
proved for the
targets $W_M(1,f)$ and $W_M(f-1,f)$, for the members $(1,2)$ and $(1,3)$ of
the Group-1 rows at every scale, for the equilateral targets of $(3,5,7)$ up
to side $60$, and for the theta targets of the members $(1,f)$.

## What it would give

Write the target sides at scale $t$ as $t$ times the displayed integral triple of
[the row ledger](row_ledger.md); the bound says $t\cdot(\text{longest
entry})\ge c^2$.

| Row | Lower bound on $t$ | Known threshold, where decided |
| --- | --- | --- |
| W | $t\ge f^4/\max(f^3,\,e(2f^2-e^2))$, which forces $t\ge f$ when $e(2f^2-e^2)\le f^3$ and for $e=f-1$ | $f$ for $e=1$ and $e=f-1$ |
| beta | $t\ge f^4/\max(f^3,\,e(3f^2-e^2))$, which forces $t\ge f$ when $e(3f^2-e^2)\le f^3$ | $f$ for $(1,2)$, $(1,3)$, and $(2,3)$, where the bound gives only $t\ge2$ |
| theta | $t\ge f^3/(f^2-e^2)$ | $4$ for $(2,3,4)$, where the bound gives $3$ |
| equilateral, $2\pi/3$ | $t\ge1+a/b+b/a$, so $t\ge4$ always | $4$ for $(3,5,7)$ |
| F1 | $t\ge1+a^2/(b(a+b))$, so $t\ge2$ always | |
| I120 | $t\ge c^2/(b(a+2b))$, so $t\ge2$ exactly when $a>b$, and $t\ge3$ when $a/b>(1+\sqrt{13})/2$ | at least $3$ for $(5,3,7)$ |
| F2, F3, F4 | none: at $t=1$ the targets have a side $c^2$ or $c(a+b)>c^2$ | $1$ for $(3,5,7)$ |
| double angle $(u^2,v^2-u^2,uv)$ | $t\cdot b\max(u,v)\ge\max(uv,b)^2$ | none known |

So the bound alone would settle the lower half of the W threshold for the
members with $e(2f^2-e^2)\le f^3$ or $e=f-1$, and of the beta threshold for
the members with $e(3f^2-e^2)\le f^3$; with Paliy's constructions at all
scales $t\ge f$ this would give exact spectra for those members. It
is not sharp in every row: it allows the theta target of $(2,3,4)$ at $t=3$
and the I120 target of $(5,3,7)$ at $t=2$, which have no tiling.

## A search for counterexamples

A tiling of any target the bound forbids would refute it. The search engine
of [the Group-1 page](group1_small_scales.md) found none among these
forbidden targets, each searched to exhaustion (exploratory floating-point
verdicts):

- F1 at $t=1$: $(3,5,7)$ on $(15,35,40)$ ($40$ tiles); $(5,3,7)$ on
  $(15,21,24)$ ($24$ tiles);
- equilateral at $t=1$: $(5,16,19)$ on side $80$;
- double angle $(4,5,6)$ at $t=2$ ($20$ tiles); $(9,7,12)$ at $t=2,3,4$
  ($28$, $63$, $112$ tiles); $(16,9,20)$ at $t=2$ ($36$ tiles);
- I120 $(16,5,19)$ at $t=1$ ($130$ tiles).

Among targets the bound allows, it also found no tiling of the I120 target
of $(3,5,7)$ at $t=1$ ($65$ tiles) and of the double-angle target of
$(4,5,6)$ at $t=3$ and $t=4$ ($45$ and $80$ tiles). The case $t=3$ is the
only candidate for a $45$-tiling in the double-angle row, whose existence
Beeson's isosceles paper leaves open (its smallest known tiling has $1125$
tiles); the search suggests that there is none.

## The character identities give only $L\ge c+|a-b|$

For a tile with an angle $2\pi/3$ Paliy's directional current assigns to a
tiling the integers $D$ and $D_*$, sums of $\pm1$ over the tiles, so that
$|D|,|D_*|\le n$, and relates them to the boundary. On an equilateral target
of side $L$ every boundary edge lies in one direction class, and the summed
and alternating identities of the current read

$$
(c-d)D=3L,\qquad (c+d)D_*=-3L,\qquad d=a-b.
$$

They give the divisibility $ab\mid L$ (as $(c-d)(c+d)=3ab$), and with
$n=L^2/(ab)$ the inequalities $|D|,|D_*|\le n$ give only
$L\ge 3ab/(c-|d|)=c+|a-b|$. So these two identities cannot reach $c^2$;
the full directional current adds further linear equations, but Bonfioli's
blindness results and Paliy's formal inventories for the scale-one Group-1
candidates and for $4830$ indicate that such data pass at the small scales
too (recorded on [the proof sketch](_index.md)). Paliy's bound
$n\ge2c^2$ for regions whose boundary consists of whole edges $c$ of one
direction class uses that hypothesis essentially: it forces the boundary
current to be a multiple of $3abc$.

## A false strengthening

In the equality cases the long side consists of $c$ edges of length $c$. The
stronger statement that some side of every tiled target carries at least $c$
edges of length $c$ is false. In the tilings re-checked for the row ledger (an
author count, not retained), with $240$ tiles of
$(3,5,7)$ (side $60$), $330$ tiles of $(7,8,13)$ and $320$ tiles of $(6,5,9)$
the sides carry at most $5$, $7$ and $7$ such edges, against $c=7$, $13$ and
$9$. The bound, if true, is a statement about length, not about counts.

## Post-mortem of this attempt

*Target.* A proof of the size bound, or of a family of its cases not
already known.

*What was tried.* The tests above, which support the bound and show that
it is not sharp; the character identities of the current, which provably
fall short; the count strengthening, which is false; and the decomposition
of the F1 target
at scale $t$ into an equilateral triangle of side $abt$ and the tile at scale
$bt$, which reduces F1 tilings respecting that cut to equilateral tilings but
says nothing about other tilings.

*Where it broke.* The claimed size-type bounds need a boundary of one class
(Paliy) or a forced run on one side (Bonfioli). A general target mixes
classes on every side, and the information that would give $c^2$ is
positional. The bound implies the lower half of the open Group-1 thresholds
for the members above and the exclusion of the equilateral triangle of side
$45$ for $(3,5,7)$, which took a search of more than a million exact nodes;
any proof has to be strong enough to replace such searches.

*What it taught, and whether to retry.* Retrying with invariants or counts
is pointless. A viable retry would extend Paliy's one-class theorem to
boundaries with a bounded number of class changes, with a loss controlled
by those changes, and then show that some side of a tiled target, or some
wall inside it, has few changes; neither step is available now. The attack
therefore moves to the two-side forced-patch argument for $W_{f-1}(e,f)$.
