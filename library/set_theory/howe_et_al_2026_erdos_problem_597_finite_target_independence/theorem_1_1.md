---
name: set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/theorem_1_1
title: Theorem 1.1 on an omitted bipartite target
desc: |
  A connected bipartite graph on $\aleph_1$ vertices with diameter at
  most three and no $K_{\aleph_0,\aleph_0}$ gives a counterexample in ZFC.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T05:02:36Z
---

***

**Source.**
[[set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/_index|Howe, Huffman, Kohlmeyer and Kruer]],
Theorem 1.1, proof in §3.

**Statement.** In ZFC there is a connected bipartite graph
$H_\infty$ with $\aleph_1$ vertices and diameter at most three, containing
neither $K_4$ nor $K_{\aleph_0,\aleph_0}$, with

$$
\omega_1^2\not\to(\omega_1\omega,H_\infty)^2.
$$

Thus some coloring has neither a red set of inherited type $\omega_1\omega$
nor an injective blue edge-preserving copy, even allowing extra blue edges.
This negates the first assertion in
[[../wiki/problems/set_theory/E0597/_index|Problem 597]].

**Rows.** In row-first order on $\omega_1\times\omega_1$ call a row
large for a set if the slice is uncountable. If just $k<\omega$ rows
are large, the intervening slices before each large row contribute a
countable ordinal, absorbed by adding $\omega_1$ on the right. In the
remaining tail every point has countably many predecessors, so its type
is at most $\omega_1$. The total type is at most $\omega_1(k+1)$, even
for $k=0$. A set of type $\omega_1\cdot\omega$ thus has infinitely many
large rows.

**Coloring.** Join $(a,b)$ and $(r,s)$ in blue if $a<r<s<b$ or
$r<a<b<s$. Given two large rows $a<r$, choose $s>r$ in the later slice
and then $b>s$ in the earlier one. This rules out the red alternative.
In every nonempty induced blue subgraph a vertex $(a,b)$ in the least
occupied row has all its neighbors in $b\times b$, a countable set.

**Target.** The tree of finite sequences in $\omega_1$ with edges to
one-step extensions has $\aleph_1$ vertices, each with $\aleph_1$
children. In any blue copy every image vertex would have uncountable
degree within the image. Thus there is no such copy. Use the parity of
length to bipartition the tree. Add a vertex on each side and join each
to all vertices on the opposite side, including the other new vertex.
Distances are now at most three and bipartiteness excludes $K_4$.
Deleting the two new vertices from a countably infinite biclique would
leave a four-cycle in the tree. Any blue copy would still contain the
excluded tree.

**Read status.** Proof verified for §§2–3 by the
[[../wiki/problems/set_theory/E0597/claims/evidence/verify/whole_claim/report|review]]
of 22 December 2026. This part uses neither a continuum assumption nor
an external partition theorem. The Lean statement
`bipartite_diameter_three_counterexample` in
`formal/object_language/Erdos597Object/Solution.lean` was read on
20 December 2026 without verification.
