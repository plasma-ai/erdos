---
name: ramsey_theory/6l5uar_2026_erdos_811
desc: |
  The author posting as 6l5uar claims a classification through five edges,
  many six- and seven-edge cases, families with specified 2-cores and
  counterexamples from lexicographic products and cyclic colorings.
license: MIT
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# ramsey_theory/6l5uar_2026_erdos_811

[[ramsey_theory/_index|..]]

[[ramsey_theory/6l5uar_2026_erdos_811/c6_m7|c6_m7]]: The supplement claims a rainbow six-cycle in every balanced
seven-coloring with color degree at least 19.

[[ramsey_theory/6l5uar_2026_erdos_811/c6_m8_plus|c6_m8_plus]]: The supplement claims a rainbow hexagon at color degree 6722 or more
for eight colors and at 42 or more for nine colors.

[[ramsey_theory/6l5uar_2026_erdos_811/c8_m8|c8_m8]]: The supplement claims a rainbow eight-cycle in every balanced
eight-coloring of color degree at least 17863.

[[ramsey_theory/6l5uar_2026_erdos_811/ck_uniform|ck_uniform]]: The supplement claims rainbow cycles of length $k\ge7$ in sufficiently
large balanced colorings with at least $2k-6$ colors.

[[ramsey_theory/6l5uar_2026_erdos_811/core6_222233a|core6_222233a]]: The supplement claims that a balanced seven-coloring of color degree
at least 20 forces a rainbow pentagon and triangle sharing an edge.

[[ramsey_theory/6l5uar_2026_erdos_811/has_rainbow_c7_m11|has_rainbow_c7_m11]]: The supplement claims that a balanced eleven-coloring of color degree
at least 77 forces a rainbow seven-cycle.

[[ramsey_theory/6l5uar_2026_erdos_811/k23_m6|k23_m6]]: The supplement claims that color degree at least 1048 suffices for a
rainbow $K_{2,3}$ in a balanced six-coloring.

[[ramsey_theory/6l5uar_2026_erdos_811/k3c4_m7|k3c4_m7]]: The supplement claims a rainbow $K_3\sqcup C_4$ in every sufficiently
large balanced seven-coloring.

[[ramsey_theory/6l5uar_2026_erdos_811/lemma_2_2|lemma_2_2]]: A rainbow subgraph extends through leaves and isolated edges once the
color degree is at least one less than the final vertex count.

[[ramsey_theory/6l5uar_2026_erdos_811/proposition_2_6|proposition_2_6]]: The preprint claims a rainbow $C_k$ for $k\ge4$ and at least $2k-2$
colors at color degree at least $\max(1,2k-9)$.

[[ramsey_theory/6l5uar_2026_erdos_811/theorem_1_2|theorem_1_2]]: The preprint claims the rainbow property for all 45 graphs with one to
five edges and for 63 of the 68 graphs with six edges, up to isomorphism
and without isolated vertices.

[[ramsey_theory/6l5uar_2026_erdos_811/theorem_1_3|theorem_1_3]]: The preprint gives positive families by specifying the core left after
repeatedly deleting vertices of degree at most one.

[[ramsey_theory/6l5uar_2026_erdos_811/theorem_1_6_ii|theorem_1_6_ii]]: The preprint claims balanced seven-colorings on powers of eight with no
rainbow pair of disjoint triangles and no rainbow bowtie.

[[ramsey_theory/6l5uar_2026_erdos_811/theorem_1_7|theorem_1_7]]: The preprint claims exclusions for complete tripartite graphs with
equal parts of size at least seven, cliques of order at least eleven
and sufficiently dense graphs satisfying a percolation condition.

***

6l5uar (account), *Sharp Thresholds, Exact Finite-Graph Certificates, and
Structural Obstructions for Erdős Problem #811*, `paper/erdos811.pdf` in
[version 1.0.0](https://doi.org/10.5281/zenodo.24894621),
6 December 2026, with
[Lean and certificate files](https://github.com/6l5uar/erdos-811/tree/v1.0.0).
The paper (p. 24) acknowledges AI assistance in searches, drafting and
formalization. The Zenodo record and archive's `LICENSE` give the MIT
license (read 2026-12-20). The later revisions below have the same license
file. No file of this source is held.

For [[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]], write $m=e(G)$
and $n=mt+1$. A balanced coloring gives every vertex exactly $t$ neighbors
in each color. The paper assumes finite graphs without isolated vertices.
It calls $G$ positive if every such coloring has a rainbow $G$ for all
sufficiently large $t$.

- [[ramsey_theory/6l5uar_2026_erdos_811/theorem_1_2|Theorem 1.2]]
  counts the positive cases through six edges.
  [[ramsey_theory/6l5uar_2026_erdos_811/theorem_1_3|Theorem 1.3]] gives
  thresholds by 2-core, using
  [[ramsey_theory/6l5uar_2026_erdos_811/lemma_2_2|greedy extension]].
  [[ramsey_theory/6l5uar_2026_erdos_811/proposition_2_6|Proposition 2.6]]
  treats longer cycles with surplus colors.
- [[ramsey_theory/6l5uar_2026_erdos_811/theorem_1_6_ii|Theorem 1.6(ii)]]
  claims seven negative cases at seven edges.
  [[ramsey_theory/6l5uar_2026_erdos_811/theorem_1_7|Theorem 1.7]]
  gives a general exclusion criterion by random cyclic colorings.

**Supplement.** Separate from the paper, `research/v1_5/README.md` in
the repository records further claims. The
[7 December revision](https://github.com/6l5uar/erdos-811/blob/86c4d50034cf7c27ebc8ead0ec678b8362e383cc/research/v1_5/README.md)
covers
[[ramsey_theory/6l5uar_2026_erdos_811/k23_m6|the complete bipartite graph]],
[[ramsey_theory/6l5uar_2026_erdos_811/k3c4_m7|two disjoint cycles]] and
[[ramsey_theory/6l5uar_2026_erdos_811/c6_m8_plus|the six-cycle with surplus colors]].
The
[12 December revision](https://github.com/6l5uar/erdos-811/blob/71c0da337bf91f56b6c7350606ac74b23e165fab/research/v1_5/README.md)
includes
[[ramsey_theory/6l5uar_2026_erdos_811/has_rainbow_c7_m11|the seven-cycle in eleven colors]].
The
[13 December revision](https://github.com/6l5uar/erdos-811/blob/5db4b4afd3ff44381bc9bcc787006103b23d3dde/research/v1_5/README.md)
adds
[[ramsey_theory/6l5uar_2026_erdos_811/c6_m7|seven colors for the six-cycle]],
[[ramsey_theory/6l5uar_2026_erdos_811/core6_222233a|a pentagon and triangle sharing an edge]],
[[ramsey_theory/6l5uar_2026_erdos_811/ck_uniform|further cycle families]] and
[[ramsey_theory/6l5uar_2026_erdos_811/c8_m8|the eight-cycle in eight colors]].
Dates refer to the commits in UTC.

**Read status.** Claims checked on 2026-12-20 against the indicated
statements, tables and selected proof steps. The paper reports a Lean
4.33.1 formalization of part of the results. Other bounds rely on separate
certificates. No formalization or certificate was replayed here.
