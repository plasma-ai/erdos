---
name: graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/corollary_1_2
title: Corollary 1.2 on the odd-cycle threshold
desc: |
  Among integers $k\ge3$ only $k=3$ admits a threshold forcing an odd
  cycle whose vertices span a graph needing at least $k$ colors.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T03:14:38Z
---

***

**Source.**
[[graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/_index|Phal and Gemini]],
Corollary 1.2, p. 3, and `Erdos640.lean`, lines 4650–4680.

**Statement.** For an integer $k\ge3$, consider a threshold $M$ such
that each finite simple graph $G$ with $\chi(G)\ge M$ has an odd simple
cycle $C$ satisfying $\chi(G[V(C)])\ge k$. The corollary states that
such an $M$ exists exactly for $k=3$, with least value three.

**Proof pointer.** For $k\ge4$ apply
[[graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/theorem_1_1|Theorem 1.1]]
with $N=\max(3,M)$, $t=1$ and $g=3$. At $k=3$, use nonbipartiteness
and the example $K_2$. The Lean theorem `Erdos640.not_erdos_640` takes
$k=4$, while `Erdos640.erdos_640_iff_eq_three` states the dichotomy.

**Read status.** Proof verified in Lean for the existence of a threshold
exactly when $k=3$. The
[[graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/evidence/verify/replay_receipt|kernel replay]]
and
[[graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 cover the two declarations above. Neither states
the least value of $M$. The corollary, its deduction in section 5 and
the corresponding Lean declarations were read on 20 December 2026.

**Bears on.** Finite counterexamples suffice for the negative answer to
[[../wiki/problems/graph_coloring/E0640/_index|Problem 640]].
