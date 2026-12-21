---
name: ramsey_theory/6l5uar_2026_erdos_811/theorem_1_2
title: "Theorem 1.2. Graphs with up to six edges"
desc: |
  The preprint claims the rainbow property for all 45 graphs with one to
  five edges and for 63 of the 68 graphs with six edges, up to isomorphism
  and without isolated vertices.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** [[ramsey_theory/6l5uar_2026_erdos_811/_index|Version 1.0.0]],
Theorem 1.2 (p. 3) and Table 1 (p. 4), consider finite graphs without
isolated vertices. For $1\le m=e(G)\le5$, all 45 isomorphism types are
claimed to occur rainbow in every balanced $m$-coloring of $K_{mt+1}$
for sufficiently large $t$.

At $m=6$ the paper claims this for the 63 types other than $K_4$,
$K_{2,3}$, $C_6$, $2K_3$ and the bowtie (two triangles sharing one
vertex). It cites Clemen and Wagner for the negative case $K_4$ and
leaves the other four undecided in this version.

**Proof pointer.** Table 1 groups the positive six-edge cases by 2-core.
The six rows covered by
[[ramsey_theory/6l5uar_2026_erdos_811/theorem_1_3|Theorem 1.3(i)]]
contribute $34+16+7+3+2+1$ types.

**Read status.** Claims checked on 2026-12-20 against pp. 3--4.
The enumeration and certificates were not checked.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]]. Classifies all
  graphs with up to five edges under the paper's conventions.
