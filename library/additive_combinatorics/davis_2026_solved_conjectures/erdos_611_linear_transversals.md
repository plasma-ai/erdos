---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_611_linear_transversals
title: Linear transversals for graphs with no small maximal independent set
desc: |
  Cinna Davis claims that for any fixed fraction below one, all maximal
  independent sets can have at least that fraction of the vertices and yet
  require a linear number of vertices to meet them all.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Cinna Davis,
[[additive_combinatorics/davis_2026_solved_conjectures/_index|Solved Conjectures]],
[LINEAR-TRANSVERSALS.md](https://github.com/1337isnot1337/solved-conjectures/blob/main/results/erdos-611-clique-transversals/LINEAR-TRANSVERSALS.md),
Theorem under Statement. Announced in
[issue 830](https://github.com/1337isnot1337/solved-conjectures/issues/830#issuecomment-7639355451)
on 11 December 2026. The main branch and its MIT license were read on
2026-12-20.

**Theorem.** Fix $0<c<1$. Davis claims there exist $\delta>0$ and a positive
integer $s$ such that for each sufficiently large $n$ there is an $s$-partite
graph on $n$ vertices in which every inclusion-maximal independent set has
size at least $cn$, and every vertex set meeting all such sets has size at
least $\delta n$.

**Proof pointer.** The sections on the grid and on avoiding small sets use
overlapping placements of graphs on the same vertices. The probability
estimate in `PIN-PROBABILITY.md` makes it possible to choose permutations
that defeat all small proposed transversals at once. Davis credits
[21ybv](https://doi.org/10.5281/zenodo.24820859) for the forest construction
and word tuples, and Fischer et al. for the grid idea. The bounded number
of parts matters for the
[[additive_combinatorics/davis_2026_solved_conjectures/erdos_611_threshold|threshold theorem]].

**Read status.** Claims checked. The statement, construction outline and
author's account of the inputs were read on 2026-12-20. The proof was not
verified.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0611/_index|Problem 611]]. In the
  complement the same sets are precisely the maximal cliques, giving the
  claimed negative answer for each $0<c<1$.
