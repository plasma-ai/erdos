---
name: graph_coloring/molloy_2019_list_chromatic_number_graphs_small_clique_number/theorem_1
title: "Theorem 1 (p. 1): every triangle-free graph of maximum degree Δ ≥ Δ_ε has list chromatic number at most (1 + ε)Δ/ln Δ"
desc: |
  Molloy's bound on the list chromatic number of triangle-free graphs, proved
  by entropy compression; the theorem that Joret, Micek, Reed and Smid quote
  as their Theorem 3 and whose proof theirs adapts; read in arXiv v2.
created: 2026-11-29T21:55:05Z
updated: 2026-11-29T21:55:05Z
---

***

## Statement

The list chromatic number $\chi_\ell(G)$ of a graph $G$ is the smallest $q$
such that, for every assignment of a list of $q$ colors to each vertex, each
vertex can be given a color from its list so that the coloring is proper
(p. 1).

**Theorem 1** (p. 1). For every $\varepsilon>0$ there is a
$\Delta_\varepsilon$ such that every triangle-free graph $G$ with maximum
degree $\Delta\ge\Delta_\varepsilon$ has
$\chi_\ell(G)\le(1+\varepsilon)\Delta/\ln\Delta$.

The logarithm is the natural one. The paper restates the theorem as: every
triangle-free graph with maximum degree $\Delta$ has list chromatic number at
most $(1+o(1))\Delta/\ln\Delta$ (p. 1). It records that this matches the best
known upper bound for graphs of girth five, and that the best known lower
bound, $\frac12\Delta/\ln\Delta$, comes from random regular graphs (pp. 1--2).

**Source.** M. Molloy, *The list chromatic number of graphs with small clique
number*, J. Combin. Theory Ser. B 134 (2019), 264--284; Theorem 1 on p. 1 of
arXiv:1701.09133v2, read on the page image of that version, which is the one
the card names. The artifact is identified in the
[[graph_coloring/molloy_2019_list_chromatic_number_graphs_small_clique_number/_index|source digest]].

**Read depth.** Claims checked: the statement and the definition of the list
chromatic number were read clause by clause. Of the proof (Section 3, pp.
4--13), the parts the source digest lists were read and followed, among them
the reconstruction lemma, which has its own page; the proof of the probability
lemma (Lemma 7, pp. 8--9) was read for structure and not checked. Nothing here
is independently reviewed.

## Proof pointer

Section 3, pp. 4--13. A partial list coloring with no flaw is completed by the
Local Lemma (Lemma 5). Such a coloring is found by the recursive recoloring
algorithm FIX, started from the all-Blank coloring. That FIX stops is shown by
entropy compression: the random choices of a run can be recovered from its last
coloring and a log
([[graph_coloring/molloy_2019_list_chromatic_number_graphs_small_clique_number/lemma_8|Lemma 8]]),
and the log is shorter than the random choices by about $\log_2\Delta$ bits a
step, because the coloring a step erases is one of the few assignments from the
current lists for which the flaw holds (Lemma 7), so a long run is unlikely
(Lemma 9). Not reconstructed here.

## Dependencies

The Local Lemma and the concentration bound of the paper's Section 2 (Lemma
3), as the paper states them. Nothing else is cited inside the proof at
theorem level.

## Bears on

- [[../wiki/problems/extremal_graph_theory/E0610/_index|Problem 610]]: the
  theorem quoted as Theorem 3 by Joret, Micek, Reed and Smid, whose
  [[extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/theorem_1|Theorem 1]]
  is this statement with the triangle-free hypothesis dropped and list
  coloring replaced by clique coloring, proved by adapting this proof.
