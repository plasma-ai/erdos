---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_1032_degree_bound
title: "Erdos1032.degree_bound: minimum degree of four-critical graphs"
desc: |
  In an edge-critical four-chromatic graph on $n$ vertices, the
  minimum degree times $\log n$ is at most $112n$.
created: 2026-12-22T05:24:46Z
updated: 2026-12-22T05:24:46Z
---

***

## Statement

For every positive integer $n$, let $G$ be a simple graph on $n$
vertices of chromatic number four such that deleting any edge leaves
a graph of chromatic number three. If $d$ is any nonnegative integer
with every vertex of degree at least $d$, then

$$
d\log n\le112n.
$$

Here the logarithm is natural.

## Consequence

For each real $\varepsilon>0$, for all sufficiently large integers
$n$, every such $G$ has minimum degree strictly less than
$\varepsilon n$. Thus the answer to Problem 1032 is no.

## Source and credit

The [[additive_combinatorics/davis_2026_solved_conjectures/_index|Solved Conjectures collection]]
of OpenAI Codex and [Cinna Davis](https://itsdavis.com/) gives a direct
Lean proof in
[`Erdos1032UpperFinal.lean`, lines 12–14](https://github.com/1337isnot1337/solved-conjectures/blob/4ecd83cc043b250f9fadf2b9595f438f31a23926/lean/Conjectures/Erdos1032UpperFinal.lean#L12-L14),
`Erdos1032.degree_bound`. The
[source introduction](https://github.com/1337isnot1337/solved-conjectures/blob/4ecd83cc043b250f9fadf2b9595f438f31a23926/lean/Conjectures/Erdos1032UpperDefs.lean#L5-L16)
and [verification notes](https://itsdavis.com/solved-conjectures/results/erdos-1032-order/review/)
credit Ethan Yang for the upper estimate, citing Corollary 2.3 of
[Sparse certificates for non-three-colorability and the minimum degree of critical graphs](https://github.com/ethn-y/erdos-1032/blob/2349e96aaf0e7e1cb1c1780e79df27e521c659b1/paper/Erdos-1032-Sparse-Coloring-Certificates.pdf).
[Yang's repository](https://github.com/ethn-y/erdos-1032/tree/2349e96aaf0e7e1cb1c1780e79df27e521c659b1)
includes a manuscript and standalone proof dated by the commit of
28 November 2026. His [README](https://github.com/ethn-y/erdos-1032/blob/30d2f072d1ddc611818a0ac16781d85c8996094a/README.md)
links the [Conjectures.io record](https://conjectures.io/results/e76a593e-d1f7-4946-b724-a86f2b8ec5f8)
of 24 October 2026.

The [collection's result page](https://itsdavis.com/solved-conjectures/results/erdos-1032-order/)
concerns the stronger question of the order of the maximum minimum
degree. Its README history reaches back to 12 December 2026. The
[commit introducing the selected Lean file](https://github.com/1337isnot1337/solved-conjectures/commit/2f4e8a18b47bfa43100af35a7f7c44243f7b6978)
on 21 December 2026 names Cinna Davis as author and Claude Opus 5.6
as co-author. These dates identify the collection's sources.

## Proof sketch

The [archived sources](evidence/assets/erdos_1032_formalization.tar.gz)
come from the collection's 21 December revision. The proof uses
Mathlib and the collection's own lemmas. It does not assume Yang's
estimate.

For every oriented edge, choose a three-coloring after deleting its
underlying edge. At any given edge at most two indices can give its
endpoints the same color. There are at least $nd$ indices by the
degree sum. See [`Erdos1032UpperWitness.lean`](https://github.com/1337isnot1337/solved-conjectures/blob/4ecd83cc043b250f9fadf2b9595f438f31a23926/lean/Conjectures/Erdos1032UpperWitness.lean).

For $d\ge2$ put $k=\lfloor d/2\rfloor$. The argument in
[`Erdos1032UpperInduct.lean`](https://github.com/1337isnot1337/solved-conjectures/blob/4ecd83cc043b250f9fadf2b9595f438f31a23926/lean/Conjectures/Erdos1032UpperInduct.lean)
counts these indices by induction on the sum of the sizes of the
vertices' color sets over a family of witnesses. This sum is at most
$3n$. With $e=\lfloor 3n/k\rfloor$ the resulting upper bound is
$30n\cdot9^e$, so $d\le30\cdot9^e$. Since $d\le3k$, we have
$ed\le9n$. As in
[`Erdos1032UpperLog.lean`](https://github.com/1337isnot1337/solved-conjectures/blob/4ecd83cc043b250f9fadf2b9595f438f31a23926/lean/Conjectures/Erdos1032UpperLog.lean),
use $\log d\le30+9e$, $d\le n$ and $d\log(n/d)\le n$ to obtain
$d\log n\le30n+81n+n$. For $d\le1$ use $\log n\le n$.

## Statement comparison

The definition
[`Erdos917.Critical`](https://github.com/1337isnot1337/solved-conjectures/blob/4ecd83cc043b250f9fadf2b9595f438f31a23926/lean/Conjectures/Erdos917Edges.lean#L14-L15)
at parameter three requires chromatic number four and a three-coloring
of every proper spanning subgraph. Any such subgraph omits an edge
and lies in that single-edge deletion. Conversely each deletion is
a proper spanning subgraph. If it admitted a two-coloring, giving
one endpoint a fresh third color would color the original graph.
Thus each deletion leaves chromatic number exactly three. Isolated
vertices are allowed.

Take $d=\delta(G)$, the minimum degree. For $n>\exp(112/\varepsilon)$
the bound gives $\delta(G)/n\le112/\log n<\varepsilon$. This proves
the consequence separately, uniformly in $G$.

**Read status.** Proof verified for the quantitative upper bound.
The
[[additive_combinatorics/davis_2026_solved_conjectures/evidence/verify/replay_receipt|kernel replay]]
of `Erdos1032.degree_bound` on 22 December 2026 used Lean 4.35.0.
The target type and all
definitions reached by the statement agreed with the comparison
file. The independent
[[additive_combinatorics/davis_2026_solved_conjectures/evidence/verify/statement_fidelity/report|statement review]]
found **refutation-failed** for this comparison and established the
consequence by mathematical implication. Its
[[additive_combinatorics/davis_2026_solved_conjectures/evidence/verify/statement_fidelity/grade|grade]]
was **PASS**. The replay excludes Yang's paper, standalone proof and
bounty submission, the collection's matching construction and full
order theorem, and the result for Problem 917.

## Bears on

- In [[../wiki/problems/graph_coloring/E1032/_index|Problem 1032]]
  (Erdős, *Some of my favorite solved and unsolved problems in graph
  theory*, 1993, p. 341), Erdős asks whether $\delta(G)/n$ can stay
  above a fixed positive constant for arbitrarily large $n$. The bound
  rules this out even on a subsequence.
