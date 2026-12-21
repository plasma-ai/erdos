---
name: problems/graph_coloring/E0640/claims/2026_12_04_phal_gemini
title: Phal and Gemini on odd cycles spanning three-colorable graphs
desc: |
  Shubham Milind Phal and Gemini claim that no threshold exists for any
  $k\ge4$, even on finite connected graphs of arbitrarily large odd girth.
authors:
- Shubham Milind Phal
- Gemini (Google DeepMind)
status: claimed
claim: disproved
scope: full
published: 2026-12-04
submitted: null
links:
- url: https://github.com/shubhamphal/erdos-640
  kind: formalization
  date: 2026-12-04
- url: https://github.com/shubhamphal/erdos-640/blob/cb98b4011e3d76cce6ede393d3b137763625fe15/Erdos640.lean#L4667
  kind: formalization
  date: 2026-12-04
- url: https://github.com/shubhamphal/erdos-640/blob/cb98b4011e3d76cce6ede393d3b137763625fe15/paper/erdos_640.pdf
  kind: preprint
  date: 2026-12-04
- url: https://github.com/shubhamphal/erdos-640/blob/cb98b4011e3d76cce6ede393d3b137763625fe15/paper/erdos_640.tex
  kind: preprint
  date: 2026-12-04
- url: https://github.com/google-deepmind/formal-conjectures/pull/9259
  kind: discussion
  date: 2026-12-04
created: 2026-12-20T02:39:15Z
updated: 2026-12-20T02:39:15Z
---

***

**Claim.** Phal and Gemini claim a negative answer to
[[problems/graph_coloring/E0640/_index|Problem 640]] for every $k\ge4$.
For each $N\ge3$ they give a finite connected graph of chromatic number
$N$ in which the vertices of every simple cycle induce a $3$-colorable
graph, including all chords. At $k=3$ the least threshold is three.

**Depends on.** Their
[[../library/graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/corollary_1_2|Corollary 1.2]]
uses the one-path case of
[[../library/graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/theorem_1_1|Theorem 1.1]].

**Dating.** On 4 December 2026 the account shubhamphal opened
formal-conjectures pull request 9259 linking the Lean theorem. The
repository revision containing the manuscript is dated the same day.

**Standing.** Claimed. The paper is unrefereed. On 4 December the reviewer
bocowgill reported that the predicate and quantifiers matched and cited
a successful preflight check. The reviewer requested Palomar registration.
The development has not been built or replayed here.
