---
name: extremal_graph_theory/wang_2026_cycles_many_chords_inverse_ackermann_bound
desc: |
  Wang claims matching bounds of order $n\mathcal A(n)/\log\mathcal A(n)$
  for the maximum number of edges in a graph with fewer chords than
  vertices on each cycle, where $\mathcal A$ is an inverse Ackermann
  function.
license: reserved
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# extremal_graph_theory/wang_2026_cycles_many_chords_inverse_ackermann_bound

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/wang_2026_cycles_many_chords_inverse_ackermann_bound/theorem_1_1|theorem_1_1]]: Wang claims $f(n)=\Theta(n\mathcal A(n)/\log\mathcal A(n))$ for
the maximum edge count when every cycle has fewer chords than vertices.

***

Xiaolin Wang, *Cycles with many chords: an inverse Ackermann bound*,
[arXiv:2612.28629v1](https://arxiv.org/abs/2612.28629v1), submitted
17 December 2026.

**Digest.** Wang's
[[extremal_graph_theory/wang_2026_cycles_many_chords_inverse_ackermann_bound/theorem_1_1|Theorem 1.1]]
claims the order of growth up to absolute constant factors. The lower
bound controls the size of a recursive bipartite construction. The upper
bound groups vertices by degrees to find disjoint cycles with many
edges to a small set of other vertices, then joins or enlarges cycles.

**License.** The [arXiv record](https://arxiv.org/abs/2612.28629), read
on 2026-12-20, links to arXiv's nonexclusive distribution license. No
file of this source is held.

**Read status.** Claims checked for Theorem 1.1 in the PDF. The
[HTML version](https://arxiv.org/html/2612.28629v1) was read for the
overview, parts of Sections 3 and 5 and the acknowledgments. Neither
bound has been verified here.

**Bears on.** The lower bound would refute the proposed linear estimate
in [[../wiki/problems/extremal_graph_theory/E0642/_index|Problem 642]].
