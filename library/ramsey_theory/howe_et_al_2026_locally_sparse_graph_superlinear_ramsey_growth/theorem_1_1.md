---
name: ramsey_theory/howe_et_al_2026_locally_sparse_graph_superlinear_ramsey_growth/theorem_1_1
title: Theorem 1.1 on a locally sparse graph
desc: |
  Claims a bipartite, 2-degenerate graph satisfying the local sparsity
  condition with $R(G,K_{2^{570m}})>2^{1144m-1}$ for all large $m$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.**
[[ramsey_theory/howe_et_al_2026_locally_sparse_graph_superlinear_ramsey_growth/_index|Howe, Huffman, Kohlmeyer and Kruer]],
Theorem 1.1, p. 1, (1.2)–(1.4). The authors claim there is one finite
simple bipartite, $2$-degenerate graph $G$ such that every set $W$ of at
least two vertices spans at most $2|W|-3$ edges and, for all sufficiently
large positive integers $m$,

$$
R(G,K_{2^{570m}})>2^{1144m-1}.
$$

Here a red copy of $G$ or blue copy of the clique need only be a subgraph.
Dividing by the clique's edge count gives a ratio greater than $2^{4m}$.

**Proof pointer.** Each new vertex has two parents in the preceding layer.
Lemma 3.1 supplies the local properties. In a random subset of the cube the
authors use entropy to exclude $G$ in the short-distance graph, and spectral
estimates and independent-set counting to bound its independence number.
Section 7 colors the remaining edges blue.

**Formalization.** In `Erdos566.lean`, `Erdos566.original_statement_false`
applies the sampled cube result to negate the universal Ramsey size
linearity assertion. The
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_566|Palomar port]]
has the same target. Neither target asks for the numerical exponents.

**Read status.** Claims checked. The theorem, part of its deduction and
the Lean statement and final application were read on 2026-12-20. The
proof was not verified and the development was not built.
