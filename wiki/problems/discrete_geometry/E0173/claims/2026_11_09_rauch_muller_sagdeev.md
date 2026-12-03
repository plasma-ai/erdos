---
name: problems/discrete_geometry/E0173/claims/2026_11_09_rauch_muller_sagdeev
title: Rauch-Müller and Sagdeev, triangles with two sides in ratio √(7/3)
desc: |
  Till Rauch-Müller and Arsenii Sagdeev's unrefereed preprint, submitted to
  arXiv on 9 November 2026, claims that every two-coloring of the plane has a
  monochromatic congruent copy of every triangle with two sides in ratio
  $\sqrt{7/3}$ and of 32 listed triangles, by finite configurations on the
  triangular lattice. The claim is pending.
authors:
- Till Rauch-Müller
- Arsenii Sagdeev
status: claimed
claim: proved
scope: partial
published: 2026-11-09
submitted: null
links:
- url: https://arxiv.org/abs/2611.13066v1
  kind: preprint
  date: 2026-11-09
created: 2026-11-26T03:59:46Z
updated: 2026-11-26T05:27:43Z
---

***

**Claim.** Every two-coloring of the plane, with no regularity assumed, has
a monochromatic congruent copy of every triangle with sides $a$, $b$, $c$
and $b/a=\sqrt{7/3}$, and of each of $32$ listed triangles whose vertices lie
on the triangular lattice, among them the isosceles triangle with sides
$\sqrt3$, $\sqrt7$, $\sqrt7$. So none of these triangles is the exceptional
triangle of [[problems/discrete_geometry/E0173/_index|Problem 173]] for any
coloring. The preprint *Monochromatic or rainbow triangles in the triangular
lattice* (arXiv:2611.13066v1, the link), by Till Rauch-Müller and Arsenii
Sagdeev of the Karlsruhe Institute of Technology, states this as its Theorem
1, that $\mathbb R^2\xrightarrow{2}T(a,b,c)$ when $b/a=\sqrt{7/3}$, the arrow
meaning that every two-coloring of the plane has a monochromatic congruent
copy, and its Theorem 2, for the $32$ triangles of its set
$\mathcal A_{\mathrm M}$. Its Theorem 3, that every coloring of the plane
with any number of colors has a monochromatic or a rainbow copy of each of
$36$ listed triangles, answers in part a question of Gehér, Sagdeev and
Tóth, not this problem. The preprint says that "No AI assistance was used in
obtaining the results of this paper and in its writing".

**Covers.** The triangles with two sides in ratio $\sqrt{7/3}$, the third
side anywhere from $|a-b|$ to $a+b$ as the reduction the preprint uses
allows, and the $32$ listed triangles, and no other triangle: each has a
monochromatic congruent copy in every two-coloring of the plane. They are
contained in the statement of the accepted full claim of
[[problems/discrete_geometry/E0173/claims/2026_10_19_plasma_ai|Plasma AI]],
which covers every triangle that is not equilateral, at any real side
ratios. The preprint's argument does not use the transfers of October 2026
from arbitrary to measurable colorings: it works on finite sets of points of
the triangular lattice. It cites OpenAI's *The Euclidean plane is not
five-colorable* in its introduction, for the chromatic number of the plane,
and in its concluding remarks, which ask whether OpenAI's passage to
measurable colorings and Shkredov's Fourier criterion for measurable
two-colorings can be combined to prove the conjecture in full. A note added
says that after the write-up was completed the authors learned that a
complete solution had been announced in a GitHub repository on 19 October
2026, the repository plasma-ai/erdos-173 that it cites, and a footnote says
that "a similar strategy" seems to have been used there. The footnote also
reports that Anton Bernshteyn informed the authors in August 2026 that he and
Hemanshu Kaul "extended Shkredov's result and proved that every measurable
2-coloring of the plane contains a monochromatic copy of each
non-equilateral triangle", and that their manuscript, "also containing a
proof of" the conjecture, "is currently in preparation"
([[problems/discrete_geometry/E0173/claims/2026_11_09_bernshteyn_kaul|their claim page]]).

**Proof.** As the preprint gives it, Theorem 1 follows from the case of the
isosceles triangle with sides $\sqrt3$, $\sqrt7$, $\sqrt7$ by the corollary
of Theorem 1 of Erdős, Graham, Montgomery, Rothschild, Spencer and Straus
for isosceles triangles and by scaling. Section 4 gives a proof of that
case without computer assistance. A coloring with no monochromatic copy
has, by Theorem 1 of Erdős et al., no monochromatic equilateral triangle of
side $\sqrt3$ or $\sqrt7$; it has two points of different colors at
distance $4$, since a coloring that is not monochromatic has two points of
different colors at every distance; and the colors of further points of the
triangular lattice are then forced one by one until a monochromatic copy
appears. Theorem 2 is
computer-assisted: for each of the $250$ triangle shapes with vertices in a
finite patch of the lattice, a program using the z3 solver searches for a
distance $d\le12$ such that every two-coloring of a larger patch that gives
two points at distance $d$ different colors has a monochromatic copy, which
by the same observation gives a monochromatic copy in every two-coloring of
the plane. The program, in Python, is printed in the preprint's appendix; it
finds the $32$ triangles of Theorem 2 and $56$ triangles of the known
classes.

**Dating.** The page is dated 9 November 2026 by the arXiv record. The
abstract page, read on 2026-11-26, lists one version, v1, submitted at 18:47
UTC on 9 November 2026; the link is to that version. The preprint says that
it is a shortened version of the first author's master's thesis completed in
July 2026. A search of 2026-11-26 found no public copy of the thesis, and the
day it was public, if it was, is not on record.

**Standing.** Claimed. The preprint is unrefereed, and nothing of it was
checked here: neither the hand proof of Section 4 nor the program of the
appendix was read for correctness or run, and no outside review is known.

**Depends on.**
[[../library/discrete_geometry/erdos_1975_euclidean_ramsey_theorems_iii/theorem_1|Theorem 1 of Erdős, Graham, Montgomery, Rothschild, Spencer and Straus]],
which reduces a triangle to the equilateral triangles of its side lengths,
with its corollary for isosceles triangles.
