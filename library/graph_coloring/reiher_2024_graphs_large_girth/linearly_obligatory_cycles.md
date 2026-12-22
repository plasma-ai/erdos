---
name: graph_coloring/reiher_2024_graphs_large_girth/linearly_obligatory_cycles
title: "Linearly obligatory cycles (§3.7, p. 43)"
desc: |
  Hajnal and Komjáth force the loose cycle of length n in every linear
  triple system of uncountable chromatic number for n at least two
  outside the exceptions 2, 3 and 5.
created: 2026-12-22T03:39:11Z
updated: 2026-12-22T03:39:11Z
---

***

**Source.** Christian Reiher,
[[graph_coloring/reiher_2024_graphs_large_girth/_index|Graphs of large girth]],
[arXiv:2403.13571v1](https://arxiv.org/abs/2403.13571v1), §3.7.
The cycle is defined on p. 42. The last paragraph on p. 43 before §4
states the result.

## Statement

Let $H$ be a triple system in which distinct triples intersect in at
most one point. Suppose every coloring of the vertices with countably
many colors has a monochromatic triple. For each integer $n\ge2$ with
$n\notin\{2,3,5\}$, there are $2n$ distinct vertices $x_i,y_i$ indexed
by $i$ modulo $n$ for which every $\{x_i,x_{i+1},y_i\}$ is a triple
of $H$. The copy may have extra triples on its vertices.

## Proof pointer

Reiher attributes the result to A. Hajnal and P. Komjáth,
[*Obligatory subsystems of triple systems*](https://doi.org/10.1007/s10474-007-6231-2),
Acta Math. Hungar. **119** (2008), 1–13, reference [57] on p. 57.
The survey gives the statement only.

**Read status.** Claims checked in the survey. The
[[../wiki/problems/set_theory/E1177/claims/evidence/verify/whole_claim/report|review for Problem 1177]]
checked the conventions and statement in the source of arXiv v1,
including the distinction between a loose cycle and a Berge cycle.
The 2008 proof was not checked.

## Bears on

- [[../wiki/problems/set_theory/E1177/_index|Problem 1177]]. At $n=7$
  the theorem gives a copy of the entire fourteen-vertex system.
  Avoiding two triples that share a pair forces linearity, so no
  uncountably chromatic system can avoid both that pair of triples
  and the loose seven-cycle.
