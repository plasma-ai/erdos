---
name: extremal_graph_theory/howe_et_al_2026_counterexample_erdos_triangle_four_cycle_asymptotic/theorem_1_1
title: "Theorem 1.1: a fixed excess over the bipartite asymptotic"
desc: |
  For each $q=659^h$ with $h\ge1$, the authors claim a graph with no triangle
  or four-cycle whose edge count divided by $(n/2)^{3/2}$ tends to a constant
  greater than one.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/howe_et_al_2026_counterexample_erdos_triangle_four_cycle_asymptotic/_index|Howe, Huffman, Kohlmeyer and Kruer]],
`manuscript/erdos573.md`, 13 November 2026, Section 1, Theorem 1.1.

**Statement.** For every positive integer $h$, set $q=659^h$. The authors
claim a simple graph $G_q$ with no triangle or four-cycle and with

$$
n_q=|V(G_q)|=\frac{1307}{659}q^2-q,\qquad
e(G_q)=\frac{428875}{659^2}q^3-\frac{658}{659}q^2.
$$

Consequently the upper limit of
$\mathrm{ex}(n;\{C_3,C_4\})/(n/2)^{3/2}$ would be at least

$$
L=\frac{428875}{659^2}\left(\frac{1318}{1307}\right)^{3/2}>1.
$$

**Proof pointer.** Sections 2 and 3 index pairs of parts by representatives
of the seventh powers modulo sign in $\mathbb F_{659}^{\times}$. In Section
4 a triangle would force a forbidden trace on a vertex in the common part.
A four-cycle would give two common neighbors to two vertices of the same
part, which the slope restrictions rule out. Sections 5 and 6 count the
edges and compare $L^2$ with one by clearing denominators.

**Read status.** Claims checked on 20 December 2026 in the Markdown
manuscript. The construction, parts of Section 4 and the final ratio
calculation were read for structure. The proof was not checked.

## Bears on

- [[../wiki/problems/extremal_graph_theory/E0573/_index|Problem 573]] asks
  whether the ratio tends to one. This sequence would preclude that limit
  without bounding the lower limit away from one.
