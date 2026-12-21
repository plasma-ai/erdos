---
name: ramsey_theory/howe_et_al_2026_locally_sparse_graph_superlinear_ramsey_growth
desc: |
  Claims a fixed bipartite graph in which any $k\ge2$ vertices span at
  most $2k-3$ edges and for which $R(G,H)/e(H)$ is unbounded even when
  $H$ ranges only over cliques.
license: CC-BY-4.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# ramsey_theory/howe_et_al_2026_locally_sparse_graph_superlinear_ramsey_growth

[[ramsey_theory/_index|..]]

[[ramsey_theory/howe_et_al_2026_locally_sparse_graph_superlinear_ramsey_growth/theorem_1_1|theorem_1_1]]: Claims a bipartite, 2-degenerate graph satisfying the local sparsity
condition with $R(G,K_{2^{570m}})>2^{1144m-1}$ for all large $m$.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *A locally
sparse graph with superlinear Ramsey growth*, dated 11 November 2026,
[Hexagon 2611.00786v1](https://hexagonmath.org/2611.00786v1),
21 November 2026. The
[authors' repository](https://github.com/Ghuffy1/erdos-566) includes the
manuscript and a Lean development. The authors credit OpenAI's ChatGPT
with assistance on the argument, formalization, checks and exposition.

**License.** The Hexagon record lists CC BY 4.0 for this edition. The
repository's `paper/LICENSE` reserves all rights in its manuscript and
distinguishes it from the code, which carries Apache-2.0. Both records
were read on 2026-12-20. No file of this source is held.

**Digest.**
[[ramsey_theory/howe_et_al_2026_locally_sparse_graph_superlinear_ramsey_growth/theorem_1_1|Theorem 1.1]]
claims a counterexample to the modified statement of
[[../wiki/problems/ramsey_theory/E0566/_index|Problem 566]]. The construction
adapts
the two-parent graph and entropy argument of
[[ramsey_theory/openai_2026_ten_advances_mathematics_theoretical_computer_science/chapter_10/_index|OpenAI's Chapter 10]].
It uses a random sample of a Hamming cube as the vertex set for a coloring.

**Read status.** Claims checked. The statement, construction outline,
parts of Section 7 and the Lean target were read on 2026-12-20. The proof
was not independently checked and the Lean development was not built.
