---
name: ramsey_theory/howe_et_al_2026_size_ramsey_numbers_high_average_degree/theorem_1_1
title: Theorem 1.1 on size Ramsey numbers at high average degree
desc: |
  Claims a function $f$ with $f(C)/C\to\infty$ such that
  $\hat R(G)>f(C)e(G)$ whenever $C$ is sufficiently large and
  $e(G)\ge Cv(G)>0$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.**
[[ramsey_theory/howe_et_al_2026_size_ramsey_numbers_high_average_degree/_index|Howe, Huffman, Kohlmeyer and Kruer]],
Theorem 1.1, p. 1. Write $\hat R(G)$ for the least number of edges of a
finite simple graph whose every red-blue edge coloring contains a
monochromatic subgraph isomorphic to $G$. The authors claim that some
$f:\mathbb R\to\mathbb R$ satisfies $f(C)/C\to\infty$ as $C\to\infty$
and that, for every sufficiently large $C$ and every finite simple graph
with $v(G)>0$ and $e(G)\ge Cv(G)$,

$$
\hat R(G)>f(C)e(G).
$$

**Proof pointer.** Section 9 reduces a putative counterexample to targets
of large minimum degree, polynomially bounded maximum degree and controlled
local density. The authors keep a bipartite subgraph and group vertices
by degree in dyadic intervals to apply bounds for narrow degree ranges
and incidence graphs.

**Formalization.** In the authors' repository, `Erdos911/Statement.lean`
gives the assertion as `ExactStatement`. In `Erdos911/FullProof.lean`,
`Erdos911.erdos_911_full_proof` applies the reduction from large right
blocks.
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_911|Leung's formalization]]
also targets the strict inequality.

**Read status.** Claims checked. The statement, opening proof steps in
Section 9 and the top-level Lean statements and applications were read on
2026-12-20. No proof was verified or built here.
