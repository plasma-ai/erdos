---
name: extremal_graph_theory/white_2026_butterfly_constant_triangle_degree_sums
desc: |
  White claims that the smallest real root of the butterfly polynomial
  gives the sharp leading term for the largest triangle degree sum forced
  above Mantel's threshold, with bounded additive error.
license: reserved
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# extremal_graph_theory/white_2026_butterfly_constant_triangle_degree_sums

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/white_2026_butterfly_constant_triangle_degree_sums/theorem_1_1|theorem_1_1]]: White claims a lower bound proportional to the number of edges per
vertex and an upper example within five of the leading term for every
order at least 100.

***

Stephen White,
[The Butterfly Constant for Triangle Degree Sums](https://github.com/stephenwhite-research/math/blob/cd890f1207c62dbd4ef1860ad7663d723419362a/preprints/the-butterfly-constant-for-triangle-degree-sums/paper.pdf),
December 2026. The accompanying
[Lean package](https://doi.org/10.5281/zenodo.25171123)
is dated 14 December 2026. The manuscript discloses substantial assistance
from language models under the author's direction.

[[extremal_graph_theory/white_2026_butterfly_constant_triangle_degree_sums/theorem_1_1|Theorem 1.1]]
claims an asymptotic formula for
[[../wiki/problems/extremal_graph_theory/E1033/_index|Problem 1033]].
The lower bound reduces a graph to a finite weighted matrix and treats the
possible maximizers by a case analysis. The upper bound rounds a five-part
butterfly construction.

**License.** The
[license scope](https://github.com/stephenwhite-research/math/blob/cd890f1207c62dbd4ef1860ad7663d723419362a/LICENSE-SCOPE.md),
read 20 December 2026, reserves the manuscript and its source to the author.
The Lean code is Apache-2.0 and the documentation CC-BY-4.0. The Zenodo
record lists Apache-2.0 for the release package. No file of this source is
held.

**Read status.** Claims checked on p. 2 and in the Lean entry file. The
proof strategy and selected declarations were read. The case analysis,
dependency modules and computations were not verified here.
