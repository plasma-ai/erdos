---
name: ramsey_theory/6l5uar_2026_erdos_811/theorem_1_6_ii
title: "Theorem 1.6(ii). Seven obstructions from Fano powers"
desc: |
  The preprint claims balanced seven-colorings on powers of eight with no
  rainbow pair of disjoint triangles and no rainbow bowtie.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** [[ramsey_theory/6l5uar_2026_erdos_811/_index|Version 1.0.0]],
Theorem 1.6(ii) (pp. 5--6), claims that for every $k\ge1$ the $k$-fold
lexicographic power of the difference coloring of $\mathbb F_2^3$ is
balanced on $K_{8^k}$ with seven colors and avoids both rainbow $2K_3$
and the rainbow bowtie. Thus it avoids seven seven-edge graphs without
isolated vertices.

- To $2K_3$ add a bridge, a leaf or a disjoint edge.
- To the bowtie add a leaf at the center, a leaf at another vertex or
  a disjoint edge.
- Take the join $K_1\vee P_4$, with $P_4$ a path on four vertices.

**Proof pointer.** The proof of part (ii) on p. 21 argues by induction
that each rainbow triangle has colors summing to zero. Two such triples
are lines of the Fano plane and meet in a color.

**Read status.** Claims checked on 2026-12-20 against the stated
obstruction and its proof outline. The census and Lean files were not
independently verified.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]]. The negative
  answers concern seven-edge extensions. A six-edge target would require
  six colors.
