---
name: analysis/nickpon_2026_erdos_910_connected_graph/oma_disproof
title: OMA.disproof for Erdős Problem 910(ii)
desc: |
  The file claims that some connected subset of Euclidean three-space of
  dimension greater than one has at most continuum many connected subsets.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[analysis/nickpon_2026_erdos_910_connected_graph/_index|The Open Math Agents submission by nickpon]],
`proofs/Erdos910.erdos_910.parts.ii.lean`, lines 522–558,
`disproof_of_plane_and_hull` and `OMA.disproof`. The latter negates
`Erdos910.erdos_910.parts.ii` in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/910.lean).

**Statement.** Write $\mathfrak c=2^{\aleph_0}$. There exist $n$ and
a connected $X\subseteq\mathbb R^n$ of small inductive dimension greater
than one such that

$$
|\{Y\subseteq X:Y\text{ is connected and has at least two points}\}|
\le\mathfrak c.
$$

The witness has $n=3$. No continuum hypothesis is assumed.

**Proof pointer.** In `exists_graph` (line 66) choose distinct first
coordinates for the closed sets in $\mathbb R\times\mathbb R^2$ with
$\mathfrak c$ first coordinates and extend the chosen points to a graph
over $\mathbb R$. The file uses the intersection property to rule out
a separation (`graph_connected`). Projection determines each connected
subset of the graph by a real interval (`count_graph`).

The complement of a $G_\delta$ containing the graph is a countable union
of compact sets. Each has nowhere dense projection, so Baire's theorem
gives a whole vertical plane inside the $G_\delta$ (`plane_in_G`).
If the graph had dimension at most one, `enlargement` (line 271) would
supply such a $G_\delta$ with every embedded subspace of dimension at most
one, contradicting `plane_dimension` (line 417).

**Read status.** Claims checked on 2026-12-20. The target, construction,
counting argument and final reduction were read, with the definition of
small inductive dimension in Mathlib's `Topology/InductiveDimension`.
The pinned dependency versions and proof were not independently checked.

## Bears on

- [[../wiki/problems/analysis/E0910/_index|Problem 910]] asks for more
  than $\mathfrak c$ connected subsets in its second question. Even if
  singletons are included, they add at most $\mathfrak c$ subsets.
