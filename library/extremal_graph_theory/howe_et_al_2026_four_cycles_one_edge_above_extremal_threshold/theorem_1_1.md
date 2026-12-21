---
name: extremal_graph_theory/howe_et_al_2026_four_cycles_one_edge_above_extremal_threshold/theorem_1_1
title: "Theorem 1.1: a sequence with few four-cycles at one extra edge"
desc: |
  At orders $q^2+q+2$ along a sequence of powers of four, the authors claim
  graphs with one edge above the extremal number and $o(q)$ four-cycles.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/howe_et_al_2026_four_cycles_one_edge_above_extremal_threshold/_index|Howe, Huffman, Kohlmeyer and Kruer]],
Hexagon 2611.00751v1, p. 1, Theorem 1.1.

**Statement.** Let $N_4(H)$ count subgraphs isomorphic to $C_4$, allowing
chords. Let $h(n)$ be the minimum of $N_4$ among simple $n$-vertex graphs
with exactly $\mathrm{ex}(n;C_4)+1$ edges. The authors claim strictly
increasing powers of four $q_j$ and finite simple graphs $H_j$ such that,
writing $n_j=q_j^2+q_j+2$,

$$
|V(H_j)|=n_j,\qquad e(H_j)=\mathrm{ex}(n_j;C_4)+1,\qquad
\frac{N_4(H_j)}{q_j}\longrightarrow0.
$$

In particular, the claimed lower limit of $h(n)/\sqrt n$ is zero.

**Proof pointer.** On p. 2 the authors choose a $C_4$-free extremal graph
minimizing the sum of squared degrees plus twice the triangle count. Let
$a$ be its edge count minus $q(q+1)^2/2$ and $\gamma$ the fewest four-cycles
created by adding an edge. Section 10 (p. 14) uses Proposition 2.2 to take
a subsequence on which either $a=o(\sqrt q)$ or $\gamma=o(q)$. In the
first case splitting a vertex of a polarity graph as in Lemma 2.1 gives
$\binom a2=o(q)$ cycles. In the second case one adds the minimizing edge.

The proof of Proposition 2.2 uses the stability theorem of He, Ma and Yang
(reference [6], Theorem 3.1) for a minimum degree estimate. Under the
contrary assumptions, a matrix completion and trace comparison would force
$a\le3$ despite $a$ growing at least as fast as a positive multiple of
$\sqrt q$.

**Read status.** Claims checked on 20 December 2026 against pp. 1, 2 and 14
of the Hexagon PDF. The opening and closing proof steps were read without
verifying the argument.

## Bears on

- For [[../wiki/problems/extremal_graph_theory/E0060/_index|Problem 60]],
  $\sqrt{n_j}/q_j\to1$, so this would refute any uniform positive
  square-root lower bound.
