---
name: ramsey_theory/fraser_2026_rainbow_hexagons/in_answer_set_of_peels_to_triangle_graph
title: "inAnswerSet_of_peelsTo_triangleGraph. Triangle cores"
desc: |
  Fraser states the rainbow property for a triangle with attached trees,
  separate forest components and isolated vertices.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** [[ramsey_theory/fraser_2026_rainbow_hexagons/_index|Fraser]],
`lean/Erdos811/General/TriangleCore.lean`,
`inAnswerSet_of_peelsTo_triangleGraph`, considers a finite simple graph
$G$ with $m$ edges from which successive deletions of pendant edges leave
one triangle and isolated vertices. For sufficiently large $d$ every
balanced $m$-coloring of $K_{md+1}$ is claimed to contain a rainbow $G$.

**Proof pointer.** The file applies the triangle result for at least three
colors and transfers it back along the edge deletions.

**Read status.** Claims checked on 2026-12-20 against the declaration,
its proof outline and the definitions in `Basic.lean` and `Pendant.lean`.
No build or replay here.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|#811]]. Covers precisely the
  family with triangle 2-core.
