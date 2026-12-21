---
name: extremal_graph_theory/howe_et_al_2026_induced_regular_subgraphs_superlogarithmic_order/bounty_target
title: Bounty.target for regular induced subgraphs
desc: |
  The Lean target says that the largest order of a regular induced subgraph
  guaranteed in every graph on $n$ vertices, divided by $\log n$, tends to
  infinity.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/howe_et_al_2026_induced_regular_subgraphs_superlogarithmic_order/_index|Howe, Huffman, Kohlmeyer and Kruer]],
`Bounty.target`, in the
[Conjectures.io record](https://conjectures.io/results/d1dfe82e-e8ad-4fa3-bee6-52bcfd23b73e)
under "Formal statement" and "Theorems established". The target is
`Erdos82.erdos_82` at catalog revision
`6adcbe13652f4e7c69ad02a783465ae2a99d5cb3`.

**Statement.** Let $F(n)$ be the supremum of the natural numbers $k$ such
that every simple graph on $n$ vertices has an induced subgraph on at least
$k$ vertices in which all degrees are equal. The degree may be zero and the
subgraph need not be connected. Then

$$
\lim_{n\to\infty}\frac{F(n)}{\log n}=+\infty.
$$

**Proof pointer.** The review decision in the record describes the
exclusion argument and its final construction by repeated trials. The
source header identifies the borrowed entropy argument and its version.

**Read status.** Claims checked. The record gives the limit with real
division by the natural logarithm and no hypothesis on the graphs. The
definitions of `F` and `IsRegularInduced` were read in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/82.lean)
on 20 December 2026. The pinned revision was unavailable there. The
supremum is a maximum since the possible orders are bounded by $n$.
This gives the quantity in
[[../wiki/problems/extremal_graph_theory/E0082/_index|Problem 82]].
The proof was not checked here.
