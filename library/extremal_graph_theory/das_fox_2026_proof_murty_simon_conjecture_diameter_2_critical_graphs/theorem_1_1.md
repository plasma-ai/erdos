---
name: extremal_graph_theory/das_fox_2026_proof_murty_simon_conjecture_diameter_2_critical_graphs/theorem_1_1
title: Theorem 1.1
desc: |
  Every diameter-$2$-critical graph on $n\ge3$ vertices has at most
  $\lfloor n^2/4\rfloor$ edges, with equality only for the balanced
  complete bipartite graph.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T03:14:38Z
---

***

**Source.**
[[extremal_graph_theory/das_fox_2026_proof_murty_simon_conjecture_diameter_2_critical_graphs/_index|Das and Fox]],
arXiv:2610.39032v1, Theorem 1.1, p. 2. The definition is on p. 1.

**Statement.** Suppose $n\ge3$ and $G$ is a simple graph on $n$ vertices.
Any two vertices have distance at most two, and after deleting any edge
some pair loses this property. The theorem states that
$|E(G)|\le\lfloor n^2/4\rfloor$, with equality only if
$G\cong K_{\lceil n/2\rceil,\lfloor n/2\rfloor}$.

**Proof pointer.** For a maximal matching $M$, Section 2 counts edges
outside $M$ against nonedges. It distinguishes nonedges with a unique
two-edge path and uses the others to offset components of the incidence
graph with an excess of edges of $G$ (Corollary 2.14). The deduction on
p. 3, equation (1.1), is

$$
2|E(G)|\le\binom n2+|M|\le\binom n2+\lfloor n/2\rfloor
=2\lfloor n^2/4\rfloor.
$$

At the bound both inequalities must be equalities for every maximal
matching. Section 3 uses this to exclude triangles, so Mantel's equality
case gives the stated graph.

**Read status.** Claims checked against the printed statement in v1.
The counting argument and equality analysis were read for structure only.
The
[[extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/murty_simon|formal proof by Traverso Gianini]]
establishes both conclusions separately from the written proof.

**Bears on.** The inequality is the whole question in
[[../wiki/problems/extremal_graph_theory/E0742/_index|Problem 742]].
For $n\ge3$ a complete graph retains diameter at most two after any one
edge deletion, and for $n<3$ no graph has diameter two.
