---
name: set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/theorem_1_1
title: Theorem 1.1 on an omitted bipartite target
desc: |
  The authors claim a connected bipartite counterexample on aleph-one
  vertices with diameter at most three and no infinite biclique.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.**
[[set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/_index|Howe, Huffman, Kohlmeyer and Kruer]],
Theorem 1.1, proof in §3.

**Statement.** In ZFC the authors claim a connected bipartite graph
$H_\infty$ with $\aleph_1$ vertices and diameter at most three, containing
neither $K_4$ nor $K_{\aleph_0,\aleph_0}$, with

$$
\omega_1^2\not\to(\omega_1\omega,H_\infty)^2.
$$

Thus some coloring has neither a red set of inherited type $\omega_1\omega$
nor an injective blue edge-preserving copy, even allowing extra blue edges.
This negates the first assertion in
[[../wiki/problems/set_theory/E0597/_index|Problem 597]].

**Proof pointer.** In row-first order on $\omega_1\times\omega_1$, join
$(a,b)$ and $(r,s)$ in blue if $a<r<s<b$ or $r<a<b<s$. A set of the red
target type meets two rows uncountably, giving such a pair. In any
nonempty induced subgraph a vertex in the least row has countable degree.
This rules out the tree of finite sequences in $\omega_1$, with edges to
one-step extensions. Adding a vertex on each side adjacent to every vertex
on the other side shortens distances. Deleting the two new vertices from
an infinite biclique would still leave one in the tree.

**Read status.** Claims checked on 2026-12-20 against the TeX statement
and `bipartite_diameter_three_counterexample` in
`formal/object_language/Erdos597Object/Solution.lean`. Section 3 was read.
No proof was verified here.
