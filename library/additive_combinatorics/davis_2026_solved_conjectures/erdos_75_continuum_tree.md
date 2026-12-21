---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_75_continuum_tree
title: The continuum tree for the linear independence bound
desc: |
  Davis's tree graph is claimed to have order the continuum, chromatic
  number $\aleph_1$ and independence number at least $(n+1)/3$ on every
  nonempty set of $n$ vertices.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Cinna Davis,
[[additive_combinatorics/davis_2026_solved_conjectures/_index|Solved Conjectures]],
[the independence-ratio problem](https://github.com/1337isnot1337/solved-conjectures/tree/8ebd7c689eba7df9732e9f3011c379deb9e5b403/results/erdos-hajnal-szemeredi-independence),
`continuum-tree.md`, opening statement, 12 December 2026. The repository's
`LICENSE` gives MIT (read 20 December 2026).

**Statement.** The note claims a simple graph $G$ with
$|V(G)|=2^{\aleph_0}$, $\chi(G)=\aleph_1$ and
$\alpha(G[X])\ge(|X|+1)/3$ for each nonempty finite vertex set $X$.

**Proof pointer.** On a tree of sequences of countable ordinal length,
the construction joins selected siblings of a preferred child to intervals
in that child's subtree. In a countable coloring the sets of available
colors would decrease strictly through $\omega_1$ steps. For a finite
set of size $n$ with $L$ maximal elements, the argument finds independent
sets of sizes at least $n-L+1$ and $L/2$.

**Read status.** Claims checked. The construction and its argument were
read on 20 December 2026 without independent verification.

**Bears on.** Under the continuum hypothesis the order is $\aleph_1$,
giving the positive direction of the claimed
[[additive_combinatorics/davis_2026_solved_conjectures/erdos_75|independence result]]
for [[../wiki/problems/graph_coloring/E0075/_index|Problem 75]].
