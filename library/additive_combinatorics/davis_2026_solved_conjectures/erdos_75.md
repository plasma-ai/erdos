---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_75
title: Independence of the linear Erdős–Hajnal–Szemerédi problem
desc: |
  Davis claims that the existence of a graph of order and chromatic number
  $\aleph_1$ with a uniform positive independence fraction on finite sets
  is independent of ZFC if ZFC is consistent.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Cinna Davis,
[[additive_combinatorics/davis_2026_solved_conjectures/_index|Solved Conjectures]],
[the independence-ratio problem](https://github.com/1337isnot1337/solved-conjectures/tree/8ebd7c689eba7df9732e9f3011c379deb9e5b403/results/erdos-hajnal-szemeredi-independence),
`iteration.md`, opening theorem, 12 December 2026. The repository's
`LICENSE` gives MIT (read 20 December 2026).

**Statement.** Let $E$ say that for some simple graph $G$ of order and
chromatic number $\aleph_1$ and some real $c>0$, every nonempty finite
$X\subseteq V(G)$ satisfies $\alpha(G[X])>c|X|$. Assuming the consistency
of ZFC, the note claims consistency both of ZFC with $E$ and of ZFC with
$\neg E$.

**Proof pointer.** The
[[additive_combinatorics/davis_2026_solved_conjectures/erdos_75_continuum_tree|tree construction]]
gives the positive case under the continuum hypothesis. For the negative
case the section “Iterating over all graphs” starts with the generalized
continuum hypothesis. A countable support iteration of length $\omega_2$
is intended to preserve $\omega_1$ and $\omega_2$ and add a countable
coloring for every graph on $\omega_1$ meeting the finite bound. The
argument uses properness and the proper isomorphism condition, citing
Shelah's iteration theorem and Shelah–Zapletal, Fact 32.

**Read status.** Claims checked. The theorem, construction and closing
iteration argument were read on 20 December 2026. The forcing proof and
its inputs have not been verified.

**Bears on.** This is the second question of
[[../wiki/problems/graph_coloring/E0075/_index|Problem 75]].
