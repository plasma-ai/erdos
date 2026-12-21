---
name: ramsey_theory/fraser_2026_rainbow_hexagons/in_answer_set_of_peels_to_of_choose_two_lt
title: "inAnswerSet_of_peelsTo_of_choose_two_lt. Many edges outside a core"
desc: |
  Fraser states that a graph reduced to $H$ by leaf deletions has the
  rainbow property if its edge count exceeds $\binom{e(H)}2$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** In
[[ramsey_theory/fraser_2026_rainbow_hexagons/_index|Fraser's repository]],
`lean/Erdos811/General/UnionBound.lean`,
`inAnswerSet_of_peelsTo_of_choose_two_lt` takes finite simple graphs
$G,H$ on the same vertices. Suppose $H$ results from $G$ by successive
deletions of pendant edges, keeping the vertices. If
$m=e(G)>\binom{e(H)}2$, every balanced $m$-coloring of $K_{md+1}$ for
all sufficiently large $d$ is claimed to have a rainbow $G$.

**Proof pointer.** For an injection of the vertices of $H$, the fraction
giving two specified edges the same color is bounded by
$d/(md+2-v(H))$. Sum over pairs of edges and restore the deleted edges.

**Read status.** Claims checked on 2026-12-20 against the declaration
and proof outline. No build or replay here.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|#811]]. Covers graphs with
  sufficiently many forest edges outside any fixed 2-core.
