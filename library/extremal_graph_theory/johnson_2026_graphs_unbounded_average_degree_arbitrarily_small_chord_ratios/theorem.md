---
name: extremal_graph_theory/johnson_2026_graphs_unbounded_average_degree_arbitrarily_small_chord_ratios/theorem
title: Theorem on chord ratios
desc: |
  Johnson claims that for any $D,\delta>0$ all sufficiently large $n$
  admit a bipartite graph with at least $Dn$ edges and at most
  $\delta|V(C)|$ chords on each cycle $C$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/johnson_2026_graphs_unbounded_average_degree_arbitrarily_small_chord_ratios/_index|Johnson]],
Zenodo 25123338, `chord-ratios.pdf`, unnumbered Theorem and “Paths as
well as cycles” on p. 1, with the extension to disjoint cycles on p. 4.

**Statement.** Given real $D,\delta>0$, the note claims that for every
sufficiently large integer $n$ a simple bipartite graph $G$ on $n$
vertices has at least $Dn$ edges and at most $\delta t$ chords on every
cycle with $t$ vertices. The graph can meet the same bound on every
simple path with $t$ vertices, counting edges joining nonconsecutive
vertices of the path. For a collection of vertex-disjoint cycles on $t$
vertices in total the bound can include all edges between distinct cycles
as well as their chords.

**Proof pointer.** The induction in Section 1 bounds the edges induced
by a set covered by disjoint paths with an additive term proportional
to the number of paths. Section 4 splits this set at the first attachment
where its size exceeds the local sparsity threshold. For cycles the
additive term is zero. The deduction on p. 2 takes $\lfloor n/2\rfloor$
vertices of degree $r\ge3D$ on one side and pads with isolated vertices.

**Read status.** Claims checked against pp. 1, 2 and 4. The main estimates
were read for structure only.

**Bears on.** Setting $\delta=1/2$ would give $f(n)\ge Dn$ for every fixed
$D>0$ and all sufficiently large $n$ in
[[../wiki/problems/extremal_graph_theory/E0642/_index|Problem 642]].
